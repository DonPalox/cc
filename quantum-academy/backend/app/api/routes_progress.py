"""Progress, personal notes, saved circuits, and JSON Export/Import routes."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from typing import Any, Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import get_current_user
from app.curriculum import get_all_lessons, get_lesson, get_tracks
from app.db import UserProfile, get_session
from app.db.repository import (
    AcademyRepository,
    AcademySnapshot,
    PedagogyStatePayload,
    SavedCircuitCreate,
)
from app.practice import list_challenges, list_flashcards

router = APIRouter(prefix="/api/progress", tags=["progress"])

MAX_PEDAGOGY_JSON_BYTES = 262_144


class ProgressUpdateRequest(BaseModel):
    completed: bool | None = None
    quiz_score: int | None = Field(default=None, ge=0, le=100)


class NoteUpdateRequest(BaseModel):
    content: str = Field(max_length=50000)


class PedagogyUpdateRequest(BaseModel):
    state: PedagogyStatePayload
    mode: Literal["merge", "replace"] = "merge"


class ImportRequest(BaseModel):
    snapshot: AcademySnapshot
    mode: Literal["merge", "replace"] = "merge"


async def compute_learner_summary(
    session: AsyncSession, user_id: str
) -> dict[str, Any]:
    """Compute curriculum and practice mastery metrics for one learner profile."""
    repo = AcademyRepository(session, user_id=user_id)
    progress = await repo.list_progress()
    notes = await repo.list_notes()
    circuits = await repo.list_circuits()

    prog_map = {p.lesson_id: p for p in progress}
    tracks_summary = []
    for track in get_tracks():
        total = len(track.lessons)
        completed_count = sum(
            1 for lesson in track.lessons if prog_map.get(lesson.id) and prog_map[lesson.id].completed
        )
        tracks_summary.append(
            {
                "track_id": track.id,
                "completed": completed_count,
                "total": total,
                "percent": round((completed_count / total) * 100) if total else 0,
            }
        )

    all_lessons = get_all_lessons()
    active_lesson_ids = {lesson.id for lesson in all_lessons}
    total_lessons = len(all_lessons)
    total_completed = sum(1 for lesson in all_lessons if prog_map.get(lesson.id) and prog_map[lesson.id].completed)
    scored = [
        p.best_quiz_score
        for p in progress
        if p.lesson_id in active_lesson_ids and (p.attempts > 0 or p.best_quiz_score > 0)
    ]
    avg_quiz_score = round(sum(scored) / len(scored), 1) if scored else 0.0

    submissions = await repo.list_challenge_submissions()
    sub_map = {s.challenge_id: s for s in submissions}
    exercises = list_challenges(kind="exercise")
    capstones = list_challenges(kind="capstone")
    exercises_passed = sum(1 for c in exercises if sub_map.get(c.id) and sub_map[c.id].passed)
    capstones_passed = sum(1 for c in capstones if sub_map.get(c.id) and sub_map[c.id].passed)

    reviews = await repo.list_flashcard_reviews()
    rev_map = {r.card_id: r for r in reviews}
    flashcards = list_flashcards()
    now = datetime.now(UTC)
    flashcards_due = 0
    flashcards_mastered = 0
    for fc in flashcards:
        rev = rev_map.get(fc.id)
        if rev is None:
            flashcards_due += 1
        else:
            due_dt = datetime.fromisoformat(rev.due_at)
            if due_dt.tzinfo is None:
                due_dt = due_dt.replace(tzinfo=UTC)
            if due_dt <= now:
                flashcards_due += 1
            if rev.repetitions >= 2 and rev.interval_days >= 6:
                flashcards_mastered += 1

    return {
        "overall": {
            "completed": total_completed,
            "total": total_lessons,
            "percent": round((total_completed / total_lessons) * 100) if total_lessons else 0,
            "avg_quiz_score": avg_quiz_score,
        },
        "practice": {
            "exercises_passed": exercises_passed,
            "exercises_total": len(exercises),
            "capstones_passed": capstones_passed,
            "capstones_total": len(capstones),
            "flashcards_due": flashcards_due,
            "flashcards_mastered": flashcards_mastered,
            "flashcards_total": len(flashcards),
        },
        "tracks": tracks_summary,
        "lessons": [p.model_dump() for p in progress],
        "notes": [n.model_dump() for n in notes],
        "circuits": [c.model_dump() for c in circuits],
        "challenge_progress": [
            {
                "challenge_id": c.id,
                "lesson_id": c.lesson_id,
                "passed": bool(sub_map.get(c.id) and sub_map[c.id].passed),
                "attempts": int(sub_map[c.id].attempts) if sub_map.get(c.id) else 0,
                "passed_tests": int(sub_map[c.id].passed_tests) if sub_map.get(c.id) else 0,
                "total_tests": int(sub_map[c.id].total_tests) if sub_map.get(c.id) else 0,
            }
            for c in (*exercises, *capstones)
        ],
    }


@router.get("/pedagogy")
async def get_pedagogy_state(
    session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    """Return server-synced pedagogy state (onboarding, checkpoints, missions, Parsons)."""
    repo = AcademyRepository(session, user_id=current_user.id)
    state, updated_at = await repo.get_pedagogy_state()
    return {"state": state, "updated_at": updated_at}


@router.put("/pedagogy")
async def update_pedagogy_state(
    payload: PedagogyUpdateRequest,
    session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    """Merge or replace server-synced pedagogy state."""
    raw_bytes = len(json.dumps(payload.state.model_dump(exclude_none=True), ensure_ascii=False).encode("utf-8"))
    if raw_bytes > MAX_PEDAGOGY_JSON_BYTES:
        raise HTTPException(
            status_code=413,
            detail="Pedagogy state payload exceeds 256 KB limit",
        )
    repo = AcademyRepository(session, user_id=current_user.id)
    state, updated_at = await repo.upsert_pedagogy_state(payload.state, mode=payload.mode)
    return {"state": state, "updated_at": updated_at}


@router.get("/summary")
async def get_progress_summary(
    session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    """Return student mastery across tracks, lesson records, notes, and saved circuits."""
    return await compute_learner_summary(session, current_user.id)


class SkipAnswers(BaseModel):
    answers: dict[str, int]


def _skip_questions(lesson_id: str):
    lesson = get_lesson(lesson_id)
    if lesson is None:
        raise HTTPException(status_code=404, detail="Unknown lesson")
    # Include a reasoning item and sample across the lesson quiz.
    reasoning = next((q for q in lesson.quiz if q.tier2_options), lesson.quiz[0])
    others = [q for q in lesson.quiz if q.id != reasoning.id]
    return [reasoning, others[0], *([others[-1]] if len(others) > 1 else [])]


@router.get("/lessons/{lesson_id}/skip-exam")
async def skip_exam(lesson_id: str, current_user: UserProfile = Depends(get_current_user)):
    questions = _skip_questions(lesson_id)
    return {"questions": [q.model_dump(include={
        "id", "prompt", "options", "tier2_prompt", "tier2_options",
    }) for q in questions]}


@router.post("/lessons/{lesson_id}/skip-exam")
async def grade_skip_exam(
    lesson_id: str, payload: SkipAnswers, session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
):
    questions = _skip_questions(lesson_id)
    correct = [
        payload.answers.get(q.id) == q.correct_index and (
            not q.tier2_options or payload.answers.get(q.id + ":reason") == q.tier2_correct_index
        )
        for q in questions
    ]
    passed = all(correct)
    if passed:
        repo = AcademyRepository(session, user_id=current_user.id)
        await repo.upsert_progress(lesson_id=lesson_id, completed=True)
    return {"passed": passed, "correct": sum(correct), "total": len(questions)}


@router.put("/lessons/{lesson_id}")
async def update_lesson_progress(
    lesson_id: str,
    payload: ProgressUpdateRequest,
    session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    if get_lesson(lesson_id) is None:
        raise HTTPException(status_code=404, detail=f"Lesson '{lesson_id}' not found")
    repo = AcademyRepository(session, user_id=current_user.id)
    record = await repo.upsert_progress(
        lesson_id=lesson_id,
        completed=payload.completed,
        quiz_score=payload.quiz_score,
    )
    return record.model_dump()


@router.put("/notes/{lesson_id}")
async def update_lesson_note(
    lesson_id: str,
    payload: NoteUpdateRequest,
    session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    if get_lesson(lesson_id) is None:
        raise HTTPException(status_code=404, detail=f"Lesson '{lesson_id}' not found")
    repo = AcademyRepository(session, user_id=current_user.id)
    record = await repo.upsert_note(lesson_id=lesson_id, content=payload.content)
    return record.model_dump()


@router.get("/circuits")
async def list_saved_circuits(
    session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    repo = AcademyRepository(session, user_id=current_user.id)
    return {"circuits": [c.model_dump() for c in await repo.list_circuits()]}


@router.post("/circuits")
async def save_circuit(
    payload: SavedCircuitCreate,
    session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    repo = AcademyRepository(session, user_id=current_user.id)
    created = await repo.create_circuit(payload)
    return created.model_dump()


@router.delete("/circuits/{circuit_id}")
async def delete_saved_circuit(
    circuit_id: str,
    session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    repo = AcademyRepository(session, user_id=current_user.id)
    deleted = await repo.delete_circuit(circuit_id)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Circuit '{circuit_id}' not found")
    return {"deleted": True, "id": circuit_id}


@router.get("/export")
async def export_progress_snapshot(
    session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    repo = AcademyRepository(session, user_id=current_user.id)
    snap = await repo.export_snapshot()
    return snap.model_dump()


@router.post("/import")
async def import_progress_snapshot(
    payload: ImportRequest,
    session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    repo = AcademyRepository(session, user_id=current_user.id)
    counts = await repo.import_snapshot(payload.snapshot, mode=payload.mode)
    return {"imported": counts, "mode": payload.mode}
