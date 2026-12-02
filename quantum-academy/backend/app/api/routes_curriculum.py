"""Curriculum API routes: tracks, lessons, hardware comparison, and frontier links."""

from __future__ import annotations

import json
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import get_current_user
from app.curriculum import get_all_lessons, get_hardware_platforms, get_lesson, get_tracks
from app.curriculum.exams import (
    evaluate_exam_non_coding,
    get_track_exam,
    get_track_exams,
    serialize_exam_paper,
    serialize_exam_summary,
)
from app.db import MicroLesson, RadarItem, UserProfile, get_session
from app.db.repository import AcademyRepository
from app.practice import get_challenge, list_challenges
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


@router.get("/search")
async def search_curriculum_content(
    q: str = Query(default="", max_length=120),
    limit: int = Query(default=24, ge=1, le=50),
    session: AsyncSession = Depends(get_session),
) -> dict[str, Any]:
    """Search across lessons, LaTeX equations, exercises, capstones, track exams, and Radar items."""
    raw_q = q.strip()
    tokens = [tok for tok in raw_q.lower().split() if tok]
    results: list[dict[str, Any]] = []

    lessons = get_all_lessons()
    if not tokens:
        for lesson in lessons[: min(5, limit)]:
            results.append(
                {
                    "id": lesson.id,
                    "kind": "lesson",
                    "track_id": lesson.track_id,
                    "lesson_id": lesson.id,
                    "title": lesson.title.model_dump(),
                    "subtitle": lesson.summary.model_dump(),
                    "match_in": "suggested",
                    "score": 50,
                }
            )
        for exam in get_track_exams()[: max(0, min(3, limit - len(results)))]:
            results.append(
                {
                    "id": exam.track_id,
                    "kind": "exam",
                    "track_id": exam.track_id,
                    "title": exam.title.model_dump(),
                    "subtitle": exam.description.model_dump(),
                    "match_in": "suggested",
                    "score": 40,
                }
            )
        return {"query": raw_q, "results": results[:limit]}

    def _score_fields(primary: str, secondary: str, tags_blob: str = "") -> int:
        score = 0
        p_low = primary.lower()
        s_low = secondary.lower()
        t_low = tags_blob.lower()
        for tok in tokens:
            if tok in p_low:
                score += 30
            elif tok in t_low:
                score += 20
            elif tok in s_low:
                score += 12
            else:
                return 0
        return score

    # 1. Lessons + Section headings + LaTeX equations
    for lesson in lessons:
        title_blob = f"{lesson.title.es} {lesson.title.en} {lesson.id}"
        body_blob = f"{lesson.summary.es} {lesson.summary.en} " + " ".join(
            f"{sec.title.es} {sec.title.en}" for sec in lesson.sections
        )
        tags_blob = " ".join(lesson.tags)
        matched_eq: str | None = None
        for sec in lesson.sections:
            for eq in sec.equations:
                eq_low = eq.lower()
                if all(tok in eq_low for tok in tokens):
                    matched_eq = eq
                    break
            if matched_eq:
                break

        base_score = _score_fields(title_blob, body_blob, tags_blob)
        if matched_eq is not None and base_score == 0:
            base_score = 22
        elif matched_eq is not None:
            base_score += 15

        if base_score > 0:
            item: dict[str, Any] = {
                "id": lesson.id,
                "kind": "lesson",
                "track_id": lesson.track_id,
                "lesson_id": lesson.id,
                "title": lesson.title.model_dump(),
                "subtitle": lesson.summary.model_dump(),
                "match_in": "equation" if matched_eq else "lesson",
                "score": base_score,
            }
            if matched_eq:
                item["equation"] = matched_eq
            results.append(item)

    # 2. Coding Challenges (exercises & capstones only, no flashcards)
    for ch in list_challenges():
        c_title = f"{ch.title.es} {ch.title.en} {ch.id}"
        c_prompt = f"{ch.prompt.es} {ch.prompt.en}"
        sc = _score_fields(c_title, c_prompt, ch.track_id)
        if sc > 0:
            results.append(
                {
                    "id": ch.id,
                    "kind": ch.kind,
                    "track_id": ch.track_id,
                    "lesson_id": ch.lesson_id,
                    "title": ch.title.model_dump(),
                    "subtitle": {"es": ch.prompt.es[:160], "en": ch.prompt.en[:160]},
                    "match_in": ch.kind,
                    "score": sc,
                }
            )

    # 3. Track Exams
    for exam in get_track_exams():
        e_title = f"{exam.title.es} {exam.title.en} {exam.track_id}"
        e_desc = f"{exam.description.es} {exam.description.en}"
        sc = _score_fields(e_title, e_desc, exam.track_id)
        if sc > 0:
            results.append(
                {
                    "id": exam.track_id,
                    "kind": "exam",
                    "track_id": exam.track_id,
                    "title": exam.title.model_dump(),
                    "subtitle": exam.description.model_dump(),
                    "match_in": "exam",
                    "score": sc,
                }
            )

    # 4. Live Radar Items in DB
    radar_rows = (
        await session.scalars(
            select(RadarItem).order_by(RadarItem.impact_score.desc(), RadarItem.published_at.desc())
        )
    ).all()
    for r in radar_rows:
        r_title = f"{r.title} {r.source}"
        r_desc = f"{r.summary_es} {r.summary_en}"
        sc = _score_fields(r_title, r_desc, r.tags_json or "")
        if sc > 0:
            results.append(
                {
                    "id": r.id,
                    "kind": "radar",
                    "track_id": "radar",
                    "title": {"es": r.title, "en": r.title},
                    "subtitle": {"es": r.summary_es[:160], "en": r.summary_en[:160]},
                    "match_in": r.source,
                    "score": sc,
                }
            )

    results.sort(key=lambda item: (-int(item["score"]), item["title"]["en"]))
    return {"query": raw_q, "results": results[:limit]}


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
