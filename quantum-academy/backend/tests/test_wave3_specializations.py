"""Wave 3 regression tests: 7 inline specialization tracks (spec-*) at university standard."""

from __future__ import annotations

import json
import re
from collections import Counter

import pytest

from app.config import BASE_DIR
from app.curriculum import get_track, get_tracks
from app.curriculum.enrichment_specs_a import SPECS_A_ENRICHMENTS
from app.curriculum.enrichment_specs_b import SPECS_B_ENRICHMENTS
from app.curriculum.schema import BiText, Lesson, QuizQuestion, Track
from app.quantum.sandbox import SandboxRequest, run_sandbox, validate_sandbox_ast

WAVE3_TRACK_LESSONS: dict[str, list[str]] = {
    "spec-algorithms": [
        "algo-oracles-dj-bv-simon",
        "algo-oracles-qft-shor",
        "algo-grover-amplitude",
        "algo-qsvt-frontier",
    ],
    "spec-hardware": [
        "hw-superconducting",
        "hw-ions-atoms-frontier",
    ],
    "spec-qec": [
        "qec-stabilizers-basics",
        "qec-surface-threshold",
        "qec-qldpc-frontier",
    ],
    "spec-software": [
        "sw-compilation-routing",
        "sw-mitigation-hpc",
    ],
    "spec-chemistry": [
        "chem-fermion-mappings",
        "chem-trotter-qubitization",
        "chem-vqe-sqd",
    ],
    "spec-crypto": [
        "crypto-threat-qkd",
        "crypto-nist-pqc-networks",
    ],
    "spec-qml": [
        "qml-pqc-kernels-shift",
        "qml-barren-qaoa",
        "qml-annealing-adiabatic",
    ],
}

WAVE3_TRACK_IDS: tuple[str, ...] = tuple(WAVE3_TRACK_LESSONS.keys())
WAVE3_PHASE_ORDERS: list[int] = [3, 4, 5, 6, 7, 8, 9]
WAVE4_PACK_TRACK_IDS: tuple[str, ...] = ("spec-qcvv", "spec-qit-tn", "spec-ftqc-eng")


def _load_misconception_catalog_tags() -> set[str] | None:
    pedagogy_path = BASE_DIR.parent / "frontend" / "src" / "utils" / "pedagogyStore.ts"
    if not pedagogy_path.is_file():
        return None
    pedagogy_txt = pedagogy_path.read_text(encoding="utf-8")
    cat_match = re.search(
        r"export const MISCONCEPTION_CATALOG[\s\S]*?=\s*\{([\s\S]*?)\n\};",
        pedagogy_txt,
    )
    assert cat_match is not None, "MISCONCEPTION_CATALOG block not found in pedagogyStore.ts"
    tags = set(re.findall(r"(?m)^\s{2}'([a-z0-9-]+)'\s*:\s*\{", cat_match.group(1)))
    assert tags, "Expected non-empty MISCONCEPTION_CATALOG tags in pedagogyStore.ts"
    return tags


def _format_bilingual_template(
    text: BiText,
    params: dict[str, float | int | str],
    context: str,
) -> None:
    for lang, template in (("es", text.es), ("en", text.en)):
        try:
            template.format(**params)
        except (KeyError, ValueError, IndexError) as exc:
            raise AssertionError(
                f"{context}.{lang} template format failed ({type(exc).__name__}: {exc})"
            ) from exc


def _assert_lesson_university_standard(
    lesson: Lesson,
    catalog_tags: set[str] | None,
) -> None:
    lesson_dump = json.dumps(lesson.model_dump(), ensure_ascii=False)
    assert "\u2014" not in lesson_dump, f"Forbidden em-dash found in lesson '{lesson.id}'"
    assert "[[3,1,3]]" not in lesson_dump and "[[3, 1, 3]]" not in lesson_dump, (
        f"Invalid [[3,1,3]] stabilizer notation in '{lesson.id}'"
    )

    es_words = sum(len(s.body.es.split()) for s in lesson.sections)
    en_words = sum(len(s.body.en.split()) for s in lesson.sections)
    assert es_words >= 1500, f"{lesson.id} ES words {es_words} < 1500"
    assert en_words >= 1300, f"{lesson.id} EN words {en_words} < 1300"

    assert len(lesson.sections) >= 4, f"{lesson.id} has < 4 sections ({len(lesson.sections)})"
    checkpoints = [s.checkpoint for s in lesson.sections if s.checkpoint is not None]
    assert len(checkpoints) >= 2, (
        f"{lesson.id} has < 2 section checkpoints ({len(checkpoints)})"
    )

    derivations = [s.derivation for s in lesson.sections if s.derivation is not None]
    assert len(derivations) >= 1, f"{lesson.id} missing FormalDerivation"
    assert all(len(d.steps) >= 3 for d in derivations), (
        f"{lesson.id} FormalDerivation needs >= 3 steps"
    )

    examples = [s.worked_example for s in lesson.sections if s.worked_example is not None]
    assert len(examples) >= 1, f"{lesson.id} missing WorkedExample"
    assert all(len(ex.steps) >= 3 for ex in examples), (
        f"{lesson.id} WorkedExample needs >= 3 steps"
    )
    for idx, ex in enumerate(examples):
        code = ex.verification_code
        assert code is not None and code.strip(), (
            f"{lesson.id} WorkedExample[{idx}] missing non-empty verification_code"
        )
        ast_err = validate_sandbox_ast(code)
        assert ast_err is None, (
            f"{lesson.id} WorkedExample[{idx}] verification_code failed AST: {ast_err}"
        )
        sb = run_sandbox(SandboxRequest(code=code))
        assert sb.success is True, (
            f"{lesson.id} WorkedExample[{idx}] verification_code failed runtime: {sb.stderr}"
        )

    assert len(lesson.quiz) >= 5, f"{lesson.id} needs >= 5 quiz questions ({len(lesson.quiz)})"
    two_tier = [
        q for q in lesson.quiz if q.tier2_prompt is not None and len(q.tier2_options) >= 3
    ]
    assert len(two_tier) >= 2, (
        f"{lesson.id} needs >= 2 Two-Tier quiz questions ({len(two_tier)})"
    )

    for q in list(lesson.quiz) + checkpoints:
        if q.tier2_prompt is not None or q.tier2_options:
            assert q.tier2_prompt is not None, (
                f"{lesson.id}:{q.id} Two-Tier missing tier2_prompt"
            )
            assert len(q.tier2_options) >= 3, (
                f"{lesson.id}:{q.id} Two-Tier needs >= 3 tier2_options"
            )
            assert q.tier2_correct_index is not None, (
                f"{lesson.id}:{q.id} Two-Tier missing tier2_correct_index"
            )
            assert 0 <= q.tier2_correct_index < len(q.tier2_options), (
                f"{lesson.id}:{q.id} tier2_correct_index {q.tier2_correct_index} out of bounds"
            )
            assert q.tier2_explanation is not None, (
                f"{lesson.id}:{q.id} Two-Tier missing tier2_explanation"
            )
        if catalog_tags is not None and q.misconception_tag is not None:
            assert q.misconception_tag in catalog_tags, (
                f"{lesson.id}:{q.id} misconception_tag '{q.misconception_tag}' "
                "missing from MISCONCEPTION_CATALOG"
            )

    assert len(lesson.problem_set) >= 3, (
        f"{lesson.id} needs >= 3 NumericQuestions in problem_set ({len(lesson.problem_set)})"
    )
    for nq in lesson.problem_set:
        assert len(nq.variants) >= 3, (
            f"{lesson.id}:{nq.id} needs >= 3 variants ({len(nq.variants)})"
        )
        if catalog_tags is not None and nq.misconception_tag is not None:
            assert nq.misconception_tag in catalog_tags, (
                f"{lesson.id}:{nq.id} misconception_tag '{nq.misconception_tag}' "
                "missing from MISCONCEPTION_CATALOG"
            )
        for v_idx, v in enumerate(nq.variants):
            ctx = f"{lesson.id}:{nq.id}[variant={v_idx}]"
            _format_bilingual_template(nq.prompt, v.params, f"{ctx}.prompt")
            _format_bilingual_template(nq.explanation, v.params, f"{ctx}.explanation")
            if nq.formula_hint is not None:
                _format_bilingual_template(nq.formula_hint, v.params, f"{ctx}.formula_hint")
            if v.explanation is not None:
                _format_bilingual_template(
                    v.explanation, v.params, f"{ctx}.variant_explanation"
                )

    assert len(lesson.lab.missions) >= 1, f"{lesson.id} missing lab mission"
    for m in lesson.lab.missions:
        assert m.verify_kind != "manual_poe", f"{lesson.id}:{m.id} still uses manual_poe"
        if m.poe_predict_options:
            assert m.poe_predict_prompt is not None, (
                f"{lesson.id}:{m.id} missing poe_predict_prompt"
            )
            assert m.poe_predict_correct is not None, (
                f"{lesson.id}:{m.id} missing poe_predict_correct"
            )
            assert 0 <= m.poe_predict_correct < len(m.poe_predict_options), (
                f"{lesson.id}:{m.id} poe_predict_correct {m.poe_predict_correct} out of bounds"
            )

    assert len(lesson.references) >= 2, (
        f"{lesson.id} needs >= 2 references ({len(lesson.references)})"
    )


def _assert_track_style_and_psychometrics(
    track: Track,
    catalog_tags: set[str] | None,
) -> tuple[list[QuizQuestion], int, int]:
    track_dump = json.dumps(track.model_dump(), ensure_ascii=False)
    assert "\u2014" not in track_dump, f"Forbidden em-dash found in track '{track.id}'"

    t_questions: list[QuizQuestion] = []
    es_words = 0
    en_words = 0

    for lesson in track.lessons:
        _assert_lesson_university_standard(lesson, catalog_tags)
        for sec in lesson.sections:
            es_words += len(sec.body.es.split())
            en_words += len(sec.body.en.split())
            if sec.checkpoint is not None:
                t_questions.append(sec.checkpoint)
        t_questions.extend(lesson.quiz)

    assert es_words > 0, f"Track '{track.id}' has 0 ES words"
    bilingual_ratio = en_words / es_words
    assert bilingual_ratio >= 0.72, (
        f"Track '{track.id}' EN/ES word ratio {bilingual_ratio:.3f} < 0.72"
    )

    assert t_questions, f"Track '{track.id}' has no quiz or checkpoint questions"
    idx_counts = Counter(q.correct_index for q in t_questions)
    max_idx_ratio = max(idx_counts.values()) / len(t_questions)
    assert max_idx_ratio <= 0.55, (
        f"Track '{track.id}' correct_index skew {max_idx_ratio:.3f} > 0.55: {idx_counts}"
    )

    longest_correct = sum(
        1
        for q in t_questions
        if len(q.options[q.correct_index].es) == max(len(o.es) for o in q.options)
    )
    longest_ratio = longest_correct / len(t_questions)
    assert longest_ratio <= 0.50, (
        f"Track '{track.id}' longest-is-correct ratio {longest_ratio:.3f} "
        f"({longest_correct}/{len(t_questions)}) > 0.50"
    )

    return t_questions, es_words, en_words


def _assert_wave3_aggregate_psychometrics(tracks: list[Track]) -> None:
    all_questions: list[QuizQuestion] = []
    es_words = 0
    en_words = 0

    for track in tracks:
        for lesson in track.lessons:
            for sec in lesson.sections:
                es_words += len(sec.body.es.split())
                en_words += len(sec.body.en.split())
                if sec.checkpoint is not None:
                    all_questions.append(sec.checkpoint)
            all_questions.extend(lesson.quiz)

    assert all_questions, "Expected non-empty aggregate question pool"
    assert es_words > 0, "Expected non-zero aggregate ES word count"

    g_idx = Counter(q.correct_index for q in all_questions)
    max_idx_ratio = max(g_idx.values()) / len(all_questions)
    assert max_idx_ratio <= 0.38, (
        f"Wave 3 aggregate correct_index skew {max_idx_ratio:.3f} > 0.38: {g_idx}"
    )

    g_long = sum(
        1
        for q in all_questions
        if len(q.options[q.correct_index].es) == max(len(o.es) for o in q.options)
    )
    long_ratio = g_long / len(all_questions)
    assert long_ratio <= 0.35, (
        f"Wave 3 aggregate longest-is-correct ratio {long_ratio:.3f} "
        f"({g_long}/{len(all_questions)}) > 0.35"
    )

    bilingual_ratio = en_words / es_words
    assert bilingual_ratio >= 0.72, (
        f"Wave 3 aggregate EN/ES word ratio {bilingual_ratio:.3f} < 0.72"
    )


def test_wave3_track_registry_and_no_legacy_enrichments() -> None:
    assert SPECS_A_ENRICHMENTS == {}
    assert SPECS_B_ENRICHMENTS == {}

    tracks = get_tracks()
    phase3_to_9_tracks = [
        t for t in tracks if t.category == "specialization" and 3 <= t.phase_order <= 9
    ]
    assert [t.id for t in phase3_to_9_tracks] == list(WAVE3_TRACK_IDS)
    wave3_tracks = [t for t in tracks if t.id in WAVE3_TRACK_LESSONS]
    assert [t.id for t in wave3_tracks] == list(WAVE3_TRACK_IDS)
    assert all(t.category == "specialization" for t in wave3_tracks)
    assert [t.phase_order for t in wave3_tracks] == WAVE3_PHASE_ORDERS

    for track in wave3_tracks:
        assert [lesson.id for lesson in track.lessons] == WAVE3_TRACK_LESSONS[track.id]
        assert [lesson.order for lesson in track.lessons] == list(
            range(1, len(track.lessons) + 1)
        )
    assert sum(len(t.lessons) for t in wave3_tracks) == 19

    wave4_tracks = [t for t in tracks if t.id in WAVE4_PACK_TRACK_IDS]
    assert [t.id for t in wave4_tracks] == list(WAVE4_PACK_TRACK_IDS)
    assert all(t.category == "specialization" for t in wave4_tracks)
    assert [t.phase_order for t in wave4_tracks] == [10, 11, 12]
    assert set(WAVE3_TRACK_IDS).isdisjoint(WAVE4_PACK_TRACK_IDS)


@pytest.mark.parametrize("track_id", WAVE3_TRACK_IDS)
def test_wave3_track_university_standard_and_psychometrics(track_id: str) -> None:
    track = get_track(track_id)
    assert track is not None, f"Missing Wave 3 track '{track_id}'"
    catalog_tags = _load_misconception_catalog_tags()
    _assert_track_style_and_psychometrics(track, catalog_tags)


def test_wave3_aggregate_psychometrics_and_bilingual_ratio() -> None:
    tracks: list[Track] = []
    for track_id in WAVE3_TRACK_IDS:
        track = get_track(track_id)
        assert track is not None, f"Missing Wave 3 track '{track_id}'"
        tracks.append(track)
    assert sum(len(t.lessons) for t in tracks) == 19
    _assert_wave3_aggregate_psychometrics(tracks)
