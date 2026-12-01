"""Pydantic schemas for the bilingual (ES/EN) Quantum Computing curriculum."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field, model_validator


class BiText(BaseModel):
    """Bilingual text pair (Spanish and English)."""

    es: str = Field(min_length=1)
    en: str = Field(min_length=1)


class QuizQuestion(BaseModel):
    """Multiple-choice assessment question with bilingual rationale and optional Two-Tier diagnostic."""

    id: str = Field(min_length=1)
    prompt: BiText
    options: list[BiText] = Field(min_length=3, max_length=5)
    correct_index: int = Field(ge=0, le=4)
    explanation: BiText
    misconception_tag: str | None = None
    tier2_prompt: BiText | None = None
    tier2_options: list[BiText] = Field(default_factory=list)
    tier2_correct_index: int | None = Field(default=None, ge=0, le=4)
    tier2_explanation: BiText | None = None

    @model_validator(mode="after")
    def _validate_indices(self) -> QuizQuestion:
        if self.correct_index >= len(self.options):
            raise ValueError(
                f"QuizQuestion '{self.id}' correct_index={self.correct_index} out of bounds for {len(self.options)} options"
            )
        if self.tier2_correct_index is not None and self.tier2_options:
            if self.tier2_correct_index >= len(self.tier2_options):
                raise ValueError(
                    f"QuizQuestion '{self.id}' tier2_correct_index={self.tier2_correct_index} out of bounds"
                )
        return self


class DerivationStep(BaseModel):
    """Single algebraic or conceptual step inside a derivation or worked example."""

    label: BiText
    explanation: BiText
    equation: str | None = None


class FormalDerivation(BaseModel):
    """Collapsible university-level mathematical proof or derivation."""

    title: BiText
    summary: BiText | None = None
    steps: list[DerivationStep] = Field(min_length=2)
    takeaway: BiText | None = None


class WorkedExample(BaseModel):
    """Step-by-step solved numerical or algebraic problem with optional verification script."""

    title: BiText
    problem: BiText
    steps: list[DerivationStep] = Field(min_length=2)
    result: BiText
    verification_code: str | None = None


class NumericVariant(BaseModel):
    """Single parameterized instance for a quantitative calculation problem."""

    params: dict[str, float | int | str] = Field(default_factory=dict)
    numeric_answer: float
    explanation: BiText | None = None


class NumericQuestion(BaseModel):
    """Quantitative problem with tolerance checking and optional randomized variants."""

    id: str = Field(min_length=1)
    prompt: BiText
    unit: str = ""
    numeric_answer: float
    tolerance: float = Field(default=0.01, gt=0)
    formula_hint: BiText | None = None
    explanation: BiText
    misconception_tag: str | None = None
    variants: list[NumericVariant] = Field(default_factory=list)


class LessonSection(BaseModel):
    """Structured pedagogical block inside a lesson."""

    title: BiText
    body: BiText
    equations: list[str] = Field(default_factory=list)
    code_example: str | None = None
    callout: BiText | None = None
    checkpoint: QuizQuestion | None = None
    derivation: FormalDerivation | None = None
    worked_example: WorkedExample | None = None


class LabMission(BaseModel):
    """Guided Predict-Observe-Explain (POE) verifiable mission inside a lesson lab."""

    id: str = Field(min_length=1)
    title: BiText
    poe_predict_prompt: BiText | None = None
    poe_predict_options: list[BiText] = Field(default_factory=list)
    poe_predict_correct: int | None = None
    goal: BiText
    verify_kind: Literal[
        "manual_poe",
        "bloch_target",
        "bloch_mixed",
        "circuit_state",
        "circuit_entangled",
        "circuit_noisy",
        "bb84_eve",
        "surface_decode",
        "vqe_accurate",
        "linalg_check",
        "sandbox_run",
        "hardware_explore",
    ] = "manual_poe"
    verify_params: dict[str, Any] = Field(default_factory=dict)
    explain_prompt: BiText | None = None


class LabPreset(BaseModel):
    """Interactive lab binding for a lesson."""

    kind: Literal[
        "linear_algebra",
        "bloch",
        "circuit",
        "sandbox",
        "hardware_compare",
        "surface_code",
        "bb84",
        "variational",
    ]
    preset_id: str | None = None
    title: BiText
    instructions: BiText
    default_noise_enabled: bool = False
    default_result_tab: str | None = None
    missions: list[LabMission] = Field(default_factory=list)


class Reference(BaseModel):
    """Academic paper, textbook, or official standard link."""

    title: str
    authors_or_org: str
    year: int
    url: str


class Lesson(BaseModel):
    """Complete self-contained bilingual lesson."""

    id: str = Field(min_length=1)
    track_id: str = Field(min_length=1)
    order: int = Field(ge=1)
    title: BiText
    summary: BiText
    difficulty: Literal["beginner", "intermediate", "advanced", "frontier"]
    estimated_minutes: int = Field(ge=10, le=180)
    prerequisites: list[str] = Field(default_factory=list)
    learning_objectives: list[BiText] = Field(min_length=2)
    sections: list[LessonSection] = Field(min_length=2)
    lab: LabPreset
    quiz: list[QuizQuestion] = Field(min_length=2)
    problem_set: list[NumericQuestion] = Field(default_factory=list)
    references: list[Reference] = Field(min_length=1)
    tags: list[str] = Field(default_factory=list)


class Track(BaseModel):
    """Core phase or specialization track grouping ordered lessons."""

    id: str = Field(min_length=1)
    category: Literal["core", "specialization"]
    phase_order: int = Field(ge=-1)
    title: BiText
    subtitle: BiText
    description: BiText
    badge: str
    color_token: str
    prerequisites: list[str] = Field(default_factory=list)
    lessons: list[Lesson] = Field(min_length=2)
