"""Practice API routes: autograded exercises, 7 specialization capstones, and SM-2 flashcards."""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Any, Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import get_current_user
from app.db import UserProfile, get_session
from app.db.repository import AcademyRepository
from app.practice import (
    get_challenge,
    get_flashcard,
    list_challenges,
    list_flashcards,
)
from app.quantum import get_code_runner

router = APIRouter(prefix="/api/practice", tags=["practice"])


class GradeSubmissionRequest(BaseModel):
    code: str = Field(min_length=1, max_length=25000)


class FlashcardReviewRequest(BaseModel):
    rating: Literal[1, 2, 3, 4]


@router.get("/challenges")
async def get_challenges(
    kind: str | None = Query(default=None),
    track_id: str | None = Query(default=None),
    lesson_id: str | None = Query(default=None),
    session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    """List exercises/capstones merged with SQLite progress (without leaking grader scripts)."""
    repo = AcademyRepository(session, user_id=current_user.id)
    sub_map = {s.challenge_id: s for s in await repo.list_challenge_submissions()}
    items = []
    for ch in list_challenges(kind=kind, track_id=track_id, lesson_id=lesson_id):
        sub = sub_map.get(ch.id)
        items.append(
            {
                "id": ch.id,
                "kind": ch.kind,
                "track_id": ch.track_id,
                "lesson_id": ch.lesson_id,
                "difficulty": ch.difficulty,
                "estimated_minutes": ch.estimated_minutes,
                "title": ch.title.model_dump(),
                "prompt": ch.prompt.model_dump(),
                "milestones": [m.model_dump() for m in ch.milestones],
                "hints": [h.model_dump() for h in ch.hints],
                "starter_code": ch.starter_code,
                "submission": sub.model_dump() if sub else None,
            }
        )
    return {"challenges": items, "count": len(items)}


@router.get("/challenges/{challenge_id}")
async def get_challenge_detail(
    challenge_id: str,
    session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    ch = get_challenge(challenge_id)
    if ch is None:
        raise HTTPException(status_code=404, detail=f"Challenge '{challenge_id}' not found")
    repo = AcademyRepository(session, user_id=current_user.id)
    sub_map = {s.challenge_id: s for s in await repo.list_challenge_submissions()}
    sub = sub_map.get(ch.id)
    return {
        "challenge": {
            "id": ch.id,
            "kind": ch.kind,
            "track_id": ch.track_id,
            "lesson_id": ch.lesson_id,
            "difficulty": ch.difficulty,
            "estimated_minutes": ch.estimated_minutes,
            "title": ch.title.model_dump(),
            "prompt": ch.prompt.model_dump(),
            "milestones": [m.model_dump() for m in ch.milestones],
            "hints": [h.model_dump() for h in ch.hints],
            "starter_code": ch.starter_code,
            "submission": sub.model_dump() if sub else None,
        }
    }


@router.get("/challenges/{challenge_id}/solution")
async def get_challenge_reference_solution(
    challenge_id: str,
    _current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    ch = get_challenge(challenge_id)
    if ch is None:
        raise HTTPException(status_code=404, detail=f"Challenge '{challenge_id}' not found")
    return {"challenge_id": ch.id, "reference_solution": ch.reference_solution}


@router.post("/challenges/{challenge_id}/grade")
async def grade_challenge_submission(
    challenge_id: str,
    payload: GradeSubmissionRequest,
    session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    ch = get_challenge(challenge_id)
    if ch is None:
        raise HTTPException(status_code=404, detail=f"Challenge '{challenge_id}' not found")
    grade_res = await get_code_runner().grade_challenge(ch, payload.code)
    repo = AcademyRepository(session, user_id=current_user.id)
    sub = await repo.record_challenge_submission(
        challenge_id=challenge_id,
        passed=grade_res.passed,
        passed_tests=grade_res.passed_tests,
        total_tests=grade_res.total_tests,
        code=payload.code,
    )
    out = grade_res.model_dump()
    out["submission"] = sub.model_dump()
    return out


@router.get("/flashcards")
async def get_flashcards(
    track_id: str | None = Query(default=None),
    session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    """Return flashcards with live SM-2 review state and due counters."""
    repo = AcademyRepository(session, user_id=current_user.id)
    rev_map = {r.card_id: r for r in await repo.list_flashcard_reviews()}
    now = datetime.now(UTC)
    cards = list_flashcards(track_id=track_id)

    due_count = 0
    mastered_count = 0
    enriched = []
    for fc in cards:
        rev = rev_map.get(fc.id)
        is_due = True
        if rev is not None:
            due_dt = datetime.fromisoformat(rev.due_at)
            if due_dt.tzinfo is None:
                due_dt = due_dt.replace(tzinfo=UTC)
            is_due = due_dt <= now
            if rev.repetitions >= 2 and rev.interval_days >= 6:
                mastered_count += 1
        if is_due:
            due_count += 1

        enriched.append(
            {
                "id": fc.id,
                "track_id": fc.track_id,
                "lesson_id": fc.lesson_id,
                "tags": fc.tags,
                "front": fc.front.model_dump(),
                "front_tex": fc.front_tex,
                "back": fc.back.model_dump(),
                "back_tex": fc.back_tex,
                "is_due": is_due,
                "review": rev.model_dump() if rev else None,
            }
        )

    return {
        "flashcards": enriched,
        "summary": {
            "total": len(cards),
            "due": due_count,
            "mastered": mastered_count,
        },
    }


@router.post("/flashcards/{card_id}/review")
async def review_flashcard(
    card_id: str,
    payload: FlashcardReviewRequest,
    session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    if get_flashcard(card_id) is None:
        raise HTTPException(status_code=404, detail=f"Flashcard '{card_id}' not found")
    repo = AcademyRepository(session, user_id=current_user.id)
    record = await repo.record_flashcard_review(card_id=card_id, rating=payload.rating)
    return {"review": record.model_dump()}
