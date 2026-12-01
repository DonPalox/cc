"""Tests for curriculum completeness, bilingual consistency, prerequisites, and hardware dataset."""

import pytest

from app.curriculum import (
    ALL_TRACKS,
    get_all_lessons,
    get_hardware_platforms,
    validate_curriculum_integrity,
)
from app.quantum.linear_algebra import LINEAR_ALGEBRA_PRESETS
from app.quantum.sandbox import SANDBOX_TEMPLATES
from app.quantum.simulator import CIRCUIT_PRESETS


def test_curriculum_tracks_and_lessons_complete() -> None:
    validate_curriculum_integrity()
    assert len(ALL_TRACKS) == 14
    core_tracks = [t for t in ALL_TRACKS if t.category == "core"]
    spec_tracks = [t for t in ALL_TRACKS if t.category == "specialization"]
    assert len(core_tracks) == 4
    assert len(spec_tracks) == 10
    assert [t.phase_order for t in ALL_TRACKS] == list(range(-1, 13))

    lessons = get_all_lessons()
    assert len(lessons) == 46

    for track in ALL_TRACKS:
        assert track.title.es.strip()
        assert track.title.en.strip()
        assert track.subtitle.es.strip()
        assert track.subtitle.en.strip()

    for lesson in lessons:
        assert lesson.title.es.strip()
        assert lesson.title.en.strip()
        assert lesson.summary.es.strip()
        assert lesson.summary.en.strip()
        assert len(lesson.sections) >= 1
        assert len(lesson.quiz) >= 2
        if lesson.lab.preset_id is not None:
            if lesson.lab.kind == "sandbox":
                assert lesson.lab.preset_id in SANDBOX_TEMPLATES
            elif lesson.lab.kind == "circuit":
                assert lesson.lab.preset_id in CIRCUIT_PRESETS
            elif lesson.lab.kind == "linear_algebra":
                assert lesson.lab.preset_id in LINEAR_ALGEBRA_PRESETS
        for sec in lesson.sections:
            assert sec.title.es.strip() and sec.title.en.strip()
            assert sec.body.es.strip() and sec.body.en.strip()
        for q in lesson.quiz:
            assert q.prompt.es.strip() and q.prompt.en.strip()
            assert 0 <= q.correct_index < len(q.options)
            assert q.explanation.es.strip() and q.explanation.en.strip()


def test_hardware_platforms_cover_all_6_modalities() -> None:
    platforms = get_hardware_platforms()
    ids = {p["id"] for p in platforms}
    assert ids == {
        "superconducting",
        "trapped_ions",
        "neutral_atoms",
        "photonics",
        "silicon_spin",
        "topological",
    }
    for p in platforms:
        assert p["name"]["es"] and p["name"]["en"]
        assert p["strengths"]["es"] and p["strengths"]["en"]
        assert p["bottlenecks"]["es"] and p["bottlenecks"]["en"]


def test_pedagogical_psychometric_quality() -> None:
    from collections import Counter

    lessons = get_all_lessons()
    assert len(lessons) == 46

    all_questions = []
    es_words = 0
    en_words = 0

    for track in ALL_TRACKS:
        t_questions = []
        for lesson in track.lessons:
            assert len(lesson.lab.missions) >= 1, f"{lesson.id} missing POE LabMission"
            assert len(lesson.references) >= 2, f"{lesson.id} needs >= 2 references"
            blob = (
                lesson.title.es
                + lesson.title.en
                + lesson.summary.es
                + lesson.summary.en
                + " ".join(s.body.es + " " + s.body.en for s in lesson.sections)
            )
            assert "[[3,1,3]]" not in blob and "[[3, 1, 3]]" not in blob, (
                f"Invalid [[3,1,3]] stabilizer notation in {lesson.id}"
            )
            for sec in lesson.sections:
                es_words += len(sec.body.es.split())
                en_words += len(sec.body.en.split())
                if sec.checkpoint is not None:
                    t_questions.append(sec.checkpoint)
            t_questions.extend(lesson.quiz)

        idx_counts = Counter(q.correct_index for q in t_questions)
        assert max(idx_counts.values()) / len(t_questions) <= 0.55, (
            f"Track {track.id} correct_index skew too high: {idx_counts}"
        )
        longest_correct = sum(
            1
            for q in t_questions
            if len(q.options[q.correct_index].es) == max(len(o.es) for o in q.options)
        )
        assert longest_correct / len(t_questions) <= 0.50, (
            f"Track {track.id} longest-is-correct ratio too high: {longest_correct}/{len(t_questions)}"
        )
        all_questions.extend(t_questions)

    g_idx = Counter(q.correct_index for q in all_questions)
    assert max(g_idx.values()) / len(all_questions) <= 0.38
    g_long = sum(
        1
        for q in all_questions
        if len(q.options[q.correct_index].es) == max(len(o.es) for o in q.options)
    )
    assert g_long / len(all_questions) <= 0.35
    assert (en_words / es_words) >= 0.72
    tier2_count = sum(1 for q in all_questions if q.tier2_prompt is not None)
    assert tier2_count >= 60
    assert sum(1 for lesson in lessons if any(q.tier2_prompt is not None for q in lesson.quiz)) == 46
    assert all(m.verify_kind != "manual_poe" for lesson in lessons for m in lesson.lab.missions)


def test_frontend_curriculum_and_misconception_references_valid() -> None:
    import re

    from app.config import BASE_DIR

    frontend_src = BASE_DIR.parent / "frontend" / "src"
    if not frontend_src.is_dir():
        return

    lesson_ids = {lesson.id for lesson in get_all_lessons()}

    pedagogy_txt = (frontend_src / "utils" / "pedagogyStore.ts").read_text(encoding="utf-8")
    parsons_txt = (frontend_src / "data" / "parsonsActivities.ts").read_text(encoding="utf-8")
    onboarding_txt = (
        frontend_src / "components" / "Roadmap" / "OnboardingDiagnosticModal.tsx"
    ).read_text(encoding="utf-8")

    for fname, txt in (
        ("pedagogyStore.ts", pedagogy_txt),
        ("parsonsActivities.ts", parsons_txt),
    ):
        for lid in re.findall(r"(?:lessonId|recommendedLessonId)\s*:\s*['\"]([a-z0-9-]+)['\"]", txt):
            assert lid in lesson_ids, f"{fname} references unknown lessonId '{lid}'"

    parsons_track_ids = set(re.findall(r"trackId\s*:\s*'([a-z0-9-]+)'", parsons_txt))
    expected_track_ids = {t.id for t in ALL_TRACKS}
    assert parsons_track_ids == expected_track_ids, (
        f"Parsons track coverage mismatch: missing={expected_track_ids - parsons_track_ids}"
    )

    rec_blocks = re.findall(r"(?:let\s+)?recommendedLessonId\s*=\s*([^;]+);", onboarding_txt)
    assert rec_blocks, "Expected recommendedLessonId assignments in OnboardingDiagnosticModal.tsx"
    for rhs in rec_blocks:
        cleaned = re.sub(r"profileId\s*===\s*['\"][^'\"]+['\"]", "", rhs)
        cleaned = re.sub(r"answers\[['\"][^'\"]+['\"]\]", "", cleaned)
        for lid in re.findall(r"['\"]([a-z0-9-]+)['\"]", cleaned):
            assert lid in lesson_ids, (
                f"OnboardingDiagnosticModal.tsx references unknown recommendedLessonId '{lid}'"
            )

    cat_match = re.search(
        r"export const MISCONCEPTION_CATALOG[\s\S]*?=\s*\{([\s\S]*?)\n\};",
        pedagogy_txt,
    )
    assert cat_match is not None, "MISCONCEPTION_CATALOG block not found in pedagogyStore.ts"
    catalog_tags = set(re.findall(r"(?m)^\s{2}'([a-z0-9-]+)'\s*:\s*\{", cat_match.group(1)))

    for lesson in get_all_lessons():
        questions = list(lesson.quiz) + [s.checkpoint for s in lesson.sections if s.checkpoint]
        for q in questions:
            if q.misconception_tag:
                assert q.misconception_tag in catalog_tags, (
                    f"Lesson '{lesson.id}' question '{q.id}' uses misconception_tag "
                    f"'{q.misconception_tag}' missing from MISCONCEPTION_CATALOG"
                )


@pytest.mark.asyncio
async def test_global_curriculum_search_api(api_client) -> None:
    res_empty = await api_client.get("/api/curriculum/search?q=")
    assert res_empty.status_code == 200
    assert len(res_empty.json()["results"]) >= 5

    res_h = await api_client.get("/api/curriculum/search?q=Hadamard")
    assert res_h.status_code == 200
    items_h = res_h.json()["results"]
    assert len(items_h) >= 1
    assert all(item["kind"] != "flashcard" for item in items_h)

    res_surf = await api_client.get("/api/curriculum/search?q=Surface")
    assert res_surf.status_code == 200
    items_surf = res_surf.json()["results"]
    assert any(item["kind"] in {"lesson", "exercise", "capstone", "exam"} for item in items_surf)
    assert all(item["kind"] != "flashcard" for item in items_surf)

