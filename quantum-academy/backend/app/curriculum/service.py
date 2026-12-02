"""Aggregated curriculum catalog, prerequisite validation, and mastery helper."""

from __future__ import annotations

from typing import Any

from app.curriculum.core_phase0 import CORE_PHASE0_TRACK
from app.curriculum.core_phase1 import CORE_PHASE1_TRACK
from app.curriculum.core_phase2 import CORE_PHASE2_TRACK
from app.curriculum.core_pre0 import CORE_PRE0_TRACK
from app.curriculum.enrichment_core import CORE_ENRICHMENTS
from app.curriculum.enrichment_specs_a import SPECS_A_ENRICHMENTS
from app.curriculum.enrichment_specs_b import SPECS_B_ENRICHMENTS
from app.curriculum.enrichment_specs_c import SPECS_C_ENRICHMENTS
from app.curriculum.hardware_data import HARDWARE_PLATFORMS
from app.curriculum.pack_loader import load_content_packs
from app.curriculum.schema import Lesson, Track
from app.curriculum.spec_algorithms import SPEC_ALGORITHMS_TRACK
from app.curriculum.spec_chemistry import SPEC_CHEMISTRY_TRACK
from app.curriculum.spec_crypto import SPEC_CRYPTO_TRACK
from app.curriculum.spec_hardware import SPEC_HARDWARE_TRACK
from app.curriculum.spec_qec import SPEC_QEC_TRACK
from app.curriculum.spec_qml import SPEC_QML_TRACK
from app.curriculum.spec_software import SPEC_SOFTWARE_TRACK

_ALL_ENRICHMENTS: dict[str, dict[str, Any]] = {
    **CORE_ENRICHMENTS,
    **SPECS_A_ENRICHMENTS,
    **SPECS_B_ENRICHMENTS,
    **SPECS_C_ENRICHMENTS,
}


def _apply_lesson_enrichment(lesson: Lesson, spec: dict[str, Any] | None) -> Lesson:
    if not spec:
        return lesson

    sections = [s.model_copy(deep=True) for s in lesson.sections]
    chk1 = spec.get("section1_checkpoint")
    if chk1 is not None and sections and sections[0].checkpoint is None:
        sections[0] = sections[0].model_copy(update={"checkpoint": chk1})

    sec3_code = spec.get("section3_code")
    if sec3_code and len(sections) >= 3 and not sections[2].code_example:
        sections[2] = sections[2].model_copy(update={"code_example": sec3_code})

    for sec_idx, deriv in (spec.get("section_derivations") or {}).items():
        if 0 <= sec_idx < len(sections) and sections[sec_idx].derivation is None:
            sections[sec_idx] = sections[sec_idx].model_copy(
                update={"derivation": deriv.model_copy(deep=True)}
            )

    for sec_idx, example in (spec.get("section_worked_examples") or {}).items():
        if 0 <= sec_idx < len(sections) and sections[sec_idx].worked_example is None:
            sections[sec_idx] = sections[sec_idx].model_copy(
                update={"worked_example": example.model_copy(deep=True)}
            )

    for extra_sec in spec.get("extra_sections", []):
        sections.append(extra_sec.model_copy(deep=True))

    quiz = [q.model_copy(deep=True) for q in lesson.quiz]
    quiz_upgrades = spec.get("quiz_tier2_upgrades") or {}
    for idx, q in enumerate(quiz):
        if q.id in quiz_upgrades and q.tier2_prompt is None:
            quiz[idx] = q.model_copy(update=quiz_upgrades[q.id])
    existing_q_ids = {q.id for q in quiz}
    for extra_q in spec.get("extra_quiz", []):
        if extra_q.id not in existing_q_ids:
            quiz.append(extra_q.model_copy(deep=True))
            existing_q_ids.add(extra_q.id)

    lab = lesson.lab.model_copy(deep=True)
    mission_overrides = spec.get("mission_overrides") or {}
    if mission_overrides and lab.missions:
        updated_missions = []
        for mission in lab.missions:
            if mission.id in mission_overrides:
                updated_missions.append(mission.model_copy(update=mission_overrides[mission.id]))
            else:
                updated_missions.append(mission)
        lab = lab.model_copy(update={"missions": updated_missions})

    problem_set = [p.model_copy(deep=True) for p in lesson.problem_set]
    existing_p_ids = {p.id for p in problem_set}
    for extra_p in spec.get("problem_set", []):
        if extra_p.id not in existing_p_ids:
            problem_set.append(extra_p.model_copy(deep=True))
            existing_p_ids.add(extra_p.id)

    return lesson.model_copy(
        update={"sections": sections, "quiz": quiz, "lab": lab, "problem_set": problem_set}
    )


def _enrich_track(track: Track) -> Track:
    enriched_lessons = [
        _apply_lesson_enrichment(lesson, _ALL_ENRICHMENTS.get(lesson.id))
        for lesson in track.lessons
    ]
    return track.model_copy(update={"lessons": enriched_lessons})


ALL_TRACKS: list[Track] = sorted(
    [
        _enrich_track(t)
        for t in (
            CORE_PRE0_TRACK,
            CORE_PHASE0_TRACK,
            CORE_PHASE1_TRACK,
            CORE_PHASE2_TRACK,
            SPEC_ALGORITHMS_TRACK,
            SPEC_HARDWARE_TRACK,
            SPEC_QEC_TRACK,
            SPEC_SOFTWARE_TRACK,
            SPEC_CHEMISTRY_TRACK,
            SPEC_CRYPTO_TRACK,
            SPEC_QML_TRACK,
        )
    ]
    + [_enrich_track(t) for t in load_content_packs(include_practice=False).tracks],
    key=lambda t: t.phase_order,
)

_TRACK_BY_ID: dict[str, Track] = {t.id: t for t in ALL_TRACKS}
_LESSON_BY_ID: dict[str, Lesson] = {
    lesson.id: lesson for track in ALL_TRACKS for lesson in track.lessons
}


def _assert_acyclic(adj: dict[str, list[str]], label: str) -> None:
    state: dict[str, int] = {}

    def _visit(node: str) -> None:
        state[node] = 1
        for dep in adj.get(node, []):
            dep_state = state.get(dep, 0)
            if dep_state == 1:
                raise ValueError(f"Prerequisite cycle detected in {label} involving '{dep}'")
            if dep_state == 0:
                _visit(dep)
        state[node] = 2

    for key in adj:
        if state.get(key, 0) == 0:
            _visit(key)


def validate_curriculum_integrity() -> None:
    """Verify unique IDs, valid track/lesson prerequisite references, and DAG acyclicity."""
    if len(_TRACK_BY_ID) != len(ALL_TRACKS):
        raise ValueError("Duplicate track IDs detected in curriculum")
    total_lessons = sum(len(t.lessons) for t in ALL_TRACKS)
    if len(_LESSON_BY_ID) != total_lessons:
        raise ValueError("Duplicate lesson IDs detected in curriculum")
    for track in ALL_TRACKS:
        for pre in track.prerequisites:
            if pre not in _TRACK_BY_ID:
                raise ValueError(f"Track '{track.id}' references unknown prereq track '{pre}'")
        for lesson in track.lessons:
            if lesson.track_id != track.id:
                raise ValueError(f"Lesson '{lesson.id}' track_id mismatch: {lesson.track_id}")
            for pre_l in lesson.prerequisites:
                if pre_l not in _LESSON_BY_ID:
                    raise ValueError(f"Lesson '{lesson.id}' references unknown prereq '{pre_l}'")
    _assert_acyclic({t.id: t.prerequisites for t in ALL_TRACKS}, "tracks")
    _assert_acyclic({lesson.id: lesson.prerequisites for lesson in _LESSON_BY_ID.values()}, "lessons")


validate_curriculum_integrity()


def get_tracks() -> list[Track]:
    return ALL_TRACKS


def get_track(track_id: str) -> Track | None:
    return _TRACK_BY_ID.get(track_id)


def get_lesson(lesson_id: str) -> Lesson | None:
    return _LESSON_BY_ID.get(lesson_id)


def get_all_lessons() -> list[Lesson]:
    return list(_LESSON_BY_ID.values())


def get_hardware_platforms() -> list[dict]:
    return HARDWARE_PLATFORMS
