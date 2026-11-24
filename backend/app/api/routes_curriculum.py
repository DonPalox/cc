"""Curriculum API routes: tracks, lessons, hardware comparison, and frontier links."""

from __future__ import annotations

import json
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import get_current_user
from app.curriculum import get_hardware_platforms, get_lesson, get_tracks
from app.curriculum.exams import (
    evaluate_exam_non_coding,
    get_track_exam,
    get_track_exams,
    serialize_exam_paper,
    serialize_exam_summary,
)
from app.db import MicroLesson, RadarItem, UserProfile, get_session
from app.db.repository import AcademyRepository
from app.practice import get_challenge
from app.quantum import get_code_runner
from app.radar import serialize_micro_lesson, serialize_radar_item

router = APIRouter(prefix="/api/curriculum", tags=["curriculum"])


class TrackExamGradeRequest(BaseModel):
    variant_seed: int = Field(default=0, ge=0, le=1_000_000)
    conceptual_answers: dict[str, int] = Field(default_factory=dict)
    tier2_answers: dict[str, int] = Field(default_factory=dict)
    quantitative_answers: dict[str, float | None] = Field(default_factory=dict)
    code: str = Field(default="", max_length=25000)


@router.get("/tracks")
async def list_tracks() -> dict[str, Any]:
    """Return all 10 tracks with lightweight lesson summaries."""
    tracks = []
    for t in get_tracks():
        tracks.append(
            {
                "id": t.id,
                "category": t.category,
                "phase_order": t.phase_order,
                "title": t.title.model_dump(),
                "subtitle": t.subtitle.model_dump(),
                "description": t.description.model_dump(),
                "badge": t.badge,
                "color_token": t.color_token,
                "prerequisites": t.prerequisites,
                "lessons": [
                    {
                        "id": lesson.id,
                        "track_id": lesson.track_id,
                        "order": lesson.order,
                        "title": lesson.title.model_dump(),
                        "summary": lesson.summary.model_dump(),
                        "difficulty": lesson.difficulty,
                        "estimated_minutes": lesson.estimated_minutes,
                        "prerequisites": lesson.prerequisites,
                        "tags": lesson.tags,
                    }
                    for lesson in t.lessons
                ],
            }
        )
    return {"tracks": tracks}


@router.get("/lessons/{lesson_id}")
async def get_lesson_detail(
    lesson_id: str,
    session: AsyncSession = Depends(get_session),
) -> dict[str, Any]:
    """Return full lesson content along with related Radar items and micro-lessons."""
    lesson = get_lesson(lesson_id)
    if lesson is None:
        raise HTTPException(status_code=404, detail=f"Lesson '{lesson_id}' not found")

    radar_rows = (
        await session.scalars(
            select(RadarItem).order_by(RadarItem.impact_score.desc(), RadarItem.published_at.desc())
        )
    ).all()
    related_radar = []
    for r in radar_rows:
        mods = json.loads(r.module_ids_json or "[]")
        specs = json.loads(r.specialization_ids_json or "[]")
        if lesson.id in mods or lesson.track_id in specs:
            related_radar.append(serialize_radar_item(r))
        if len(related_radar) >= 6:
            break

    micro_rows = (
        await session.scalars(
            select(MicroLesson)
            .where(MicroLesson.specialization_id == lesson.track_id)
            .order_by(MicroLesson.created_at.desc())
            .limit(4)
        )
    ).all()

    return {
        "lesson": lesson.model_dump(),
        "related_radar": related_radar,
        "related_micro_lessons": [serialize_micro_lesson(m) for m in micro_rows],
    }


@router.get("/hardware")
async def list_hardware_platforms() -> dict[str, Any]:
    """Return benchmark table of all 6 qubit hardware modalities."""
    return {"platforms": get_hardware_platforms()}


@router.get("/exams")
async def list_track_exams() -> dict[str, Any]:
    """Return summary metadata for all summative track exams."""
    return {"exams": [serialize_exam_summary(e) for e in get_track_exams()]}


@router.get("/exams/{track_id}")
async def get_track_exam_paper(
    track_id: str,
    variant_seed: int = Query(default=0, ge=0, le=1_000_000),
) -> dict[str, Any]:
    """Return sanitized summative exam paper without answers, hints, or solutions."""
    exam = get_track_exam(track_id)
    if exam is None:
        raise HTTPException(status_code=404, detail=f"Exam for track '{track_id}' not found")
    return {"exam": serialize_exam_paper(exam, variant_seed=variant_seed)}


@router.post("/exams/{track_id}/grade")
async def grade_track_exam_submission(
    track_id: str,
    payload: TrackExamGradeRequest,
    session: AsyncSession = Depends(get_session),
    current_user: UserProfile = Depends(get_current_user),
) -> dict[str, Any]:
    """Evaluate all 3 parts of a summative track exam on the server."""
    exam = get_track_exam(track_id)
    if exam is None:
        raise HTTPException(status_code=404, detail=f"Exam for track '{track_id}' not found")
    ch = get_challenge(exam.coding_challenge_id)
    if ch is None:
        raise HTTPException(
            status_code=500, detail=f"Coding challenge '{exam.coding_challenge_id}' missing"
        )

    grade_res = await get_code_runner().grade_challenge(ch, payload.code)
    if grade_res.passed:
        repo = AcademyRepository(session, user_id=current_user.id)
        await repo.record_challenge_submission(
            challenge_id=ch.id,
            passed=grade_res.passed,
            passed_tests=grade_res.passed_tests,
            total_tests=grade_res.total_tests,
            code=payload.code,
        )

    return evaluate_exam_non_coding(
        exam=exam,
        variant_seed=payload.variant_seed,
        conceptual_answers=payload.conceptual_answers,
        tier2_answers=payload.tier2_answers,
        quantitative_answers=payload.quantitative_answers,
        grade_res=grade_res,
    )
