"""Tests for local-first architectural seams: async CodeRunner, Content Pack loader, and Alembic."""

from __future__ import annotations

import asyncio
import sqlite3
from pathlib import Path

import pytest
from alembic.config import Config

from alembic import command
from app.config import BASE_DIR
from app.curriculum.pack_loader import load_content_packs
from app.practice.grader import grade_submission
from app.quantum.qec_stim import StimThresholdRequest
from app.quantum.runner import LocalSubprocessRunner
from app.quantum.sandbox import SANDBOX_TEMPLATES, SandboxRequest


@pytest.mark.asyncio
async def test_async_code_runner_keeps_event_loop_responsive() -> None:
    runner = LocalSubprocessRunner(max_concurrent=2)
    stop_heartbeat = asyncio.Event()
    ticks = 0

    async def heartbeat() -> None:
        nonlocal ticks
        while not stop_heartbeat.is_set():
            ticks += 1
            await asyncio.sleep(0.015)

    async def workload():
        sb_req = SandboxRequest(code=SANDBOX_TEMPLATES["bell_aer"]["code"])
        stim_req = StimThresholdRequest(
            distances=[3, 5],
            noise_rates=[0.003, 0.012],
            shots=500,
            seed=7,
        )
        sb_res, stim_res = await asyncio.gather(
            runner.run_sandbox(sb_req),
            runner.run_stim_threshold(stim_req),
        )
        stop_heartbeat.set()
        return sb_res, stim_res

    (_, (sb_res, stim_res)) = await asyncio.gather(heartbeat(), workload())
    assert ticks >= 3
    assert sb_res.success is True
    assert "Counts:" in sb_res.stdout
    assert stim_res["distances"] == [3, 5]


def test_declarative_content_pack_loader_markdown_and_filtering(tmp_path: Path) -> None:
    packs_root = tmp_path / "packs"
    pack_dir = packs_root / "demo-qcvv"
    (pack_dir / "tracks" / "sections").mkdir(parents=True)
    (pack_dir / "challenges" / "ch-qcvv-rabi").mkdir(parents=True)
    (pack_dir / "flashcards").mkdir(parents=True)

    (pack_dir / "pack.yaml").write_text(
        "id: demo-qcvv\nversion: 0.1.0\ntier: pro\n",
        encoding="utf-8",
    )
    (pack_dir / "tracks" / "sections" / "l1_s1_es.md").write_text(
        "Las oscilaciones de Rabi gobiernan los pulsos $\\pi$ en transmons.",
        encoding="utf-8",
    )
    (pack_dir / "tracks" / "sections" / "l1_s1_en.md").write_text(
        "Rabi oscillations calibrate $\\pi$-pulses on superconducting transmons.",
        encoding="utf-8",
    )

    def _lesson_yaml(idx: int, lid: str) -> str:
        body_block = (
            "        body_es_file: sections/l1_s1_es.md\n"
            "        body_en_file: sections/l1_s1_en.md\n"
            if idx == 1
            else "        body:\n          es: 'Contenido base'\n          en: 'Base content'\n"
        )
        return (
            f"  - id: {lid}\n"
            f"    track_id: spec-qcvv-demo\n"
            f"    order: {idx}\n"
            f"    title:\n      es: 'Lección {idx}'\n      en: 'Lesson {idx}'\n"
            f"    summary:\n      es: 'Resumen {idx}'\n      en: 'Summary {idx}'\n"
            f"    difficulty: advanced\n"
            f"    estimated_minutes: 25\n"
            f"    learning_objectives:\n"
            f"      - es: 'Obj 1'\n        en: 'Obj 1'\n"
            f"      - es: 'Obj 2'\n        en: 'Obj 2'\n"
            f"    sections:\n"
            f"      - title:\n          es: 'Sec 1'\n          en: 'Sec 1'\n"
            f"{body_block}"
            f"      - title:\n          es: 'Sec 2'\n          en: 'Sec 2'\n"
            f"        body:\n          es: 'Cuerpo 2'\n          en: 'Body 2'\n"
            f"    lab:\n"
            f"      kind: bloch\n"
            f"      title:\n        es: 'Lab'\n        en: 'Lab'\n"
            f"      instructions:\n        es: 'Inst'\n        en: 'Inst'\n"
            f"    quiz:\n"
            f"      - id: q1-{lid}\n        prompt:\n          es: 'P1'\n          en: 'Q1'\n"
            f"        options:\n          - es: 'A'\n            en: 'A'\n"
            f"          - es: 'B'\n            en: 'B'\n"
            f"          - es: 'C'\n            en: 'C'\n"
            f"        correct_index: 0\n        explanation:\n          es: 'E1'\n          en: 'E1'\n"
            f"      - id: q2-{lid}\n        prompt:\n          es: 'P2'\n          en: 'Q2'\n"
            f"        options:\n          - es: 'A'\n            en: 'A'\n"
            f"          - es: 'B'\n            en: 'B'\n"
            f"          - es: 'C'\n            en: 'C'\n"
            f"        correct_index: 1\n        explanation:\n          es: 'E2'\n          en: 'E2'\n"
            f"    references:\n"
            f"      - title: 'QCVV Ref'\n        authors_or_org: 'Author'\n        year: 2025\n        url: 'https://example.org'\n"
        )

    track_yaml = (
        "id: spec-qcvv-demo\n"
        "category: specialization\n"
        "phase_order: 11\n"
        "title:\n  es: 'Control y QCVV'\n  en: 'Quantum Control & QCVV'\n"
        "subtitle:\n  es: 'Pulsos'\n  en: 'Pulses'\n"
        "description:\n  es: 'Pack demo'\n  en: 'Demo pack'\n"
        "badge: 'SPEC 8'\n"
        "color_token: '--accent'\n"
        "lessons:\n"
        + _lesson_yaml(1, "qcvv-rabi")
        + _lesson_yaml(2, "qcvv-rb")
    )
    (pack_dir / "tracks" / "qcvv.yaml").write_text(track_yaml, encoding="utf-8")

    cdir = pack_dir / "challenges" / "ch-qcvv-rabi"
    (cdir / "meta.yaml").write_text(
        "id: ch-qcvv-rabi\n"
        "kind: exercise\n"
        "track_id: spec-qcvv-demo\n"
        "lesson_id: qcvv-rabi\n"
        "difficulty: advanced\n"
        "estimated_minutes: 15\n"
        "title:\n  es: 'Pulso Rabi pi'\n  en: 'Rabi pi Pulse'\n"
        "prompt:\n  es: 'Devuelve P(|1>) = sin^2(theta/2)'\n  en: 'Return P(|1>) = sin^2(theta/2)'\n"
        "milestones:\n"
        "  - es: 'M1'\n    en: 'M1'\n"
        "  - es: 'M2'\n    en: 'M2'\n"
        "hints:\n"
        "  - es: 'H1'\n    en: 'H1'\n"
        "  - es: 'H2'\n    en: 'H2'\n",
        encoding="utf-8",
    )
    (cdir / "starter.py").write_text(
        "def rabi_p1(theta: float) -> float:\n    return 0.0\n",
        encoding="utf-8",
    )
    (cdir / "solution.py").write_text(
        "import math\ndef rabi_p1(theta: float) -> float:\n    return math.sin(theta / 2.0) ** 2\n",
        encoding="utf-8",
    )
    (cdir / "grader.py").write_text(
        "import math\n"
        "fn = ns['rabi_p1']\n"
        "check('Inversion en pi', 'Flip at pi', lambda: abs(fn(math.pi) - 1.0) < 1e-6)\n",
        encoding="utf-8",
    )

    (pack_dir / "flashcards" / "cards.yaml").write_text(
        "- id: fc-demo-rabi\n"
        "  track_id: spec-qcvv-demo\n"
        "  lesson_id: qcvv-rabi\n"
        "  front:\n    es: '¿Qué es pulso π?'\n    en: 'What is a π pulse?'\n"
        "  back:\n    es: 'Inversión |0> <-> |1>'\n    en: 'Full |0> <-> |1> inversion'\n",
        encoding="utf-8",
    )

    loaded = load_content_packs(packs_dir=packs_root, enabled_packs="*")
    assert loaded.pack_ids == ["demo-qcvv"]
    assert len(loaded.tracks) == 1
    assert "Rabi" in loaded.tracks[0].lessons[0].sections[0].body.es
    assert len(loaded.challenges) == 1
    assert len(loaded.flashcards) == 1

    ch = loaded.challenges[0]
    assert grade_submission(ch, ch.reference_solution).passed is True
    assert grade_submission(ch, ch.starter_code).passed is False

    disabled = load_content_packs(packs_dir=packs_root, enabled_packs="none")
    assert disabled.pack_ids == []
    assert disabled.tracks == []

    # Guard against path escape
    (pack_dir / "tracks" / "sections" / "l1_s1_es.md").unlink()
    (pack_dir / "tracks" / "qcvv.yaml").write_text(
        track_yaml.replace("sections/l1_s1_es.md", "../../../etc/passwd"),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="escapes pack directory"):
        load_content_packs(packs_dir=packs_root, enabled_packs="*")


def test_alembic_upgrade_creates_all_schema_tables(tmp_path: Path) -> None:
    db_file = tmp_path / "alembic_verify.db"
    backend_dir = BASE_DIR
    cfg = Config(str(backend_dir / "alembic.ini"))
    cfg.set_main_option("script_location", str(backend_dir / "alembic"))
    cfg.set_main_option("sqlalchemy.url", f"sqlite:///{db_file.as_posix()}")

    command.upgrade(cfg, "head")

    with sqlite3.connect(db_file) as conn:
        tables = {
            row[0]
            for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
        }

    expected = {
        "alembic_version",
        "cohorts",
        "user_profiles",
        "user_pedagogy_state",
        "lesson_progress",
        "user_notes",
        "saved_circuits",
        "radar_items",
        "micro_lessons",
        "sync_logs",
        "challenge_submissions",
        "flashcard_reviews",
    }
    assert expected.issubset(tables)

    with sqlite3.connect(db_file) as conn:
        cols = {row[1] for row in conn.execute("PRAGMA table_info(user_profiles)").fetchall()}
    assert "cohort_id" in cols


@pytest.mark.asyncio
async def test_init_db_fresh_and_legacy_db_upgrade_with_alembic(tmp_path: Path) -> None:
    from sqlalchemy import create_engine
    from sqlalchemy.ext.asyncio import create_async_engine

    from app.db.database import init_db
    from app.db.models import Base

    backend_dir = BASE_DIR

    # 1. Fresh DB initialized via init_db(), then upgraded via Alembic CLI
    fresh_db = tmp_path / "fresh.db"
    fresh_engine = create_async_engine(f"sqlite+aiosqlite:///{fresh_db.as_posix()}")
    await init_db(fresh_engine)
    await fresh_engine.dispose()

    fresh_cfg = Config(str(backend_dir / "alembic.ini"))
    fresh_cfg.set_main_option("script_location", str(backend_dir / "alembic"))
    fresh_cfg.set_main_option("sqlalchemy.url", f"sqlite:///{fresh_db.as_posix()}")
    command.upgrade(fresh_cfg, "head")

    with sqlite3.connect(fresh_db) as conn:
        ver = conn.execute("SELECT version_num FROM alembic_version").fetchone()
    assert ver == ("0003_pedagogy_and_cohorts",)

    # 2. Legacy pre-Alembic DB with existing data -> init_db() -> alembic upgrade head
    legacy_db = tmp_path / "legacy_with_data.db"
    sync_engine = create_engine(f"sqlite:///{legacy_db.as_posix()}")
    Base.metadata.create_all(sync_engine)
    sync_engine.dispose()

    with sqlite3.connect(legacy_db) as conn:
        conn.execute(
            "INSERT INTO user_profiles (id, username, display_name, role, password_hash, created_at, last_active_at) "
            "VALUES ('local-default', 'local', 'Local Learner', 'learner', '', '2026-11-20T00:00:00Z', '2026-11-20T00:00:00Z')"
        )
        conn.execute(
            "INSERT INTO lesson_progress (user_id, lesson_id, completed, best_quiz_score, attempts, updated_at) "
            "VALUES ('local-default', 'math-complex-braket', 1, 95, 2, '2026-11-20T00:00:00Z')"
        )
        conn.execute(
            "INSERT INTO user_notes (user_id, lesson_id, content, updated_at) "
            "VALUES ('local-default', 'math-complex-braket', 'Keep my note', '2026-11-20T00:00:00Z')"
        )
        conn.commit()

    legacy_engine = create_async_engine(f"sqlite+aiosqlite:///{legacy_db.as_posix()}")
    await init_db(legacy_engine)
    await legacy_engine.dispose()

    legacy_cfg = Config(str(backend_dir / "alembic.ini"))
    legacy_cfg.set_main_option("script_location", str(backend_dir / "alembic"))
    legacy_cfg.set_main_option("sqlalchemy.url", f"sqlite:///{legacy_db.as_posix()}")
    command.upgrade(legacy_cfg, "head")

    with sqlite3.connect(legacy_db) as conn:
        ver = conn.execute("SELECT version_num FROM alembic_version").fetchone()
        lp = conn.execute(
            "SELECT completed, best_quiz_score FROM lesson_progress "
            "WHERE user_id = 'local-default' AND lesson_id = 'math-complex-braket'"
        ).fetchone()
        note = conn.execute(
            "SELECT content FROM user_notes "
            "WHERE user_id = 'local-default' AND lesson_id = 'math-complex-braket'"
        ).fetchone()
    assert ver == ("0003_pedagogy_and_cohorts",)
    assert lp == (1, 95)
    assert note == ("Keep my note",)


def test_bundled_pro2_content_packs_loading_and_filtering() -> None:
    all_loaded = load_content_packs(enabled_packs="*")
    assert all_loaded.pack_ids == [
        "pro-ftqc-engineering",
        "pro-qcvv-control",
        "pro-qit-shadows-tn",
    ]
    assert len(all_loaded.tracks) == 3
    assert sum(len(t.lessons) for t in all_loaded.tracks) == 12
    assert len(all_loaded.challenges) == 18
    assert len(all_loaded.flashcards) == 24

    only_qcvv = load_content_packs(enabled_packs="pro-qcvv-control")
    assert only_qcvv.pack_ids == ["pro-qcvv-control"]
    assert len(only_qcvv.tracks) == 1
    assert len(only_qcvv.challenges) == 6
    assert len(only_qcvv.flashcards) == 8

    none_loaded = load_content_packs(enabled_packs="none")
    assert none_loaded.pack_ids == []
    assert none_loaded.tracks == []
