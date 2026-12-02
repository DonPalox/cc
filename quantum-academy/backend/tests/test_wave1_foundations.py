"""Wave 1 regression tests: SciPy/rustworkx/quanta_hw sandbox, pilot chapter, numeric sets, exams, and zero em-dashes."""

from __future__ import annotations

import json

import pytest
from httpx import AsyncClient

from app.config import BASE_DIR
from app.curriculum import get_all_lessons, get_lesson
from app.curriculum.exams import get_track_exam, get_track_exams
from app.db.repository import merge_pedagogy_states
from app.practice import ALL_CHALLENGES, get_challenge, grade_submission
from app.practice.schema import CodingChallenge
from app.quantum.sandbox import SANDBOX_TEMPLATES, SandboxRequest, run_sandbox, validate_sandbox_ast


def test_scipy_rustworkx_quanta_hw_allowed_and_io_blocked() -> None:
    # 1. Realistic QPU Heavy-Hex + SciPy expm sandbox template passes
    res = run_sandbox(SandboxRequest(code=SANDBOX_TEMPLATES["qpu_heavy_hex_transpile"]["code"]))
    assert res.success is True, res.stderr
    assert "All" in res.stdout or "True" in res.stdout
    assert res.chart_data is not None

    # 2. scipy.optimize + rustworkx inside sandbox
    opt_rx_code = (
        "import numpy as np\n"
        "from scipy.optimize import minimize\n"
        "import rustworkx as rx\n"
        "g = rx.PyGraph()\n"
        "g.add_nodes_from([0, 1, 2])\n"
        "g.add_edge(0, 1, None)\n"
        "opt = minimize(lambda x: (x[0] - 2.0) ** 2, x0=np.array([0.0]))\n"
        "print('edges:', g.num_edges(), 'xmin:', round(float(opt.x[0]), 4))\n"
    )
    sb_opt = run_sandbox(SandboxRequest(code=opt_rx_code))
    assert sb_opt.success is True, sb_opt.stderr
    assert "edges: 1" in sb_opt.stdout and "xmin: 2.0" in sb_opt.stdout

    # 3. Same scientific imports work inside grade_submission
    from app.curriculum.schema import BiText

    synthetic_ch = CodingChallenge(
        id="test-wave1-scipy-hw",
        kind="exercise",
        track_id="core-math",
        lesson_id=None,
        difficulty="intermediate",
        estimated_minutes=5,
        title=BiText(es="Test SciPy/HW", en="Test SciPy/HW"),
        prompt=BiText(es="Test", en="Test"),
        milestones=[BiText(es="M1", en="M1"), BiText(es="M2", en="M2")],
        hints=[BiText(es="H1", en="H1"), BiText(es="H2", en="H2")],
        starter_code="val = 0",
        reference_solution=(
            "import numpy as np\n"
            "from scipy.linalg import expm\n"
            "import rustworkx as rx\n"
            "from quanta_hw import build_qpu_coupling_map, get_qpu_profile\n"
            "cm = build_qpu_coupling_map('heron_heavy_hex_12q')\n"
            "prof = get_qpu_profile('ion_qccd_8q')\n"
            "U = expm(-1j * np.pi / 2 * np.array([[0, 1], [1, 0]], dtype=complex))\n"
            "ok_val = (cm.size() == 12) and (prof['num_qubits'] == 8) and np.allclose(np.abs(U[0, 1]), 1.0)\n"
        ),
        grader_script="check('SciPy+QPU', 'SciPy+QPU', lambda: bool(ns.get('ok_val')))",
    )
    g_ok = grade_submission(synthetic_ch, synthetic_ch.reference_solution)
    assert g_ok.passed is True, g_ok.stderr

    # 4. scipy.io / datasets / misc / odr blocked in BOTH sandbox and grader
    base_ch = ALL_CHALLENGES[0]
    for bad_code in (
        "import scipy.io\nprint(1)",
        "from scipy.io import savemat\nprint(1)",
        "from scipy import io\nprint(1)",
        "import scipy.datasets\nprint(1)",
    ):
        sb_bad = run_sandbox(SandboxRequest(code=bad_code))
        assert sb_bad.success is False
        assert "Disallowed import" in sb_bad.stderr

        gr_bad = grade_submission(base_ch, bad_code)
        assert gr_bad.passed is False
        assert "Disallowed import" in gr_bad.stderr


def test_pilot_lesson_university_depth_and_worked_examples() -> None:
    pilot = get_lesson("math-operators-eigen")
    assert pilot is not None

    es_words = sum(len(s.body.es.split()) for s in pilot.sections)
    en_words = sum(len(s.body.en.split()) for s in pilot.sections)
    assert es_words >= 1500, f"Expected >=1500 es words, got {es_words}"
    assert en_words >= 1300, f"Expected >=1300 en words, got {en_words}"

    derivations = [s.derivation for s in pilot.sections if s.derivation is not None]
    examples = [s.worked_example for s in pilot.sections if s.worked_example is not None]
    assert len(derivations) >= 2
    assert len(examples) >= 1
    assert examples[0].verification_code is not None
    assert validate_sandbox_ast(examples[0].verification_code) is None

    # Execute pilot worked example verification code in sandbox
    sb = run_sandbox(SandboxRequest(code=examples[0].verification_code))
    assert sb.success is True, sb.stderr
    assert "All three representations agree: True" in sb.stdout

    assert len(pilot.lab.missions) >= 1
    assert pilot.lab.missions[0].verify_kind == "linalg_check"
    assert len(pilot.problem_set) >= 3

    # Verify AST on every worked_example across all lessons
    for lesson in get_all_lessons():
        for sec in lesson.sections:
            if sec.worked_example and sec.worked_example.verification_code:
                assert validate_sandbox_ast(sec.worked_example.verification_code) is None


def test_pedagogy_state_merges_numeric_and_exams() -> None:
    a = {
        "numericProgress": {
            "math-operators-eigen:num-op-prob-minus": {
                "solved": True,
                "attempts": 2,
                "lastValue": 0.64,
                "solvedAt": "2026-11-24T12:00:00Z",
            }
        },
        "examResults": {
            "core-math": {
                "passed": False,
                "bestScore": 65,
                "attempts": 1,
                "updatedAt": "2026-11-24T12:00:00Z",
            }
        },
    }
    b = {
        "numericProgress": {
            "math-operators-eigen:num-op-prob-minus": {
                "solved": False,
                "attempts": 1,
                "lastValue": 0.5,
                "solvedAt": "",
            }
        },
        "examResults": {
            "core-math": {
                "passed": True,
                "bestScore": 88,
                "attempts": 2,
                "passedAt": "2026-11-24T13:00:00Z",
                "updatedAt": "2026-11-24T13:00:00Z",
            }
        },
    }
    merged = merge_pedagogy_states(a, b)
    assert merged["numericProgress"]["math-operators-eigen:num-op-prob-minus"]["solved"] is True
    assert merged["numericProgress"]["math-operators-eigen:num-op-prob-minus"]["attempts"] == 2
    assert merged["examResults"]["core-math"]["passed"] is True
    assert merged["examResults"]["core-math"]["bestScore"] == 88
    assert merged["examResults"]["core-math"]["attempts"] == 2


@pytest.mark.asyncio
async def test_track_exams_api_no_leaks_and_grading(api_client: AsyncClient) -> None:
    list_res = await api_client.get("/api/curriculum/exams")
    assert list_res.status_code == 200
    exams = list_res.json()["exams"]
    assert len(exams) == 14

    paper_res = await api_client.get("/api/curriculum/exams/core-math?variant_seed=1")
    assert paper_res.status_code == 200
    paper = paper_res.json()["exam"]
    raw_dump = json.dumps(paper)
    for forbidden in ("correct_index", "numeric_answer", "grader_script", "reference_solution", '"hints"'):
        assert forbidden not in raw_dump, f"Exam paper leaked {forbidden}"

    exam_obj = get_track_exam("core-math")
    assert exam_obj is not None
    ch = get_challenge(exam_obj.coding_challenge_id)
    assert ch is not None

    # Failing attempt with empty/starter submission
    fail_res = await api_client.post(
        "/api/curriculum/exams/core-math/grade",
        json={
            "variant_seed": 1,
            "conceptual_answers": {},
            "tier2_answers": {},
            "quantitative_answers": {},
            "code": ch.starter_code,
        },
    )
    assert fail_res.status_code == 200
    assert fail_res.json()["passed"] is False
    assert fail_res.json()["overall_score"] < 75

    # Passing attempt with correct conceptual, resolved variant=1 numeric, and reference code
    conceptual_answers = {q.id: q.correct_index for q in exam_obj.conceptual_questions}
    tier2_answers = {
        q.id: (q.tier2_correct_index or 0)
        for q in exam_obj.conceptual_questions
        if q.tier2_prompt and q.tier2_options
    }
    # variant_seed=1: idx 0 -> variant (1+0)%3=1 -> 0.80; idx 1 -> variant (1+1)%3=2 -> 1024.0
    quant_answers = {
        exam_obj.quantitative_problems[0].id: 0.80,
        exam_obj.quantitative_problems[1].id: 1024.0,
    }
    pass_res = await api_client.post(
        "/api/curriculum/exams/core-math/grade",
        json={
            "variant_seed": 1,
            "conceptual_answers": conceptual_answers,
            "tier2_answers": tier2_answers,
            "quantitative_answers": quant_answers,
            "code": ch.reference_solution,
        },
    )
    assert pass_res.status_code == 200
    pdata = pass_res.json()
    assert pdata["passed"] is True
    assert pdata["overall_score"] == 100
    assert pdata["conceptual_score"] == 100
    assert pdata["quantitative_score"] == 100
    assert pdata["coding_score"] == 100


def test_wave1_zero_em_dashes() -> None:
    pilot = get_lesson("math-operators-eigen")
    assert pilot is not None
    assert "—" not in json.dumps(pilot.model_dump(), ensure_ascii=False)

    for exam in get_track_exams():
        assert "—" not in exam.title.es and "—" not in exam.title.en
        assert "—" not in exam.description.es and "—" not in exam.description.en
        for nq in exam.quantitative_problems:
            assert "—" not in json.dumps(nq.model_dump(), ensure_ascii=False)

    frontend_src = BASE_DIR.parent / "frontend" / "src"
    for rel in (
        "types.ts",
        "api/client.ts",
        "utils/router.ts",
        "utils/pedagogyStore.ts",
        "components/Practice/TrackExamWorkspace.tsx",
        "components/Practice/PracticeView.tsx",
        "components/Visualizers/LabMissionsPanel.tsx",
        "components/Visualizers/LinearAlgebraLab.tsx",
        "components/Visualizers/CodeSandbox.tsx",
        "components/Visualizers/HardwareTable.tsx",
        "components/Lesson/LessonView.tsx",
    ):
        txt = (frontend_src / rel).read_text(encoding="utf-8")
        assert "—" not in txt, f"Found forbidden em-dash '—' in {rel}"
