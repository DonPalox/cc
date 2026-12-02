"""Catalog and validation helpers for coding challenges, capstones, and flashcards."""

from __future__ import annotations

from app.curriculum import get_lesson, get_track
from app.curriculum.pack_loader import load_content_packs
from app.practice.challenges import CHALLENGES
from app.practice.flashcards import FLASHCARDS
from app.practice.grader import grade_submission
from app.practice.schema import CodingChallenge, FlashcardItem, GradeResponse

_LOADED_PACKS = load_content_packs(include_tracks=False)
ALL_CHALLENGES: list[CodingChallenge] = [*CHALLENGES, *_LOADED_PACKS.challenges]
ALL_FLASHCARDS: list[FlashcardItem] = [*FLASHCARDS, *_LOADED_PACKS.flashcards]

_CHALLENGE_BY_ID: dict[str, CodingChallenge] = {c.id: c for c in ALL_CHALLENGES}
_FLASHCARD_BY_ID: dict[str, FlashcardItem] = {f.id: f for f in ALL_FLASHCARDS}


def validate_practice_integrity() -> None:
    """Verify unique IDs and valid curriculum references for challenges and flashcards."""
    if len(_CHALLENGE_BY_ID) != len(ALL_CHALLENGES):
        raise ValueError("Duplicate challenge IDs detected")
    if len(_FLASHCARD_BY_ID) != len(ALL_FLASHCARDS):
        raise ValueError("Duplicate flashcard IDs detected")

    for ch in ALL_CHALLENGES:
        if get_track(ch.track_id) is None:
            raise ValueError(f"Challenge '{ch.id}' references unknown track '{ch.track_id}'")
        if ch.lesson_id is not None and get_lesson(ch.lesson_id) is None:
            raise ValueError(f"Challenge '{ch.id}' references unknown lesson '{ch.lesson_id}'")

    for fc in ALL_FLASHCARDS:
        if get_track(fc.track_id) is None:
            raise ValueError(f"Flashcard '{fc.id}' references unknown track '{fc.track_id}'")
        if fc.lesson_id is not None and get_lesson(fc.lesson_id) is None:
            raise ValueError(f"Flashcard '{fc.id}' references unknown lesson '{fc.lesson_id}'")


validate_practice_integrity()


def list_challenges(
    kind: str | None = None,
    track_id: str | None = None,
    lesson_id: str | None = None,
) -> list[CodingChallenge]:
    items = ALL_CHALLENGES
    if kind:
        items = [c for c in items if c.kind == kind]
    if track_id:
        items = [c for c in items if c.track_id == track_id]
    if lesson_id:
        items = [c for c in items if c.lesson_id == lesson_id]
    return items


def get_challenge(challenge_id: str) -> CodingChallenge | None:
    return _CHALLENGE_BY_ID.get(challenge_id)


def list_flashcards(track_id: str | None = None) -> list[FlashcardItem]:
    if track_id:
        return [f for f in ALL_FLASHCARDS if f.track_id == track_id]
    return ALL_FLASHCARDS


def get_flashcard(card_id: str) -> FlashcardItem | None:
    return _FLASHCARD_BY_ID.get(card_id)


def evaluate_challenge(challenge_id: str, code: str) -> GradeResponse:
    ch = get_challenge(challenge_id)
    if ch is None:
        raise KeyError(f"Challenge '{challenge_id}' not found")
    return grade_submission(ch, code)
