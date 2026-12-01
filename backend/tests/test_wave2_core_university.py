"""Wave 2 regression tests: Core Pre-Phase 0 ramp and all 15 Core Trunk university chapters."""

from __future__ import annotations

import json

import pytest
from httpx import AsyncClient

from app.config import BASE_DIR
from app.curriculum import get_tracks
from app.curriculum.exams import get_track_exam
from app.practice import get_challenge
from app.quantum.sandbox import SANDBOX_TEMPLATES, SandboxRequest, run_sandbox, validate_sandbox_ast


def test_core_pre0_and_all_15_core_lessons_university_standard() -> None:
    core_tracks = [t for t in get_tracks() if t.category == "core"]
    assert [t.id for t in core_tracks] == [
        "core-pre0",
        "core-math",
        "core-qm",
        "core-programming",
    ]
    assert [t.phase_order for t in core_tracks] == [-1, 0, 1, 2]

    core_lessons = [lesson for track in core_tracks for lesson in track.lessons]
    assert len(core_lessons) == 15

    for track in core_tracks:
        assert "—" not in json.dumps(track.model_dump(), ensure_ascii=False), (
            f"Forbidden em-dash found in core track '{track.id}'"
        )

    for lesson in core_lessons:
        es_words = sum(len(s.body.es.split()) for s in lesson.sections)
        en_words = sum(len(s.body.en.split()) for s in lesson.sections)
        assert es_words >= 1500, f"{lesson.id} ES words {es_words} < 1500"
        assert en_words >= 1300, f"{lesson.id} EN words {en_words} < 1300"

        assert len(lesson.sections) >= 4, f"{lesson.id} has < 4 sections"
        checkpoints = [s.checkpoint for s in lesson.sections if s.checkpoint is not None]
        assert len(checkpoints) >= 2, f"{lesson.id} has < 2 section checkpoints"

        derivations = [s.derivation for s in lesson.sections if s.derivation is not None]
        assert len(derivations) >= 1, f"{lesson.id} missing FormalDerivation"
        assert all(len(d.steps) >= 3 for d in derivations), f"{lesson.id} derivation needs >= 3 steps"

        examples = [s.worked_example for s in lesson.sections if s.worked_example is not None]
        assert len(examples) >= 1, f"{lesson.id} missing WorkedExample"
        assert all(len(ex.steps) >= 3 for ex in examples), f"{lesson.id} worked example needs >= 3 steps"
        verif_codes = [ex.verification_code for ex in examples if ex.verification_code]
        assert verif_codes, f"{lesson.id} WorkedExample missing verification_code"
        for code in verif_codes:
            assert validate_sandbox_ast(code) is None, f"{lesson.id} verification_code failed AST"
            sb = run_sandbox(SandboxRequest(code=code))
            assert sb.success is True, f"{lesson.id} verification_code failed runtime: {sb.stderr}"

        assert len(lesson.quiz) >= 5, f"{lesson.id} needs >= 5 quiz questions"
        two_tier = [q for q in lesson.quiz if q.tier2_prompt is not None and len(q.tier2_options) >= 3]
        assert len(two_tier) >= 2, f"{lesson.id} needs >= 2 Two-Tier quiz questions"

        assert len(lesson.problem_set) >= 3, f"{lesson.id} needs >= 3 NumericQuestions in problem_set"
        for nq in lesson.problem_set:
            assert len(nq.variants) >= 3, f"{lesson.id}:{nq.id} needs >= 3 variants"
            for v in nq.variants:
                nq.prompt.es.format(**v.params)
                nq.prompt.en.format(**v.params)
                if nq.formula_hint:
                    nq.formula_hint.es.format(**v.params)
                    nq.formula_hint.en.format(**v.params)

        assert len(lesson.lab.missions) >= 1, f"{lesson.id} missing lab mission"
        for m in lesson.lab.missions:
            assert m.verify_kind != "manual_poe", f"{lesson.id}:{m.id} still uses manual_poe"


@pytest.mark.asyncio
async def test_pre0_sandbox_template_and_exam_grading(api_client: AsyncClient) -> None:
    tpl = SANDBOX_TEMPLATES["pre0_numpy_quantum_kit"]
    sb = run_sandbox(SandboxRequest(code=tpl["code"]))
    assert sb.success is True, sb.stderr
    assert "KRON_BELL_OK" in sb.stdout
    assert sb.chart_data is not None

    paper_res = await api_client.get("/api/curriculum/exams/core-pre0?variant_seed=2")
    assert paper_res.status_code == 200
    paper = paper_res.json()["exam"]
    assert paper["track_id"] == "core-pre0"

    exam_obj = get_track_exam("core-pre0")
    assert exam_obj is not None
    ch = get_challenge(exam_obj.coding_challenge_id)
    assert ch is not None

    conceptual_answers = {q.id: q.correct_index for q in exam_obj.conceptual_questions}
    tier2_answers = {
        q.id: (q.tier2_correct_index or 0)
        for q in exam_obj.conceptual_questions
        if q.tier2_prompt and q.tier2_options
    }
    # variant_seed=2 -> q0 uses variant (2+0)%3=2 -> 169.0; q1 uses variant (2+1)%3=0 -> 8.0
    quant_answers = {
        exam_obj.quantitative_problems[0].id: 169.0,
        exam_obj.quantitative_problems[1].id: 8.0,
    }
    grade_res = await api_client.post(
        "/api/curriculum/exams/core-pre0/grade",
        json={
            "variant_seed": 2,
            "conceptual_answers": conceptual_answers,
            "tier2_answers": tier2_answers,
            "quantitative_answers": quant_answers,
            "code": ch.reference_solution,
        },
    )
    assert grade_res.status_code == 200
    data = grade_res.json()
    assert data["passed"] is True
    assert data["overall_score"] == 100

    frontend_src = BASE_DIR.parent / "frontend" / "src"
    for rel in (
        "App.tsx",
        "i18n/translations.ts",
        "data/parsonsActivities.ts",
        "utils/pedagogyStore.ts",
        "components/Roadmap/RoadmapView.tsx",
        "components/Roadmap/PrerequisiteGraph.tsx",
        "components/Roadmap/OnboardingDiagnosticModal.tsx",
    ):
        txt = (frontend_src / rel).read_text(encoding="utf-8")
        assert "—" not in txt, f"Found forbidden em-dash '—' in {rel}"
