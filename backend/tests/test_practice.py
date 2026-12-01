"""Tests for autograded challenges (exercises + capstones), SM-2 flashcards, and deepened curriculum lessons."""

from __future__ import annotations

import pytest
from httpx import AsyncClient

from app.practice import ALL_CHALLENGES, ALL_FLASHCARDS, grade_submission


def test_phase0_and_phase1_deepened_examples_and_quizzes() -> None:
    from app.curriculum import get_all_lessons
    from app.quantum.sandbox import validate_sandbox_ast

    lessons = get_all_lessons()
    assert len(lessons) == 46
    for lesson in lessons:
        assert len(lesson.sections) >= 4, f"{lesson.id} should have >= 4 deepened sections"
        assert len(lesson.quiz) >= 5, f"{lesson.id} should have >= 5 quiz questions"
        checkpoints = [s.checkpoint for s in lesson.sections if s.checkpoint is not None]
        assert len(checkpoints) >= 2, f"{lesson.id} should have >= 2 section checkpoints"
        for cp in checkpoints:
            assert cp.prompt.es.strip() and cp.prompt.en.strip()
            assert 0 <= cp.correct_index < len(cp.options)
            assert cp.explanation.es.strip() and cp.explanation.en.strip()
        for sec in lesson.sections:
            if sec.code_example:
                assert validate_sandbox_ast(sec.code_example) is None, f"{lesson.id} code_example failed AST check"


def test_all_64_challenges_reference_pass_and_starter_fail() -> None:
    from app.curriculum import get_all_lessons
    from app.quantum.sandbox import validate_sandbox_ast

    exercises = [c for c in ALL_CHALLENGES if c.kind == "exercise"]
    capstones = [c for c in ALL_CHALLENGES if c.kind == "capstone"]
    assert len(exercises) == 48
    assert len(capstones) == 22
    assert len(ALL_CHALLENGES) == 70

    all_lesson_ids = {lesson.id for lesson in get_all_lessons()}
    covered_lessons = {c.lesson_id for c in ALL_CHALLENGES if c.lesson_id}
    assert covered_lessons == all_lesson_ids

    for ch in ALL_CHALLENGES:
        assert validate_sandbox_ast(ch.starter_code) is None, f"{ch.id} starter AST error"
        assert validate_sandbox_ast(ch.reference_solution) is None, f"{ch.id} solution AST error"

    for ch in ALL_CHALLENGES:
        assert ch.title.es and ch.title.en
        assert ch.prompt.es and ch.prompt.en
        assert len(ch.milestones) >= 2
        assert len(ch.hints) >= 2

        ref_res = grade_submission(ch, ch.reference_solution)
        assert ref_res.passed is True, (
            f"Reference solution failed for {ch.id}: stderr={ref_res.stderr} results={ref_res.results}"
        )
        assert ref_res.passed_tests == ref_res.total_tests

        starter_res = grade_submission(ch, ch.starter_code)
        assert starter_res.passed is False, f"Starter code unexpectedly passed for {ch.id}"


def test_grader_blocks_unsafe_ast_imports() -> None:
    ch = ALL_CHALLENGES[0]
    bad = grade_submission(ch, "import os\nprint(os.getcwd())")
    assert bad.passed is False
    assert "Disallowed import" in bad.stderr


def test_flashcards_catalog_complete() -> None:
    assert len(ALL_FLASHCARDS) == 94
    for fc in ALL_FLASHCARDS:
        assert fc.front.es and fc.front.en
        assert fc.back.es and fc.back.en


@pytest.mark.asyncio
async def test_practice_api_grading_sm2_and_export_roundtrip(api_client: AsyncClient) -> None:
    # List challenges without leaking grader_script or reference_solution
    ch_res = await api_client.get("/api/practice/challenges")
    assert ch_res.status_code == 200
    items = ch_res.json()["challenges"]
    assert len(items) == 70
    assert "grader_script" not in items[0]
    assert "reference_solution" not in items[0]

    # Fetch reference solution and grade via API
    cid = "ex-phase1-minus-i"
    sol_res = await api_client.get(f"/api/practice/challenges/{cid}/solution")
    assert sol_res.status_code == 200
    ref_code = sol_res.json()["reference_solution"]

    grade_res = await api_client.post(
        f"/api/practice/challenges/{cid}/grade",
        json={"code": ref_code},
    )
    assert grade_res.status_code == 200
    gdata = grade_res.json()
    assert gdata["passed"] is True
    assert gdata["submission"]["passed"] is True

    # SM-2 Flashcard scheduling across ratings 1..4
    fc_list = await api_client.get("/api/practice/flashcards")
    assert fc_list.status_code == 200
    assert fc_list.json()["summary"]["total"] == 94
    assert fc_list.json()["summary"]["due"] == 94

    card_id = fc_list.json()["flashcards"][0]["id"]
    r3 = await api_client.post(f"/api/practice/flashcards/{card_id}/review", json={"rating": 3})
    assert r3.status_code == 200
    assert r3.json()["review"]["interval_days"] == 1
    assert r3.json()["review"]["repetitions"] == 1

    r3_again = await api_client.post(f"/api/practice/flashcards/{card_id}/review", json={"rating": 3})
    assert r3_again.status_code == 200
    assert r3_again.json()["review"]["interval_days"] == 6
    assert r3_again.json()["review"]["repetitions"] == 2

    # Check progress summary includes practice metrics
    prog = await api_client.get("/api/progress/summary")
    assert prog.status_code == 200
    p_stats = prog.json()["practice"]
    assert p_stats["exercises_passed"] == 1
    assert p_stats["exercises_total"] == 48
    assert p_stats["capstones_total"] == 22
    assert p_stats["flashcards_mastered"] == 1
    assert p_stats["flashcards_due"] == 93

    # Export -> Import (replace) preserves practice tables
    exported = await api_client.get("/api/progress/export")
    snap = exported.json()
    assert len(snap["challenge_submissions"]) == 1
    assert len(snap["flashcard_reviews"]) == 1

    imp = await api_client.post("/api/progress/import", json={"snapshot": snap, "mode": "replace"})
    assert imp.status_code == 200
    assert imp.json()["imported"]["challenge_submissions"] == 1
    assert imp.json()["imported"]["flashcard_reviews"] == 1
