"""Autograded coding exercises, specialization capstones, and SM-2 flashcards."""

from app.practice.challenges import CHALLENGES
from app.practice.flashcards import FLASHCARDS
from app.practice.grader import grade_submission
from app.practice.service import (
    ALL_CHALLENGES,
    ALL_FLASHCARDS,
    evaluate_challenge,
    get_challenge,
    get_flashcard,
    list_challenges,
    list_flashcards,
    validate_practice_integrity,
)

__all__ = [
    "ALL_CHALLENGES",
    "ALL_FLASHCARDS",
    "CHALLENGES",
    "FLASHCARDS",
    "evaluate_challenge",
    "get_challenge",
    "get_flashcard",
    "grade_submission",
    "list_challenges",
    "list_flashcards",
    "validate_practice_integrity",
]
