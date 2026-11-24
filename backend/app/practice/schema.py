"""Pydantic schemas for autograded exercises, specialization capstones, and SM-2 flashcards."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field

from app.curriculum.schema import BiText


class CodingChallenge(BaseModel):
    """Autograded coding exercise or specialization capstone project."""

    id: str = Field(min_length=1)
    kind: Literal["exercise", "capstone"]
    track_id: str = Field(min_length=1)
    lesson_id: str | None = None
    difficulty: Literal["beginner", "intermediate", "advanced", "frontier"]
    estimated_minutes: int = Field(ge=5, le=240)
    title: BiText
    prompt: BiText
    milestones: list[BiText] = Field(min_length=2)
    hints: list[BiText] = Field(min_length=2)
    starter_code: str = Field(min_length=1)
    reference_solution: str = Field(min_length=1)
    grader_script: str = Field(min_length=1)


class FlashcardItem(BaseModel):
    """Bilingual spaced-repetition flashcard with optional LaTeX front/back."""

    id: str = Field(min_length=1)
    track_id: str = Field(min_length=1)
    lesson_id: str | None = None
    tags: list[str] = Field(default_factory=list)
    front: BiText
    front_tex: str | None = None
    back: BiText
    back_tex: str | None = None


class GradeTestResult(BaseModel):
    """Outcome of a single grader assertion."""

    name_es: str
    name_en: str
    passed: bool
    detail: str = ""


class GradeResponse(BaseModel):
    """Complete grading output returned by Quantum Grader."""

    challenge_id: str
    passed: bool
    passed_tests: int
    total_tests: int
    results: list[GradeTestResult] = Field(default_factory=list)
    stdout: str = ""
    stderr: str = ""
    execution_ms: int = 0
    circuit_summary: dict[str, Any] | None = None
