"""SQLAlchemy 2.0 ORM models for progress, saved circuits, and Quantum Radar."""

from datetime import UTC, datetime

from sqlalchemy import Boolean, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

DEFAULT_LOCAL_USER_ID = "local-default"


def utcnow() -> datetime:
    """Return timezone-aware UTC timestamp."""
    return datetime.now(UTC)


class Base(DeclarativeBase):
    """Declarative base for all ORM models."""


class Cohort(Base):
    """Instructor-managed classroom or study cohort."""

    __tablename__ = "cohorts"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    code: Mapped[str] = mapped_column(String(32), unique=True, index=True, nullable=False)
    description: Mapped[str] = mapped_column(Text, default="", nullable=False)
    created_by: Mapped[str | None] = mapped_column(String(64), nullable=True, index=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, nullable=False
    )


class UserProfile(Base):
    """Local or intranet-cohort learner/instructor account."""

    __tablename__ = "user_profiles"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    username: Mapped[str] = mapped_column(String(80), unique=True, index=True, nullable=False)
    display_name: Mapped[str] = mapped_column(String(120), nullable=False)
    role: Mapped[str] = mapped_column(String(24), default="learner", nullable=False)
    password_hash: Mapped[str] = mapped_column(String(256), default="", nullable=False)
    cohort_id: Mapped[str | None] = mapped_column(
        String(64),
        ForeignKey("cohorts.id", ondelete="SET NULL"),
        default=None,
        nullable=True,
        index=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, nullable=False
    )
    last_active_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow, nullable=False
    )


class UserPedagogyState(Base):
    """Server-persisted pedagogical state (onboarding, checkpoints, missions, Parsons)."""

    __tablename__ = "user_pedagogy_state"

    user_id: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("user_profiles.id", ondelete="CASCADE"),
        primary_key=True,
    )
    state_json: Mapped[str] = mapped_column(Text, default="{}", nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow, nullable=False
    )


class LessonProgress(Base):
    """Tracks completion and best quiz score for each curriculum lesson."""

    __tablename__ = "lesson_progress"

    user_id: Mapped[str] = mapped_column(
        String(64), primary_key=True, default=DEFAULT_LOCAL_USER_ID
    )
    lesson_id: Mapped[str] = mapped_column(String(120), primary_key=True)
    completed: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    best_quiz_score: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    attempts: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow, nullable=False
    )


class UserNote(Base):
    """Personal Markdown notes per lesson."""

    __tablename__ = "user_notes"

    user_id: Mapped[str] = mapped_column(
        String(64), primary_key=True, default=DEFAULT_LOCAL_USER_ID
    )
    lesson_id: Mapped[str] = mapped_column(String(120), primary_key=True)
    content: Mapped[str] = mapped_column(Text, default="", nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow, nullable=False
    )


class SavedCircuit(Base):
    """User-saved quantum circuits from Circuit Studio."""

    __tablename__ = "saved_circuits"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(
        String(64), default=DEFAULT_LOCAL_USER_ID, index=True, nullable=False
    )
    name: Mapped[str] = mapped_column(String(160), nullable=False)
    description: Mapped[str] = mapped_column(Text, default="", nullable=False)
    num_qubits: Mapped[int] = mapped_column(Integer, nullable=False)
    gates_json: Mapped[str] = mapped_column(Text, nullable=False)
    noise_json: Mapped[str] = mapped_column(Text, default="{}", nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, nullable=False
    )


class RadarItem(Base):
    """Live or baseline curated entry in the Quantum Frontier Radar."""

    __tablename__ = "radar_items"

    id: Mapped[str] = mapped_column(String(180), primary_key=True)
    source: Mapped[str] = mapped_column(String(120), nullable=False)
    source_type: Mapped[str] = mapped_column(String(40), nullable=False)
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    summary_en: Mapped[str] = mapped_column(Text, nullable=False)
    summary_es: Mapped[str] = mapped_column(Text, nullable=False)
    url: Mapped[str] = mapped_column(String(600), nullable=False)
    published_at: Mapped[str] = mapped_column(String(64), index=True, nullable=False)
    authors_json: Mapped[str] = mapped_column(Text, default="[]", nullable=False)
    specialization_ids_json: Mapped[str] = mapped_column(Text, default="[]", nullable=False)
    module_ids_json: Mapped[str] = mapped_column(Text, default="[]", nullable=False)
    impact_score: Mapped[int] = mapped_column(Integer, default=50, index=True, nullable=False)
    tags_json: Mapped[str] = mapped_column(Text, default="[]", nullable=False)
    fetched_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, nullable=False
    )


class MicroLesson(Base):
    """Synthesized bilingual micro-lesson generated from a Radar item."""

    __tablename__ = "micro_lessons"

    id: Mapped[str] = mapped_column(String(120), primary_key=True)
    radar_item_id: Mapped[str] = mapped_column(
        String(180),
        ForeignKey("radar_items.id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )
    specialization_id: Mapped[str] = mapped_column(String(80), index=True, nullable=False)
    title_es: Mapped[str] = mapped_column(String(300), nullable=False)
    title_en: Mapped[str] = mapped_column(String(300), nullable=False)
    summary_es: Mapped[str] = mapped_column(Text, nullable=False)
    summary_en: Mapped[str] = mapped_column(Text, nullable=False)
    body_es: Mapped[str] = mapped_column(Text, nullable=False)
    body_en: Mapped[str] = mapped_column(Text, nullable=False)
    key_equations_json: Mapped[str] = mapped_column(Text, default="[]", nullable=False)
    quiz_json: Mapped[str] = mapped_column(Text, default="[]", nullable=False)
    generated_by: Mapped[str] = mapped_column(String(40), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, nullable=False
    )


class SyncLog(Base):
    """Audit log for live Quantum Radar sync executions."""

    __tablename__ = "sync_logs"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    finished_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    items_added: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    items_updated: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    sources_json: Mapped[str] = mapped_column(Text, default="{}", nullable=False)
    status: Mapped[str] = mapped_column(String(32), default="ok", nullable=False)
    error_message: Mapped[str] = mapped_column(Text, default="", nullable=False)


class ChallengeSubmission(Base):
    """Persists autograded coding exercise and specialization capstone progress."""

    __tablename__ = "challenge_submissions"

    user_id: Mapped[str] = mapped_column(
        String(64), primary_key=True, default=DEFAULT_LOCAL_USER_ID
    )
    challenge_id: Mapped[str] = mapped_column(String(120), primary_key=True)
    passed: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    passed_tests: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    total_tests: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    attempts: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    last_code: Mapped[str] = mapped_column(Text, default="", nullable=False)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow, nullable=False
    )


class FlashcardReview(Base):
    """SM-2 spaced repetition state for each flashcard."""

    __tablename__ = "flashcard_reviews"

    user_id: Mapped[str] = mapped_column(
        String(64), primary_key=True, default=DEFAULT_LOCAL_USER_ID
    )
    card_id: Mapped[str] = mapped_column(String(120), primary_key=True)
    ease_factor: Mapped[float] = mapped_column(Float, default=2.5, nullable=False)
    interval_days: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    repetitions: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    due_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, nullable=False)
    last_rating: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    total_reviews: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow, nullable=False
    )
