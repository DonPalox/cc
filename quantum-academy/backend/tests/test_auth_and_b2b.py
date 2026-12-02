"""Tests for Alembic 0002 user_id migration, AUTH_MODE=local|profiles, isolation, and B2B instructor endpoints."""

from __future__ import annotations

import csv
import io
import json
import sqlite3
from datetime import UTC, datetime
from pathlib import Path

import pytest
from alembic.config import Config
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from alembic import command
from app.config import BASE_DIR, get_settings
from app.db.database import get_session, init_db
from app.db.models import DEFAULT_LOCAL_USER_ID
from app.main import create_app
from app.practice import ALL_CHALLENGES
from app.radar import seed_radar_if_empty


def _alembic_cfg(db_file: Path) -> Config:
    cfg = Config(str(BASE_DIR / "alembic.ini"))
    cfg.set_main_option("script_location", str(BASE_DIR / "alembic"))
    cfg.set_main_option("sqlalchemy.url", f"sqlite:///{db_file.as_posix()}")
    return cfg


def test_alembic_0001_to_0002_preserves_existing_data(tmp_path: Path) -> None:
    db_file = tmp_path / "migrate_0002.db"
    cfg = _alembic_cfg(db_file)
    command.upgrade(cfg, "0001_initial_schema")

    now_str = datetime.now(UTC).isoformat()
    with sqlite3.connect(db_file) as conn:
        conn.execute(
            "INSERT INTO lesson_progress (lesson_id, completed, best_quiz_score, attempts, completed_at, updated_at) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            ("math-complex-braket", 1, 95, 2, now_str, now_str),
        )
        conn.execute(
            "INSERT INTO user_notes (lesson_id, content, updated_at) VALUES (?, ?, ?)",
            ("math-complex-braket", "Saved before upgrade", now_str),
        )
        conn.execute(
            "INSERT INTO saved_circuits (id, name, description, num_qubits, gates_json, noise_json, created_at) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            ("circ-legacy1", "Legacy Bell", "", 2, "[]", "{}", now_str),
        )
        conn.execute(
            "INSERT INTO challenge_submissions (challenge_id, passed, passed_tests, total_tests, attempts, last_code, completed_at, updated_at) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            ("ex-phase0-inner-tensor", 1, 2, 2, 1, "x=1", now_str, now_str),
        )
        conn.execute(
            "INSERT INTO flashcard_reviews (card_id, ease_factor, interval_days, repetitions, due_at, last_rating, total_reviews, updated_at) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            ("fc-bra-ket", 2.5, 6, 2, now_str, 3, 2, now_str),
        )
        conn.commit()

    command.upgrade(cfg, "head")

    with sqlite3.connect(db_file) as conn:
        prof = conn.execute(
            "SELECT id, username, role FROM user_profiles WHERE id = ?",
            (DEFAULT_LOCAL_USER_ID,),
        ).fetchone()
        assert prof == (DEFAULT_LOCAL_USER_ID, "local", "instructor")

        prog = conn.execute(
            "SELECT user_id, lesson_id, best_quiz_score FROM lesson_progress"
        ).fetchone()
        assert prog == (DEFAULT_LOCAL_USER_ID, "math-complex-braket", 95)

        note = conn.execute("SELECT user_id, content FROM user_notes").fetchone()
        assert note == (DEFAULT_LOCAL_USER_ID, "Saved before upgrade")

        circ = conn.execute("SELECT user_id, id, name FROM saved_circuits").fetchone()
        assert circ == (DEFAULT_LOCAL_USER_ID, "circ-legacy1", "Legacy Bell")

        sub = conn.execute(
            "SELECT user_id, challenge_id, passed FROM challenge_submissions"
        ).fetchone()
        assert sub == (DEFAULT_LOCAL_USER_ID, "ex-phase0-inner-tensor", 1)

        rev = conn.execute("SELECT user_id, card_id, repetitions FROM flashcard_reviews").fetchone()
        assert rev == (DEFAULT_LOCAL_USER_ID, "fc-bra-ket", 2)

    # Verify downgrade -> upgrade round-trip keeps local data clean
    command.downgrade(cfg, "0001_initial_schema")
    command.upgrade(cfg, "head")
    with sqlite3.connect(db_file) as conn:
        assert conn.execute("SELECT COUNT(*) FROM lesson_progress").fetchone()[0] == 1


@pytest.mark.asyncio
async def test_legacy_init_db_auto_upgrades_without_data_loss(tmp_path: Path) -> None:
    db_file = tmp_path / "legacy_runtime.db"
    command.upgrade(_alembic_cfg(db_file), "0001_initial_schema")

    now_str = datetime.now(UTC).isoformat()
    with sqlite3.connect(db_file) as conn:
        conn.execute(
            "INSERT INTO lesson_progress (lesson_id, completed, best_quiz_score, attempts, completed_at, updated_at) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            ("math-operators-eigen", 1, 80, 1, now_str, now_str),
        )
        conn.commit()

    eng = create_async_engine(f"sqlite+aiosqlite:///{db_file.as_posix()}", future=True)
    try:
        await init_db(eng)
    finally:
        await eng.dispose()

    with sqlite3.connect(db_file) as conn:
        cols = [r[1] for r in conn.execute("PRAGMA table_info(lesson_progress)").fetchall()]
        assert "user_id" in cols
        row = conn.execute(
            "SELECT user_id, lesson_id, best_quiz_score FROM lesson_progress"
        ).fetchone()
        assert row == (DEFAULT_LOCAL_USER_ID, "math-operators-eigen", 80)


@pytest.mark.asyncio
async def test_local_mode_works_without_auth_and_exposes_cohort(api_client: AsyncClient) -> None:
    sess = await api_client.get("/api/auth/session")
    assert sess.status_code == 200
    sdata = sess.json()
    assert sdata["auth_mode"] == "local"
    assert sdata["authenticated"] is True
    assert sdata["user"]["id"] == DEFAULT_LOCAL_USER_ID

    cohort = await api_client.get("/api/instructor/cohort")
    assert cohort.status_code == 200
    assert cohort.json()["summary"]["total_learners"] == 1


@pytest.mark.asyncio
async def test_profiles_mode_auth_isolation_and_instructor_export(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("AUTH_MODE", "profiles")
    monkeypatch.setenv("INSTRUCTOR_INVITE_CODE", "cohort-secret-2026")
    monkeypatch.setenv("SESSION_SECRET", "unit-test-hmac-secret-value-0123456789")
    get_settings.cache_clear()

    engine = create_async_engine("sqlite+aiosqlite:///:memory:", echo=False, future=True)
    session_factory = async_sessionmaker(engine, expire_on_commit=False)
    await init_db(engine)

    app = create_app()

    async def override_get_session():
        async with session_factory() as s:
            await seed_radar_if_empty(s)
            yield s

    app.dependency_overrides[get_session] = override_get_session

    try:
        async with AsyncClient(
            transport=ASGITransport(app=app),
            base_url="http://testserver",
        ) as client:
            # 1. Unauthenticated requests blocked with 401
            sess0 = await client.get("/api/auth/session")
            assert sess0.status_code == 200
            assert sess0.json()["auth_mode"] == "profiles"
            assert sess0.json()["authenticated"] is False

            assert (await client.get("/api/progress/summary")).status_code == 401
            assert (await client.get("/api/practice/challenges")).status_code == 401
            assert (await client.get("/api/practice/challenges/ex-phase1-minus-i/solution")).status_code == 401
            assert (await client.post("/api/quantum/sandbox", json={"code": "print(1)"})).status_code == 401
            assert (await client.get("/api/radar/ai-config")).status_code == 401
            assert (await client.get("/api/instructor/cohort")).status_code == 401

            # 2. First profile auto-bootstraps as instructor
            reg_alice = await client.post(
                "/api/auth/register",
                json={
                    "username": "alice_inst",
                    "display_name": "Alice Instructor",
                    "password": "pass-alice-123",
                    "role": "learner",
                },
            )
            assert reg_alice.status_code == 200
            assert reg_alice.json()["user"]["role"] == "instructor"

            # Alice completes 1 lesson, saves circuit & note, passes 1 challenge
            assert (
                await client.put(
                    "/api/progress/lessons/math-complex-braket",
                    json={"completed": True, "quiz_score": 90},
                )
            ).status_code == 200
            circ_res = await client.post(
                "/api/progress/circuits",
                json={
                    "name": "Alice Bell",
                    "description": "",
                    "num_qubits": 2,
                    "gates": [{"name": "h", "targets": [0]}],
                    "noise": {},
                },
            )
            assert circ_res.status_code == 200
            alice_circ_id = circ_res.json()["id"]

            ex_sol = next(c for c in ALL_CHALLENGES if c.id == "ex-phase1-minus-i").reference_solution
            assert (
                await client.post(
                    "/api/practice/challenges/ex-phase1-minus-i/grade",
                    json={"code": ex_sol},
                )
            ).status_code == 200

            alice_export = (await client.get("/api/progress/export")).json()
            assert len(alice_export["progress"]) == 1
            assert len(alice_export["challenge_submissions"]) == 1

            # Logout clears cookie
            assert (await client.post("/api/auth/logout")).status_code == 200
            assert (await client.get("/api/progress/summary")).status_code == 401

            # 3. Attempting to register a second instructor without valid invite_code returns 403
            bad_inst = await client.post(
                "/api/auth/register",
                json={
                    "username": "mallory",
                    "display_name": "Mallory",
                    "password": "password123",
                    "role": "instructor",
                    "invite_code": "wrong-code",
                },
            )
            assert bad_inst.status_code == 403

            # 4. Register learner Bob with clean empty isolated progress (with formula prefix in display_name to test CSV sanitization)
            bad_blank_name = await client.post(
                "/api/auth/register",
                json={
                    "username": "blank_user",
                    "display_name": "   ",
                    "password": "pass-blank-123",
                    "role": "learner",
                },
            )
            assert bad_blank_name.status_code == 400

            reg_bob = await client.post(
                "/api/auth/register",
                json={
                    "username": "bob_student",
                    "display_name": "=Bob Student",
                    "password": "pass-bob-456",
                    "role": "learner",
                },
            )
            assert reg_bob.status_code == 200
            assert reg_bob.json()["user"]["role"] == "learner"

            bob_summary = (await client.get("/api/progress/summary")).json()
            assert bob_summary["overall"]["completed"] == 0
            assert bob_summary["practice"]["exercises_passed"] == 0
            assert bob_summary["circuits"] == []

            # Bob cannot delete Alice's circuit, access instructor cohort, or modify server AI config / radar sync
            assert (await client.delete(f"/api/progress/circuits/{alice_circ_id}")).status_code == 404
            assert (await client.get("/api/instructor/cohort")).status_code == 403
            assert (await client.get("/api/radar/ai-config")).status_code == 403
            assert (await client.put("/api/radar/ai-config", json={"clear_gemini": True})).status_code == 403
            assert (await client.post("/api/radar/sync")).status_code == 403

            # Bob replace-importing an empty snapshot does not touch Alice's progress
            bob_empty = (await client.get("/api/progress/export")).json()
            assert (
                await client.post(
                    "/api/progress/import", json={"snapshot": bob_empty, "mode": "replace"}
                )
            ).status_code == 200

            # 5. Re-login Alice as instructor and inspect cohort & CSV/JSON exports
            await client.post("/api/auth/logout")
            bad_login = await client.post(
                "/api/auth/login",
                json={"username": "alice_inst", "password": "wrong-password"},
            )
            assert bad_login.status_code == 401

            ok_login = await client.post(
                "/api/auth/login",
                json={"username": "alice_inst", "password": "pass-alice-123"},
            )
            assert ok_login.status_code == 200

            cohort = await client.get("/api/instructor/cohort")
            assert cohort.status_code == 200
            cdata = cohort.json()
            assert cdata["summary"]["total_learners"] == 2
            assert cdata["summary"]["total_challenges_passed"] == 1
            by_user = {r["username"]: r for r in cdata["learners"]}
            assert by_user["alice_inst"]["lessons_completed"] == 1
            assert by_user["alice_inst"]["exercises_passed"] == 1
            assert by_user["bob_student"]["lessons_completed"] == 0

            csv_res = await client.get("/api/instructor/cohort/export", params={"format": "csv"})
            assert csv_res.status_code == 200
            assert "text/csv" in csv_res.headers["content-type"]
            rows = list(csv.DictReader(io.StringIO(csv_res.text)))
            assert len(rows) == 2
            assert {r["username"] for r in rows} == {"alice_inst", "bob_student"}
            bob_csv_row = next(r for r in rows if r["username"] == "bob_student")
            assert bob_csv_row["display_name"] == "'=Bob Student"

            json_res = await client.get("/api/instructor/cohort/export", params={"format": "json"})
            assert json_res.status_code == 200
            parsed_json = json.loads(json_res.text)
            assert len(parsed_json["learners"]) == 2
    finally:
        app.dependency_overrides.clear()
        await engine.dispose()
        monkeypatch.delenv("AUTH_MODE", raising=False)
        monkeypatch.delenv("INSTRUCTOR_INVITE_CODE", raising=False)
        monkeypatch.delenv("SESSION_SECRET", raising=False)
        get_settings.cache_clear()


@pytest.mark.asyncio
async def test_phase2_pedagogy_sync_cohorts_drilldown_and_password_management(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    from app.api import routes_auth

    monkeypatch.setenv("AUTH_MODE", "profiles")
    monkeypatch.setenv("INSTRUCTOR_INVITE_CODE", "")
    monkeypatch.setenv("SESSION_SECRET", "unit-test-phase2-hmac-secret-0123456789")
    get_settings.cache_clear()

    engine = create_async_engine("sqlite+aiosqlite:///:memory:", echo=False, future=True)
    session_factory = async_sessionmaker(engine, expire_on_commit=False)
    await init_db(engine)

    app = create_app()

    async def override_get_session():
        async with session_factory() as s:
            await seed_radar_if_empty(s)
            yield s

    app.dependency_overrides[get_session] = override_get_session

    try:
        async with AsyncClient(
            transport=ASGITransport(app=app),
            base_url="http://testserver",
        ) as client:
            # 1. Initial session exposes instructor_registration_available=True (bootstrap)
            sess0 = (await client.get("/api/auth/session")).json()
            assert sess0["has_any_profiles"] is False
            assert sess0["instructor_registration_available"] is True

            # Bootstrap first instructor
            reg_inst = await client.post(
                "/api/auth/register",
                json={
                    "username": "prof_ada",
                    "display_name": "Prof. Ada",
                    "password": "ada-password-1",
                    "role": "learner",
                },
            )
            assert reg_inst.status_code == 200
            inst_id = reg_inst.json()["user"]["id"]
            assert reg_inst.json()["user"]["role"] == "instructor"

            # With profiles present and empty INSTRUCTOR_INVITE_CODE, instructor_registration_available=False
            sess1 = (await client.get("/api/auth/session")).json()
            assert sess1["has_any_profiles"] is True
            assert sess1["instructor_registration_available"] is False

            # Configure invite code -> instructor_registration_available=True
            monkeypatch.setenv("INSTRUCTOR_INVITE_CODE", "cohort-invite-p2")
            get_settings.cache_clear()
            sess2 = (await client.get("/api/auth/session")).json()
            assert sess2["instructor_registration_available"] is True

            # 2. Instructor creates a cohort (name tests CSV sanitization)
            create_coh = await client.post(
                "/api/instructor/cohorts",
                json={"name": "=Quantum101", "code": "q101", "description": "Fall lab"},
            )
            assert create_coh.status_code == 200
            cohort_obj = create_coh.json()
            assert cohort_obj["code"] == "Q101"
            cohort_id = cohort_obj["id"]

            listed_cohs = (await client.get("/api/instructor/cohorts")).json()["cohorts"]
            assert len(listed_cohs) == 1
            assert listed_cohs[0]["id"] == cohort_id

            # 3. Student signs up with invalid cohort code -> 400, then valid code -> attaches cohort_id
            await client.post("/api/auth/logout")
            bad_coh = await client.post(
                "/api/auth/register",
                json={
                    "username": "stud_grace",
                    "display_name": "Grace Hopper",
                    "password": "grace-password-1",
                    "role": "learner",
                    "cohort_code": "INVALID-CODE",
                },
            )
            assert bad_coh.status_code == 400

            reg_grace = await client.post(
                "/api/auth/register",
                json={
                    "username": "stud_grace",
                    "display_name": "Grace Hopper",
                    "password": "grace-password-1",
                    "role": "learner",
                    "cohort_code": "q101",
                },
            )
            assert reg_grace.status_code == 200
            assert reg_grace.json()["user"]["cohort_id"] == cohort_id

            # Grace logs quiz score 100 and syncs pedagogy across 2 puts
            await client.put(
                "/api/progress/lessons/math-complex-braket",
                json={"completed": True, "quiz_score": 100},
            )
            p1 = await client.put(
                "/api/progress/pedagogy",
                json={
                    "mode": "merge",
                    "state": {
                        "onboarding": {
                            "completedAt": "2026-11-20T10:00:00Z",
                            "profileId": "software-engineer",
                            "score": 4,
                            "totalQuestions": 5,
                            "recommendedLessonId": "math-complex-braket",
                            "recommendedTracks": ["math"],
                        },
                        "checkpoints": {
                            "math-complex-braket:cp1": {
                                "selectedOrigIdx": 0,
                                "correct": True,
                                "answeredAt": "2026-11-20T10:05:00Z",
                            }
                        },
                        "missions": {
                            "math-complex-braket:m1": {
                                "predictSelectedIdx": 0,
                                "predictCorrect": True,
                                "verified": True,
                                "explainAck": True,
                                "completedAt": "2026-11-20T10:10:00Z",
                            }
                        },
                        "parsonsProgress": {
                            "parsons-1": {
                                "completed": True,
                                "attempts": 1,
                                "completedAt": "2026-11-20T10:15:00Z",
                            }
                        },
                        "misconceptions": {
                            "global-vs-relative-phase": {
                                "tag": "global-vs-relative-phase",
                                "count": 2,
                                "lastSeenAt": "2026-11-20T10:12:00Z",
                                "lessonId": "math-complex-braket",
                                "resolved": False,
                            }
                        },
                    },
                },
            )
            assert p1.status_code == 200

            p2 = await client.put(
                "/api/progress/pedagogy",
                json={
                    "mode": "merge",
                    "state": {
                        "checkpoints": {
                            "math-complex-braket:cp2": {
                                "selectedOrigIdx": 1,
                                "correct": True,
                                "answeredAt": "2026-11-20T10:20:00Z",
                            }
                        }
                    },
                },
            )
            assert p2.status_code == 200
            ped_merged = (await client.get("/api/progress/pedagogy")).json()["state"]
            assert "math-complex-braket:cp1" in ped_merged["checkpoints"]
            assert "math-complex-braket:cp2" in ped_merged["checkpoints"]

            # Oversized pedagogy payload > 256 KB returns 413
            oversized = await client.put(
                "/api/progress/pedagogy",
                json={
                    "mode": "replace",
                    "state": {
                        "checkpoints": {
                            f"big:{i}": {
                                "selectedOrigIdx": 0,
                                "correct": True,
                                "answeredAt": "x" * 200,
                            }
                            for i in range(1500)
                        }
                    },
                },
            )
            assert oversized.status_code == 413

            # Snapshot v3 export/import round-trips pedagogy + summary exposes challenge_progress
            snap = (await client.get("/api/progress/export")).json()
            assert snap["version"] == 3
            assert "math-complex-braket:cp1" in snap["pedagogy"]["checkpoints"]
            imp = await client.post(
                "/api/progress/import", json={"snapshot": snap, "mode": "replace"}
            )
            assert imp.status_code == 200
            assert imp.json()["imported"]["pedagogy"] == 1

            summary_res = (await client.get("/api/progress/summary")).json()
            assert len(summary_res["challenge_progress"]) == len(ALL_CHALLENGES)
            assert all("lesson_id" in cp for cp in summary_res["challenge_progress"])

            # 4. Second student submits quiz attempt with 0% -> cohort avg_quiz_score must be 50.0
            await client.post("/api/auth/logout")
            reg_zero = await client.post(
                "/api/auth/register",
                json={
                    "username": "stud_zero",
                    "display_name": "Zero Scorer",
                    "password": "zero-password-1",
                    "role": "learner",
                },
            )
            assert reg_zero.status_code == 200
            zero_id = reg_zero.json()["user"]["id"]
            await client.put(
                "/api/progress/lessons/math-complex-braket",
                json={"completed": False, "quiz_score": 0},
            )

            # Self-service password change rejects bad password then accepts new password
            bad_pw_chg = await client.post(
                "/api/auth/change-password",
                json={"current_password": "wrong-password", "new_password": "new-pass-456"},
            )
            assert bad_pw_chg.status_code == 401
            ok_pw_chg = await client.post(
                "/api/auth/change-password",
                json={"current_password": "zero-password-1", "new_password": "new-pass-456"},
            )
            assert ok_pw_chg.status_code == 200
            await client.post("/api/auth/logout")
            relogin = await client.post(
                "/api/auth/login",
                json={"username": "stud_zero", "password": "new-pass-456"},
            )
            assert relogin.status_code == 200

            # 5. Instructor checks cohort filter, avg_quiz=50.0, CSV export, learner drill-down & PATCH
            await client.post("/api/auth/logout")
            assert (
                await client.post(
                    "/api/auth/login",
                    json={"username": "prof_ada", "password": "ada-password-1"},
                )
            ).status_code == 200

            all_cohort = (await client.get("/api/instructor/cohort")).json()
            assert all_cohort["summary"]["total_learners"] == 3
            assert all_cohort["summary"]["avg_quiz_score"] == 50.0

            filtered = (
                await client.get("/api/instructor/cohort", params={"cohort_id": cohort_id})
            ).json()
            assert len(filtered["learners"]) == 1
            grace_row = filtered["learners"][0]
            assert grace_row["username"] == "stud_grace"
            assert grace_row["missions_completed"] == 1
            assert grace_row["parsons_completed"] == 1
            assert grace_row["active_misconceptions"] == 1

            csv_res = await client.get(
                "/api/instructor/cohort/export",
                params={"format": "csv", "cohort_id": cohort_id},
            )
            assert csv_res.status_code == 200
            csv_rows = list(csv.DictReader(io.StringIO(csv_res.text)))
            assert len(csv_rows) == 1
            assert csv_rows[0]["cohort_name"] == "'=Quantum101"
            assert csv_rows[0]["missions_completed"] == "1"
            assert "flashcards_mastered" not in csv_rows[0]

            drill = await client.get(f"/api/instructor/learners/{zero_id}")
            assert drill.status_code == 200
            drill_data = drill.json()
            assert drill_data["learner"]["username"] == "stud_zero"
            assert "summary" in drill_data and "pedagogy" in drill_data

            # Self-demotion blocked (400)
            self_demote = await client.patch(
                f"/api/instructor/learners/{inst_id}",
                json={"role": "learner"},
            )
            assert self_demote.status_code == 400

            # Instructor assigns cohort & resets password for stud_zero
            managed = await client.patch(
                f"/api/instructor/learners/{zero_id}",
                json={"cohort_id": cohort_id, "reset_password": "reset-pw-789"},
            )
            assert managed.status_code == 200
            assert managed.json()["learner"]["cohort_id"] == cohort_id

            await client.post("/api/auth/logout")
            login_reset = await client.post(
                "/api/auth/login",
                json={"username": "stud_zero", "password": "reset-pw-789"},
            )
            assert login_reset.status_code == 200

            # 6. Rate-limit map stays bounded in memory
            for idx in range(routes_auth._LOGIN_MAX_TRACKED_KEYS + 50):
                routes_auth._record_login_failure(f"10.0.0.{idx}:user{idx}")
            assert len(routes_auth._FAILED_LOGIN_ATTEMPTS) <= routes_auth._LOGIN_MAX_TRACKED_KEYS

        # 7. Alembic 0003 -> 0002 -> 0003 downgrade/upgrade preserves user_profiles rows
        mig_db = tmp_path / "migrate_0003.db"
        cfg = _alembic_cfg(mig_db)
        command.upgrade(cfg, "head")
        now_str = datetime.now(UTC).isoformat()
        with sqlite3.connect(mig_db) as conn:
            conn.execute(
                "INSERT INTO user_profiles (id, username, display_name, role, password_hash, cohort_id, created_at, last_active_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                ("usr-keep1", "keep_me", "Keep Me", "learner", "h", None, now_str, now_str),
            )
            conn.commit()
        command.downgrade(cfg, "0002_user_profiles_b2b")
        command.upgrade(cfg, "head")
        with sqlite3.connect(mig_db) as conn:
            kept = conn.execute(
                "SELECT username, cohort_id FROM user_profiles WHERE id='usr-keep1'"
            ).fetchone()
            assert kept == ("keep_me", None)
    finally:
        routes_auth._FAILED_LOGIN_ATTEMPTS.clear()
        app.dependency_overrides.clear()
        await engine.dispose()
        monkeypatch.delenv("AUTH_MODE", raising=False)
        monkeypatch.delenv("INSTRUCTOR_INVITE_CODE", raising=False)
        monkeypatch.delenv("SESSION_SECRET", raising=False)
        get_settings.cache_clear()
