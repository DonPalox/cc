"""B2B / Classroom Instructor cohort analytics and CSV/JSON reporting endpoints."""

from __future__ import annotations

import csv
import io
import json
import re
import uuid
from collections import defaultdict
from typing import Any, Literal

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from pydantic import BaseModel, Field
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.routes_auth import clear_login_failures_for_username
from app.api.routes_progress import compute_learner_summary
from app.auth import hash_password_async, require_instructor
from app.config import get_settings
from app.curriculum import get_all_lessons, get_tracks
from app.db import (
    DEFAULT_LOCAL_USER_ID,
    ChallengeSubmission,
    Cohort,
    FlashcardReview,
    LessonProgress,
    UserPedagogyState,
    UserProfile,
    get_session,
)
from app.db.models import utcnow
from app.db.repository import AcademyRepository, normalize_pedagogy_dict
from app.practice import list_challenges, list_flashcards

router = APIRouter(prefix="/api/instructor", tags=["instructor"])

_CSV_FORMULA_PREFIXES = ("=", "+", "-", "@", "\t", "\r")
_COHORT_CODE_RE = re.compile(r"^[A-Z0-9_-]{3,32}$")


def _sanitize_csv_cell(val: Any) -> Any:
    """Prevent CSV formula injection (DDE/Excel) on user-controlled string cells."""
    if isinstance(val, str) and val.startswith(_CSV_FORMULA_PREFIXES):
        return f"'{val}"
    return val


class CreateCohortRequest(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    code: str = Field(default="", max_length=32)
    description: str = Field(default="", max_length=500)


class LearnerManageRequest(BaseModel):
    role: Literal["learner", "instructor"] | None = None
    cohort_id: str | None = None
    reset_password: str | None = Field(default=None, min_length=4, max_length=128)


def _cohort_to_dict(cohort: Cohort, member_count: int = 0) -> dict[str, Any]:
    return {
        "id": cohort.id,
        "name": cohort.name,
        "code": cohort.code,
        "description": cohort.description,
        "created_by": cohort.created_by,
        "member_count": member_count,
        "created_at": cohort.created_at.isoformat(),
    }


def _loads_pedagogy(raw: str | None) -> dict[str, Any]:
    if not raw:
        return normalize_pedagogy_dict({})
    try:
        parsed = json.loads(raw)
    except (json.JSONDecodeError, TypeError):
        return normalize_pedagogy_dict({})
    return normalize_pedagogy_dict(parsed)


async def _list_cohorts_with_counts(session: AsyncSession) -> list[dict[str, Any]]:
    cohorts = (await session.scalars(select(Cohort).order_by(Cohort.created_at.desc()))).all()
    count_rows = (
        await session.execute(
            select(UserProfile.cohort_id, func.count())
            .where(
                UserProfile.id != DEFAULT_LOCAL_USER_ID,
                UserProfile.cohort_id.is_not(None),
            )
            .group_by(UserProfile.cohort_id)
        )
    ).all()
    counts = {cid: int(cnt) for cid, cnt in count_rows if cid}
    return [_cohort_to_dict(c, counts.get(c.id, 0)) for c in cohorts]


async def _build_cohort_payload(
    session: AsyncSession, cohort_id: str | None = None
) -> dict[str, Any]:
    settings = get_settings()
    all_profiles = (
        await session.scalars(
            select(UserProfile).order_by(UserProfile.created_at.asc())
        )
    ).all()

    cohorts_list = await _list_cohorts_with_counts(session)
    cohort_rows = (await session.scalars(select(Cohort))).all()
    cohort_map = {c.id: c for c in cohort_rows}

    non_default = [p for p in all_profiles if p.id != DEFAULT_LOCAL_USER_ID]
    base_profiles = (
        non_default if (settings.auth_mode == "profiles" and non_default) else all_profiles
    )

    if cohort_id:
        if cohort_id == "unassigned":
            selected_profiles = [p for p in base_profiles if p.cohort_id is None]
        elif cohort_id in cohort_map:
            selected_profiles = [p for p in base_profiles if p.cohort_id == cohort_id]
        else:
            raise HTTPException(status_code=404, detail=f"Cohort '{cohort_id}' not found.")
    else:
        selected_profiles = base_profiles

    tracks = get_tracks()
    all_lessons = get_all_lessons()
    active_lesson_ids = {lesson.id for lesson in all_lessons}
    total_lessons = len(all_lessons)

    exercises = list_challenges(kind="exercise")
    exercise_ids = {c.id for c in exercises}
    exercises_total = len(exercises)

    capstones = list_challenges(kind="capstone")
    capstone_ids = {c.id for c in capstones}
    capstones_total = len(capstones)

    flashcards = list_flashcards()
    flashcard_ids = {fc.id for fc in flashcards}
    flashcards_total = len(flashcards)

    track_totals: dict[str, dict[str, Any]] = {
        t.id: {
            "track_id": t.id,
            "title": t.title.model_dump(),
            "lessons_total": len(t.lessons),
            "completed_sum": 0,
        }
        for t in tracks
    }

    selected_user_ids = [p.id for p in selected_profiles]
    progress_by_user: dict[str, dict[str, tuple[bool, int, int]]] = defaultdict(dict)
    passed_challenges_by_user: dict[str, set[str]] = defaultdict(set)
    mastered_cards_by_user: dict[str, set[str]] = defaultdict(set)
    pedagogy_by_user: dict[str, dict[str, Any]] = {}

    if selected_user_ids:
        prog_rows = (
            await session.execute(
                select(
                    LessonProgress.user_id,
                    LessonProgress.lesson_id,
                    LessonProgress.completed,
                    LessonProgress.best_quiz_score,
                    LessonProgress.attempts,
                ).where(LessonProgress.user_id.in_(selected_user_ids))
            )
        ).all()
        for uid, lid, completed, best_score, attempts in prog_rows:
            progress_by_user[uid][lid] = (bool(completed), int(best_score), int(attempts))

        sub_rows = (
            await session.execute(
                select(
                    ChallengeSubmission.user_id,
                    ChallengeSubmission.challenge_id,
                ).where(
                    ChallengeSubmission.user_id.in_(selected_user_ids),
                    ChallengeSubmission.passed.is_(True),
                )
            )
        ).all()
        for uid, cid in sub_rows:
            passed_challenges_by_user[uid].add(cid)

        rev_rows = (
            await session.execute(
                select(
                    FlashcardReview.user_id,
                    FlashcardReview.card_id,
                ).where(
                    FlashcardReview.user_id.in_(selected_user_ids),
                    FlashcardReview.repetitions >= 2,
                    FlashcardReview.interval_days >= 6,
                )
            )
        ).all()
        for uid, card_id in rev_rows:
            mastered_cards_by_user[uid].add(card_id)

        ped_rows = (
            await session.execute(
                select(
                    UserPedagogyState.user_id,
                    UserPedagogyState.state_json,
                ).where(UserPedagogyState.user_id.in_(selected_user_ids))
            )
        ).all()
        for uid, raw_json in ped_rows:
            pedagogy_by_user[uid] = _loads_pedagogy(raw_json)

    learners: list[dict[str, Any]] = []
    for prof in selected_profiles:
        prog_map = progress_by_user.get(prof.id, {})
        for track in tracks:
            completed_in_track = sum(
                1 for lesson in track.lessons if prog_map.get(lesson.id, (False, 0, 0))[0]
            )
            track_totals[track.id]["completed_sum"] += completed_in_track

        total_completed = sum(
            1 for lesson in all_lessons if prog_map.get(lesson.id, (False, 0, 0))[0]
        )
        completion_percent = (
            round((total_completed / total_lessons) * 100) if total_lessons else 0
        )
        scored = [
            best_score
            for lid, (_comp, best_score, attempts) in prog_map.items()
            if lid in active_lesson_ids and (attempts > 0 or best_score > 0)
        ]
        avg_quiz_score = round(sum(scored) / len(scored), 1) if scored else 0.0

        passed_set = passed_challenges_by_user.get(prof.id, set())
        exercises_passed = len(passed_set & exercise_ids)
        capstones_passed = len(passed_set & capstone_ids)

        mastered_set = mastered_cards_by_user.get(prof.id, set())
        flashcards_mastered = len(mastered_set & flashcard_ids)

        ped = pedagogy_by_user.get(prof.id, normalize_pedagogy_dict({}))
        missions_completed = sum(
            1
            for m in ped.get("missions", {}).values()
            if m.get("completedAt") or (m.get("verified") and m.get("explainAck"))
        )
        parsons_completed = sum(
            1 for p in ped.get("parsonsProgress", {}).values() if p.get("completed")
        )
        active_misconceptions = sum(
            1
            for mc in ped.get("misconceptions", {}).values()
            if not mc.get("resolved") and int(mc.get("count", 0)) > 0
        )
        onboarding_profile = (
            ped.get("onboarding", {}).get("profileId")
            if isinstance(ped.get("onboarding"), dict)
            else None
        )
        cohort_obj = cohort_map.get(prof.cohort_id) if prof.cohort_id else None

        learners.append(
            {
                "user_id": prof.id,
                "username": prof.username,
                "display_name": prof.display_name,
                "role": prof.role,
                "cohort_id": prof.cohort_id,
                "cohort_name": cohort_obj.name if cohort_obj else "",
                "lessons_completed": total_completed,
                "lessons_total": total_lessons,
                "completion_percent": completion_percent,
                "avg_quiz_score": avg_quiz_score,
                "quiz_attempted_lessons": len(scored),
                "exercises_passed": exercises_passed,
                "exercises_total": exercises_total,
                "capstones_passed": capstones_passed,
                "capstones_total": capstones_total,
                "flashcards_mastered": flashcards_mastered,
                "flashcards_total": flashcards_total,
                "onboarding_profile": onboarding_profile,
                "missions_completed": missions_completed,
                "parsons_completed": parsons_completed,
                "active_misconceptions": active_misconceptions,
                "last_active_at": prof.last_active_at.isoformat(),
            }
        )

    n = len(learners)
    avg_completion = round(sum(learner["completion_percent"] for learner in learners) / n, 1) if n else 0.0
    quiz_learners = [learner["avg_quiz_score"] for learner in learners if learner["quiz_attempted_lessons"] > 0]
    avg_quiz = round(sum(quiz_learners) / len(quiz_learners), 1) if quiz_learners else 0.0
    total_challenges_passed = sum(
        learner["exercises_passed"] + learner["capstones_passed"] for learner in learners
    )

    tracks_out = []
    for t in tracks:
        entry = track_totals[t.id]
        denom = entry["lessons_total"] * n
        tracks_out.append(
            {
                "track_id": t.id,
                "title": entry["title"],
                "lessons_total": entry["lessons_total"],
                "avg_completion_percent": round((entry["completed_sum"] / denom) * 100, 1)
                if denom
                else 0.0,
            }
        )

    return {
        "auth_mode": settings.auth_mode,
        "selected_cohort_id": cohort_id,
        "cohorts": cohorts_list,
        "summary": {
            "total_learners": n,
            "avg_completion_percent": avg_completion,
            "total_challenges_passed": total_challenges_passed,
            "avg_quiz_score": avg_quiz,
        },
        "tracks": tracks_out,
        "learners": learners,
    }


@router.get("/cohorts")
async def list_cohorts(
    session: AsyncSession = Depends(get_session),
    _instructor: UserProfile = Depends(require_instructor),
) -> dict[str, Any]:
    """List all classroom cohorts and their active member counts."""
    return {"cohorts": await _list_cohorts_with_counts(session)}


@router.post("/cohorts")
async def create_cohort(
    payload: CreateCohortRequest,
    session: AsyncSession = Depends(get_session),
    instructor: UserProfile = Depends(require_instructor),
) -> dict[str, Any]:
    """Create a new classroom cohort with a unique invite code."""
    name = payload.name.strip()
    if len(name) < 2:
        raise HTTPException(status_code=400, detail="Cohort name must be at least 2 characters.")

    raw_code = payload.code.strip().upper()
    code = raw_code or f"QA-{uuid.uuid4().hex[:6].upper()}"
    if not _COHORT_CODE_RE.match(code):
        raise HTTPException(
            status_code=400,
            detail="Cohort code must be 3-32 characters of A-Z, 0-9, '_', or '-'.",
        )

    existing = (
        await session.scalars(select(Cohort).where(func.upper(Cohort.code) == code))
    ).first()
    if existing is not None:
        raise HTTPException(status_code=409, detail=f"Cohort code '{code}' already exists.")

    cohort = Cohort(
        id=f"coh-{uuid.uuid4().hex[:10]}",
        name=name,
        code=code,
        description=payload.description.strip(),
        created_by=instructor.id,
        created_at=utcnow(),
    )
    session.add(cohort)
    try:
        await session.commit()
        await session.refresh(cohort)
    except IntegrityError as exc:
        await session.rollback()
        raise HTTPException(status_code=409, detail=f"Cohort code '{code}' already exists.") from exc
    return _cohort_to_dict(cohort, member_count=0)


@router.get("/cohort")
async def get_instructor_cohort(
    cohort_id: str | None = Query(default=None),
    session: AsyncSession = Depends(get_session),
    _instructor: UserProfile = Depends(require_instructor),
) -> dict[str, Any]:
    """Return per-learner mastery, practice stats, and track completion across the cohort."""
    return await _build_cohort_payload(session, cohort_id=cohort_id)


@router.get("/cohort/export")
async def export_instructor_cohort(
    format: Literal["csv", "json"] = Query(default="csv"),
    cohort_id: str | None = Query(default=None),
    session: AsyncSession = Depends(get_session),
    _instructor: UserProfile = Depends(require_instructor),
) -> Response:
    """Download cohort progress report as CSV or JSON for instructors/universities."""
    report = await _build_cohort_payload(session, cohort_id=cohort_id)
    if format == "json":
        return Response(
            content=json.dumps(report, indent=2),
            media_type="application/json; charset=utf-8",
            headers={
                "Content-Disposition": "attachment; filename=quanta-atlas-cohort.json"
            },
        )

    buf = io.StringIO()
    writer = csv.writer(buf)
    fields = [
        "user_id",
        "username",
        "display_name",
        "role",
        "cohort_name",
        "lessons_completed",
        "lessons_total",
        "completion_percent",
        "avg_quiz_score",
        "exercises_passed",
        "exercises_total",
        "capstones_passed",
        "capstones_total",
        "missions_completed",
        "parsons_completed",
        "active_misconceptions",
        "last_active_at",
    ]
    writer.writerow(fields)
    for row in report["learners"]:
        writer.writerow([_sanitize_csv_cell(row[k]) for k in fields])

    return Response(
        content=buf.getvalue(),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": "attachment; filename=quanta-atlas-cohort.csv"},
    )


@router.get("/learners/{user_id}")
async def get_learner_detail(
    user_id: str,
    session: AsyncSession = Depends(get_session),
    _instructor: UserProfile = Depends(require_instructor),
) -> dict[str, Any]:
    """Return detailed per-learner summary, pedagogy state, and misconceptions for instructors."""
    user = await session.get(UserProfile, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail=f"Learner '{user_id}' not found.")

    cohort = await session.get(Cohort, user.cohort_id) if user.cohort_id else None
    summary = await compute_learner_summary(session, user.id)
    repo = AcademyRepository(session, user_id=user.id)
    pedagogy, pedagogy_updated_at = await repo.get_pedagogy_state()
    submissions = await repo.list_challenge_submissions()

    return {
        "learner": {
            "user_id": user.id,
            "username": user.username,
            "display_name": user.display_name,
            "role": user.role,
            "cohort_id": user.cohort_id,
            "cohort_name": cohort.name if cohort else "",
            "created_at": user.created_at.isoformat(),
            "last_active_at": user.last_active_at.isoformat(),
        },
        "summary": summary,
        "pedagogy": pedagogy,
        "pedagogy_updated_at": pedagogy_updated_at,
        "challenge_submissions": [
            {
                "challenge_id": s.challenge_id,
                "passed": s.passed,
                "passed_tests": s.passed_tests,
                "total_tests": s.total_tests,
                "attempts": s.attempts,
                "completed_at": s.completed_at,
                "updated_at": s.updated_at,
            }
            for s in submissions
        ],
    }


@router.patch("/learners/{user_id}")
async def manage_learner_profile(
    user_id: str,
    payload: LearnerManageRequest,
    session: AsyncSession = Depends(get_session),
    instructor: UserProfile = Depends(require_instructor),
) -> dict[str, Any]:
    """Update a learner's cohort assignment, role, or reset their password."""
    target = await session.get(UserProfile, user_id)
    if target is None:
        raise HTTPException(status_code=404, detail=f"Learner '{user_id}' not found.")
    if target.id == DEFAULT_LOCAL_USER_ID:
        raise HTTPException(
            status_code=400, detail="Cannot modify the local default profile."
        )

    if payload.role is not None and payload.role != target.role:
        if target.id == instructor.id and payload.role != "instructor":
            raise HTTPException(
                status_code=400, detail="Instructors cannot demote their own account."
            )
        if target.role == "instructor" and payload.role != "instructor":
            other_instructors = await session.scalar(
                select(func.count())
                .select_from(UserProfile)
                .where(
                    UserProfile.id != DEFAULT_LOCAL_USER_ID,
                    UserProfile.id != target.id,
                    UserProfile.role == "instructor",
                )
            )
            if int(other_instructors or 0) == 0:
                raise HTTPException(
                    status_code=400,
                    detail="Cannot demote the last remaining instructor.",
                )
        target.role = payload.role

    if "cohort_id" in payload.model_fields_set:
        clean_cid = (payload.cohort_id or "").strip()
        if clean_cid:
            cohort = await session.get(Cohort, clean_cid)
            if cohort is None:
                raise HTTPException(status_code=404, detail=f"Cohort '{clean_cid}' not found.")
            target.cohort_id = cohort.id
        else:
            target.cohort_id = None

    if payload.reset_password is not None:
        target.password_hash = await hash_password_async(payload.reset_password)
        clear_login_failures_for_username(target.username)

    await session.commit()
    await session.refresh(target)
    cohort = await session.get(Cohort, target.cohort_id) if target.cohort_id else None
    return {
        "updated": True,
        "learner": {
            "user_id": target.id,
            "username": target.username,
            "display_name": target.display_name,
            "role": target.role,
            "cohort_id": target.cohort_id,
            "cohort_name": cohort.name if cohort else "",
            "last_active_at": target.last_active_at.isoformat(),
        },
    }
