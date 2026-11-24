"""Repository layer decoupling FastAPI routes and services from SQLAlchemy/SQLite."""

from __future__ import annotations

import json
import uuid
from datetime import UTC, datetime, timedelta
from typing import Any, Literal

from pydantic import BaseModel, Field
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import (
    DEFAULT_LOCAL_USER_ID,
    ChallengeSubmission,
    FlashcardReview,
    LessonProgress,
    MicroLesson,
    RadarItem,
    SavedCircuit,
    SyncLog,
    UserNote,
    UserPedagogyState,
)


def _utcnow() -> datetime:
    return datetime.now(UTC)


def _iso_utc(dt: datetime) -> str:
    aware = dt if dt.tzinfo else dt.replace(tzinfo=UTC)
    return aware.isoformat()


def _parse_dt(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        dt = datetime.fromisoformat(value)
        return dt if dt.tzinfo else dt.replace(tzinfo=UTC)
    except ValueError:
        return _utcnow()


def _loads_json(raw: Any, default: Any) -> Any:
    if raw is None:
        return default
    if isinstance(raw, (list, dict)):
        return raw
    if isinstance(raw, str):
        text = raw.strip()
        if not text:
            return default
        try:
            return json.loads(text)
        except Exception:
            return default
    return default


class ProgressRecord(BaseModel):
    lesson_id: str
    completed: bool
    best_quiz_score: int = Field(ge=0, le=100)
    attempts: int = Field(ge=0)
    completed_at: str | None = None
    updated_at: str


class NoteRecord(BaseModel):
    lesson_id: str
    content: str
    updated_at: str


class SavedCircuitCreate(BaseModel):
    name: str = Field(min_length=1, max_length=160)
    description: str = ""
    num_qubits: int = Field(ge=1, le=8)
    gates: list[dict[str, Any]]
    noise: dict[str, Any] = Field(default_factory=dict)


class SavedCircuitRecord(BaseModel):
    id: str
    name: str
    description: str
    num_qubits: int
    gates: list[dict[str, Any]]
    noise: dict[str, Any]
    created_at: str


class MicroLessonExport(BaseModel):
    id: str
    radar_item_id: str
    specialization_id: str
    title_es: str
    title_en: str
    summary_es: str
    summary_en: str
    body_es: str
    body_en: str
    key_equations: list[str]
    quiz: list[dict[str, Any]]
    generated_by: str
    created_at: str


class ChallengeSubmissionRecord(BaseModel):
    challenge_id: str
    passed: bool
    passed_tests: int = Field(ge=0)
    total_tests: int = Field(ge=0)
    attempts: int = Field(ge=0)
    last_code: str = ""
    completed_at: str | None = None
    updated_at: str


class FlashcardReviewRecord(BaseModel):
    card_id: str
    ease_factor: float = Field(ge=1.3, le=3.5)
    interval_days: int = Field(ge=0)
    repetitions: int = Field(ge=0)
    due_at: str
    last_rating: int = Field(ge=0, le=4)
    total_reviews: int = Field(ge=0)
    updated_at: str


class PedagogyOnboardingRecord(BaseModel):
    completedAt: str = ""
    profileId: str = "beginner"
    score: int = 0
    totalQuestions: int = 0
    recommendedLessonId: str = ""
    recommendedTracks: list[str] = Field(default_factory=list)


class PedagogyCheckpointRecord(BaseModel):
    selectedOrigIdx: int = 0
    correct: bool = False
    answeredAt: str = ""


class PedagogyMissionRecord(BaseModel):
    predictSelectedIdx: int | None = None
    predictCorrect: bool | None = None
    verified: bool | None = None
    explainText: str | None = Field(default=None, max_length=2000)
    explainAck: bool | None = None
    completedAt: str | None = None


class PedagogyChallengeMetaRecord(BaseModel):
    attempts: int = Field(default=0, ge=0)
    hintsRevealed: int = Field(default=0, ge=0)
    viewedSolution: bool = False
    autonomousPass: bool = False


class PedagogyParsonsRecord(BaseModel):
    completed: bool = False
    attempts: int = Field(default=0, ge=0)
    completedAt: str = ""


class PedagogyMisconceptionRecord(BaseModel):
    tag: str
    count: int = Field(default=0, ge=0)
    lastSeenAt: str = ""
    lessonId: str = ""
    resolved: bool = False


class PedagogyNumericRecord(BaseModel):
    solved: bool = False
    attempts: int = Field(default=0, ge=0)
    lastValue: float | None = None
    solvedAt: str = ""


class PedagogyExamResultRecord(BaseModel):
    passed: bool = False
    bestScore: int = Field(default=0, ge=0, le=100)
    attempts: int = Field(default=0, ge=0)
    passedAt: str = ""
    updatedAt: str = ""


class PedagogyStatePayload(BaseModel):
    onboarding: PedagogyOnboardingRecord | None = None
    checkpoints: dict[str, PedagogyCheckpointRecord] = Field(default_factory=dict)
    missions: dict[str, PedagogyMissionRecord] = Field(default_factory=dict)
    challengeMeta: dict[str, PedagogyChallengeMetaRecord] = Field(default_factory=dict)
    parsonsProgress: dict[str, PedagogyParsonsRecord] = Field(default_factory=dict)
    misconceptions: dict[str, PedagogyMisconceptionRecord] = Field(default_factory=dict)
    numericProgress: dict[str, PedagogyNumericRecord] = Field(default_factory=dict)
    examResults: dict[str, PedagogyExamResultRecord] = Field(default_factory=dict)


def normalize_pedagogy_dict(raw: Any) -> dict[str, Any]:
    """Validate and normalize a pedagogy state object into canonical JSON-ready dict."""
    if isinstance(raw, PedagogyStatePayload):
        payload = raw
    elif isinstance(raw, dict):
        try:
            payload = PedagogyStatePayload.model_validate(raw)
        except Exception:
            payload = PedagogyStatePayload()
    else:
        payload = PedagogyStatePayload()
    return payload.model_dump(exclude_none=True)


def merge_pedagogy_states(base: Any, incoming: Any) -> dict[str, Any]:
    """Deterministically merge two pedagogy states without losing completed mastery."""
    a = normalize_pedagogy_dict(base)
    b = normalize_pedagogy_dict(incoming)

    merged: dict[str, Any] = {
        "checkpoints": {},
        "missions": {},
        "challengeMeta": {},
        "parsonsProgress": {},
        "misconceptions": {},
        "numericProgress": {},
        "examResults": {},
    }

    oa = a.get("onboarding")
    ob = b.get("onboarding")
    if oa and ob:
        merged["onboarding"] = (
            ob if str(ob.get("completedAt", "")) >= str(oa.get("completedAt", "")) else oa
        )
    elif ob or oa:
        merged["onboarding"] = ob or oa

    for cp_id in set(a["checkpoints"]) | set(b["checkpoints"]):
        ca = a["checkpoints"].get(cp_id)
        cb = b["checkpoints"].get(cp_id)
        if ca and cb:
            if bool(ca.get("correct")) != bool(cb.get("correct")):
                chosen = ca if ca.get("correct") else cb
            elif str(cb.get("answeredAt", "")) >= str(ca.get("answeredAt", "")):
                chosen = cb
            else:
                chosen = ca
            merged["checkpoints"][cp_id] = {**chosen}
        else:
            merged["checkpoints"][cp_id] = {**(cb or ca)}

    for m_id in set(a["missions"]) | set(b["missions"]):
        ma = a["missions"].get(m_id)
        mb = b["missions"].get(m_id)
        if ma and mb:
            rec: dict[str, Any] = {}
            if bool(ma.get("predictCorrect")) != bool(mb.get("predictCorrect")):
                winner = ma if ma.get("predictCorrect") else mb
                if "predictSelectedIdx" in winner:
                    rec["predictSelectedIdx"] = winner["predictSelectedIdx"]
                rec["predictCorrect"] = bool(winner.get("predictCorrect"))
            else:
                if "predictSelectedIdx" in mb:
                    rec["predictSelectedIdx"] = mb["predictSelectedIdx"]
                elif "predictSelectedIdx" in ma:
                    rec["predictSelectedIdx"] = ma["predictSelectedIdx"]
                if "predictCorrect" in mb or "predictCorrect" in ma:
                    rec["predictCorrect"] = bool(mb.get("predictCorrect") or ma.get("predictCorrect"))
            if ma.get("verified") or mb.get("verified"):
                rec["verified"] = True
            elif "verified" in mb or "verified" in ma:
                rec["verified"] = bool(mb.get("verified") if "verified" in mb else ma.get("verified"))
            explain_text = mb.get("explainText") if mb.get("explainText") else ma.get("explainText")
            if explain_text is not None:
                rec["explainText"] = explain_text
            if ma.get("explainAck") or mb.get("explainAck"):
                rec["explainAck"] = True
            elif "explainAck" in mb or "explainAck" in ma:
                rec["explainAck"] = bool(
                    mb.get("explainAck") if "explainAck" in mb else ma.get("explainAck")
                )
            completed_at = max(str(ma.get("completedAt") or ""), str(mb.get("completedAt") or ""))
            if completed_at:
                rec["completedAt"] = completed_at
            merged["missions"][m_id] = rec
        else:
            merged["missions"][m_id] = {**(mb or ma)}

    for cid in set(a["challengeMeta"]) | set(b["challengeMeta"]):
        ca = a["challengeMeta"].get(cid, {})
        cb = b["challengeMeta"].get(cid, {})
        merged["challengeMeta"][cid] = {
            "attempts": max(int(ca.get("attempts", 0)), int(cb.get("attempts", 0))),
            "hintsRevealed": max(int(ca.get("hintsRevealed", 0)), int(cb.get("hintsRevealed", 0))),
            "viewedSolution": bool(ca.get("viewedSolution") or cb.get("viewedSolution")),
            "autonomousPass": bool(ca.get("autonomousPass") or cb.get("autonomousPass")),
        }

    for pid in set(a["parsonsProgress"]) | set(b["parsonsProgress"]):
        pa = a["parsonsProgress"].get(pid, {})
        pb = b["parsonsProgress"].get(pid, {})
        completed = bool(pa.get("completed") or pb.get("completed"))
        completed_at = ""
        if completed:
            ca_ts = str(pa.get("completedAt") or "") if pa.get("completed") else ""
            cb_ts = str(pb.get("completedAt") or "") if pb.get("completed") else ""
            completed_at = cb_ts or ca_ts
        merged["parsonsProgress"][pid] = {
            "completed": completed,
            "attempts": max(int(pa.get("attempts", 0)), int(pb.get("attempts", 0))),
            "completedAt": completed_at,
        }

    for tag in set(a["misconceptions"]) | set(b["misconceptions"]):
        ma = a["misconceptions"].get(tag)
        mb = b["misconceptions"].get(tag)
        if ma and mb:
            ts_a = str(ma.get("lastSeenAt", ""))
            ts_b = str(mb.get("lastSeenAt", ""))
            if ts_b > ts_a:
                resolved = bool(mb.get("resolved", False))
            elif ts_a > ts_b:
                resolved = bool(ma.get("resolved", False))
            else:
                resolved = bool(ma.get("resolved") or mb.get("resolved"))
            merged["misconceptions"][tag] = {
                "tag": str(mb.get("tag") or ma.get("tag") or tag),
                "count": max(int(ma.get("count", 0)), int(mb.get("count", 0))),
                "lastSeenAt": max(ts_a, ts_b),
                "lessonId": str(mb.get("lessonId") or ma.get("lessonId") or ""),
                "resolved": resolved,
            }
        else:
            merged["misconceptions"][tag] = {**(mb or ma)}

    for nid in set(a.get("numericProgress", {})) | set(b.get("numericProgress", {})):
        na = a.get("numericProgress", {}).get(nid, {})
        nb = b.get("numericProgress", {}).get(nid, {})
        solved = bool(na.get("solved") or nb.get("solved"))
        solved_at = max(
            str(na.get("solvedAt") or "") if na.get("solved") else "",
            str(nb.get("solvedAt") or "") if nb.get("solved") else "",
        )
        last_val = nb.get("lastValue") if "lastValue" in nb else na.get("lastValue")
        rec_num: dict[str, Any] = {
            "solved": solved,
            "attempts": max(int(na.get("attempts", 0)), int(nb.get("attempts", 0))),
            "solvedAt": solved_at,
        }
        if last_val is not None:
            rec_num["lastValue"] = last_val
        merged["numericProgress"][nid] = rec_num

    for eid in set(a.get("examResults", {})) | set(b.get("examResults", {})):
        ea = a.get("examResults", {}).get(eid, {})
        eb = b.get("examResults", {}).get(eid, {})
        passed = bool(ea.get("passed") or eb.get("passed"))
        passed_at = max(
            str(ea.get("passedAt") or "") if ea.get("passed") else "",
            str(eb.get("passedAt") or "") if eb.get("passed") else "",
        )
        merged["examResults"][eid] = {
            "passed": passed,
            "bestScore": max(int(ea.get("bestScore", 0)), int(eb.get("bestScore", 0))),
            "attempts": max(int(ea.get("attempts", 0)), int(eb.get("attempts", 0))),
            "passedAt": passed_at,
            "updatedAt": max(str(ea.get("updatedAt", "")), str(eb.get("updatedAt", ""))),
        }

    return normalize_pedagogy_dict(merged)


class AcademySnapshot(BaseModel):
    version: int = 3
    exported_at: str
    progress: list[ProgressRecord] = Field(default_factory=list)
    notes: list[NoteRecord] = Field(default_factory=list)
    circuits: list[SavedCircuitRecord] = Field(default_factory=list)
    micro_lessons: list[MicroLessonExport] = Field(default_factory=list)
    challenge_submissions: list[ChallengeSubmissionRecord] = Field(default_factory=list)
    flashcard_reviews: list[FlashcardReviewRecord] = Field(default_factory=list)
    pedagogy: PedagogyStatePayload | None = None


class AcademyRepository:
    """Async repository for student progress, notes, circuits, and radar cache."""

    def __init__(
        self, session: AsyncSession, user_id: str = DEFAULT_LOCAL_USER_ID
    ) -> None:
        self.session = session
        self.user_id = user_id or DEFAULT_LOCAL_USER_ID

    async def list_progress(self) -> list[ProgressRecord]:
        rows = (
            await self.session.scalars(
                select(LessonProgress).where(LessonProgress.user_id == self.user_id)
            )
        ).all()
        return [
            ProgressRecord(
                lesson_id=row.lesson_id,
                completed=row.completed,
                best_quiz_score=row.best_quiz_score,
                attempts=row.attempts,
                completed_at=row.completed_at.isoformat() if row.completed_at else None,
                updated_at=row.updated_at.isoformat(),
            )
            for row in rows
        ]

    async def upsert_progress(
        self,
        lesson_id: str,
        completed: bool | None = None,
        quiz_score: int | None = None,
    ) -> ProgressRecord:
        row = await self.session.get(LessonProgress, (self.user_id, lesson_id))
        now = _utcnow()
        if row is None:
            auto_completed = (
                bool(completed)
                if completed is not None
                else bool(quiz_score is not None and quiz_score >= 70)
            )
            row = LessonProgress(
                user_id=self.user_id,
                lesson_id=lesson_id,
                completed=auto_completed,
                best_quiz_score=quiz_score if quiz_score is not None else 0,
                attempts=1 if quiz_score is not None else 0,
                completed_at=now if auto_completed else None,
                updated_at=now,
            )
            self.session.add(row)
        else:
            if completed is not None:
                row.completed = completed
                if completed and row.completed_at is None:
                    row.completed_at = now
                elif not completed:
                    row.completed_at = None
            if quiz_score is not None:
                row.attempts += 1
                if quiz_score > row.best_quiz_score:
                    row.best_quiz_score = quiz_score
                if quiz_score >= 70 and not row.completed:
                    row.completed = True
                    row.completed_at = now
            row.updated_at = now

        await self.session.commit()
        await self.session.refresh(row)
        return ProgressRecord(
            lesson_id=row.lesson_id,
            completed=row.completed,
            best_quiz_score=row.best_quiz_score,
            attempts=row.attempts,
            completed_at=row.completed_at.isoformat() if row.completed_at else None,
            updated_at=row.updated_at.isoformat(),
        )

    async def list_notes(self) -> list[NoteRecord]:
        rows = (
            await self.session.scalars(
                select(UserNote).where(UserNote.user_id == self.user_id)
            )
        ).all()
        return [
            NoteRecord(
                lesson_id=row.lesson_id,
                content=row.content,
                updated_at=row.updated_at.isoformat(),
            )
            for row in rows
        ]

    async def upsert_note(self, lesson_id: str, content: str) -> NoteRecord:
        row = await self.session.get(UserNote, (self.user_id, lesson_id))
        now = _utcnow()
        if row is None:
            row = UserNote(
                user_id=self.user_id,
                lesson_id=lesson_id,
                content=content,
                updated_at=now,
            )
            self.session.add(row)
        else:
            row.content = content
            row.updated_at = now
        await self.session.commit()
        await self.session.refresh(row)
        return NoteRecord(
            lesson_id=row.lesson_id,
            content=row.content,
            updated_at=row.updated_at.isoformat(),
        )

    async def list_circuits(self) -> list[SavedCircuitRecord]:
        rows = (
            await self.session.scalars(
                select(SavedCircuit)
                .where(SavedCircuit.user_id == self.user_id)
                .order_by(SavedCircuit.created_at.desc())
            )
        ).all()
        return [
            SavedCircuitRecord(
                id=row.id,
                name=row.name,
                description=row.description,
                num_qubits=row.num_qubits,
                gates=_loads_json(row.gates_json, []),
                noise=_loads_json(row.noise_json, {}),
                created_at=row.created_at.isoformat(),
            )
            for row in rows
        ]

    async def create_circuit(self, payload: SavedCircuitCreate) -> SavedCircuitRecord:
        circuit_id = f"circ-{uuid.uuid4().hex[:12]}"
        now = _utcnow()
        row = SavedCircuit(
            id=circuit_id,
            user_id=self.user_id,
            name=payload.name,
            description=payload.description,
            num_qubits=payload.num_qubits,
            gates_json=json.dumps(payload.gates),
            noise_json=json.dumps(payload.noise),
            created_at=now,
        )
        self.session.add(row)
        await self.session.commit()
        return SavedCircuitRecord(
            id=row.id,
            name=row.name,
            description=row.description,
            num_qubits=row.num_qubits,
            gates=payload.gates,
            noise=payload.noise,
            created_at=now.isoformat(),
        )

    async def delete_circuit(self, circuit_id: str) -> bool:
        row = await self.session.get(SavedCircuit, circuit_id)
        if row is None or row.user_id != self.user_id:
            return False
        await self.session.delete(row)
        await self.session.commit()
        return True

    async def list_micro_lessons(self) -> list[MicroLessonExport]:
        rows = (
            await self.session.scalars(
                select(MicroLesson).order_by(MicroLesson.created_at.desc())
            )
        ).all()
        return [
            MicroLessonExport(
                id=row.id,
                radar_item_id=row.radar_item_id,
                specialization_id=row.specialization_id,
                title_es=row.title_es,
                title_en=row.title_en,
                summary_es=row.summary_es,
                summary_en=row.summary_en,
                body_es=row.body_es,
                body_en=row.body_en,
                key_equations=_loads_json(row.key_equations_json, []),
                quiz=_loads_json(row.quiz_json, []),
                generated_by=row.generated_by,
                created_at=row.created_at.isoformat(),
            )
            for row in rows
        ]

    async def list_challenge_submissions(self) -> list[ChallengeSubmissionRecord]:
        rows = (
            await self.session.scalars(
                select(ChallengeSubmission).where(
                    ChallengeSubmission.user_id == self.user_id
                )
            )
        ).all()
        return [
            ChallengeSubmissionRecord(
                challenge_id=row.challenge_id,
                passed=row.passed,
                passed_tests=row.passed_tests,
                total_tests=row.total_tests,
                attempts=row.attempts,
                last_code=row.last_code,
                completed_at=_iso_utc(row.completed_at) if row.completed_at else None,
                updated_at=_iso_utc(row.updated_at),
            )
            for row in rows
        ]

    async def record_challenge_submission(
        self,
        challenge_id: str,
        passed: bool,
        passed_tests: int,
        total_tests: int,
        code: str,
    ) -> ChallengeSubmissionRecord:
        row = await self.session.get(ChallengeSubmission, (self.user_id, challenge_id))
        now = _utcnow()
        if row is None:
            row = ChallengeSubmission(
                user_id=self.user_id,
                challenge_id=challenge_id,
                passed=passed,
                passed_tests=passed_tests,
                total_tests=total_tests,
                attempts=1,
                last_code=code,
                completed_at=now if passed else None,
                updated_at=now,
            )
            self.session.add(row)
        else:
            row.attempts += 1
            row.last_code = code
            row.total_tests = total_tests
            if passed:
                row.passed = True
                row.passed_tests = total_tests
                if row.completed_at is None:
                    row.completed_at = now
            elif not row.passed:
                row.passed_tests = max(row.passed_tests, passed_tests)
            row.updated_at = now

        await self.session.commit()
        await self.session.refresh(row)
        return ChallengeSubmissionRecord(
            challenge_id=row.challenge_id,
            passed=row.passed,
            passed_tests=row.passed_tests,
            total_tests=row.total_tests,
            attempts=row.attempts,
            last_code=row.last_code,
            completed_at=_iso_utc(row.completed_at) if row.completed_at else None,
            updated_at=_iso_utc(row.updated_at),
        )

    async def list_flashcard_reviews(self) -> list[FlashcardReviewRecord]:
        rows = (
            await self.session.scalars(
                select(FlashcardReview).where(FlashcardReview.user_id == self.user_id)
            )
        ).all()
        return [
            FlashcardReviewRecord(
                card_id=row.card_id,
                ease_factor=round(row.ease_factor, 4),
                interval_days=row.interval_days,
                repetitions=row.repetitions,
                due_at=_iso_utc(row.due_at),
                last_rating=row.last_rating,
                total_reviews=row.total_reviews,
                updated_at=_iso_utc(row.updated_at),
            )
            for row in rows
        ]

    async def record_flashcard_review(
        self, card_id: str, rating: Literal[1, 2, 3, 4]
    ) -> FlashcardReviewRecord:
        """Apply SM-2 spaced repetition scheduling and persist review state."""
        row = await self.session.get(FlashcardReview, (self.user_id, card_id))
        now = _utcnow()
        ease = row.ease_factor if row is not None else 2.5
        reps = row.repetitions if row is not None else 0
        interval = row.interval_days if row is not None else 0

        if rating == 1:
            reps = 0
            interval = 0
            ease = max(1.3, ease - 0.2)
            due_at = now + timedelta(minutes=10)
        elif rating == 2:
            if reps == 0:
                reps = 1
                interval = 1
            else:
                interval = max(2, round(max(1, interval) * 1.2))
            ease = max(1.3, ease - 0.15)
            due_at = now + timedelta(days=interval)
        elif rating == 3:
            reps = reps + 1
            if reps == 1:
                interval = 1
            elif reps == 2:
                interval = 6
            else:
                interval = max(1, round(interval * ease))
            due_at = now + timedelta(days=interval)
        else:  # rating == 4
            reps = reps + 1
            if reps == 1:
                interval = 4
            else:
                interval = max(6, round(max(1, interval) * ease * 1.3))
            ease = min(3.2, ease + 0.15)
            due_at = now + timedelta(days=interval)

        if row is None:
            row = FlashcardReview(
                user_id=self.user_id,
                card_id=card_id,
                ease_factor=round(ease, 4),
                interval_days=interval,
                repetitions=reps,
                due_at=due_at,
                last_rating=rating,
                total_reviews=1,
                updated_at=now,
            )
            self.session.add(row)
        else:
            row.ease_factor = round(ease, 4)
            row.interval_days = interval
            row.repetitions = reps
            row.due_at = due_at
            row.last_rating = rating
            row.total_reviews += 1
            row.updated_at = now

        await self.session.commit()
        await self.session.refresh(row)
        return FlashcardReviewRecord(
            card_id=row.card_id,
            ease_factor=round(row.ease_factor, 4),
            interval_days=row.interval_days,
            repetitions=row.repetitions,
            due_at=_iso_utc(row.due_at),
            last_rating=row.last_rating,
            total_reviews=row.total_reviews,
            updated_at=_iso_utc(row.updated_at),
        )

    async def get_pedagogy_state(self) -> tuple[dict[str, Any], str | None]:
        row = await self.session.get(UserPedagogyState, self.user_id)
        if row is None:
            return normalize_pedagogy_dict({}), None
        return normalize_pedagogy_dict(_loads_json(row.state_json, {})), _iso_utc(row.updated_at)

    async def _stage_pedagogy_state(
        self,
        state: dict[str, Any] | PedagogyStatePayload,
        mode: Literal["merge", "replace"] = "merge",
    ) -> tuple[dict[str, Any], UserPedagogyState]:
        incoming = normalize_pedagogy_dict(state)
        row = await self.session.get(UserPedagogyState, self.user_id)
        if row is not None and mode == "merge":
            existing = normalize_pedagogy_dict(_loads_json(row.state_json, {}))
            next_state = merge_pedagogy_states(existing, incoming)
        else:
            next_state = incoming

        now = _utcnow()
        serialized = json.dumps(next_state, ensure_ascii=False)
        if row is None:
            row = UserPedagogyState(
                user_id=self.user_id,
                state_json=serialized,
                updated_at=now,
            )
            self.session.add(row)
        else:
            row.state_json = serialized
            row.updated_at = now
        return next_state, row

    async def upsert_pedagogy_state(
        self,
        state: dict[str, Any] | PedagogyStatePayload,
        mode: Literal["merge", "replace"] = "merge",
    ) -> tuple[dict[str, Any], str]:
        next_state, row = await self._stage_pedagogy_state(state, mode=mode)
        await self.session.commit()
        await self.session.refresh(row)
        return next_state, _iso_utc(row.updated_at)

    async def export_snapshot(self) -> AcademySnapshot:
        pedagogy_dict, _ = await self.get_pedagogy_state()
        return AcademySnapshot(
            version=3,
            exported_at=_utcnow().isoformat(),
            progress=await self.list_progress(),
            notes=await self.list_notes(),
            circuits=await self.list_circuits(),
            micro_lessons=await self.list_micro_lessons(),
            challenge_submissions=await self.list_challenge_submissions(),
            flashcard_reviews=await self.list_flashcard_reviews(),
            pedagogy=PedagogyStatePayload.model_validate(pedagogy_dict),
        )

    async def import_snapshot(
        self,
        snapshot: AcademySnapshot,
        mode: Literal["merge", "replace"] = "merge",
    ) -> dict[str, int]:
        if mode == "replace":
            await self.session.execute(
                delete(LessonProgress).where(LessonProgress.user_id == self.user_id)
            )
            await self.session.execute(
                delete(UserNote).where(UserNote.user_id == self.user_id)
            )
            await self.session.execute(
                delete(SavedCircuit).where(SavedCircuit.user_id == self.user_id)
            )
            if self.user_id == DEFAULT_LOCAL_USER_ID:
                await self.session.execute(delete(MicroLesson))
            await self.session.execute(
                delete(ChallengeSubmission).where(
                    ChallengeSubmission.user_id == self.user_id
                )
            )
            await self.session.execute(
                delete(FlashcardReview).where(FlashcardReview.user_id == self.user_id)
            )
            await self.session.execute(
                delete(UserPedagogyState).where(UserPedagogyState.user_id == self.user_id)
            )

        counts = {
            "progress": 0,
            "notes": 0,
            "circuits": 0,
            "micro_lessons": 0,
            "challenge_submissions": 0,
            "flashcard_reviews": 0,
            "pedagogy": 0,
        }

        for item in snapshot.progress:
            existing = await self.session.get(
                LessonProgress, (self.user_id, item.lesson_id)
            )
            if existing is None:
                self.session.add(
                    LessonProgress(
                        user_id=self.user_id,
                        lesson_id=item.lesson_id,
                        completed=item.completed,
                        best_quiz_score=item.best_quiz_score,
                        attempts=item.attempts,
                        completed_at=_parse_dt(item.completed_at),
                        updated_at=_parse_dt(item.updated_at) or _utcnow(),
                    )
                )
            else:
                existing.completed = existing.completed or item.completed
                existing.best_quiz_score = max(existing.best_quiz_score, item.best_quiz_score)
                existing.attempts = max(existing.attempts, item.attempts)
                if existing.completed and existing.completed_at is None:
                    existing.completed_at = _parse_dt(item.completed_at) or _utcnow()
                existing.updated_at = _utcnow()
            counts["progress"] += 1

        for note in snapshot.notes:
            existing_note = await self.session.get(
                UserNote, (self.user_id, note.lesson_id)
            )
            if existing_note is None:
                self.session.add(
                    UserNote(
                        user_id=self.user_id,
                        lesson_id=note.lesson_id,
                        content=note.content,
                        updated_at=_parse_dt(note.updated_at) or _utcnow(),
                    )
                )
            else:
                existing_note.content = note.content
                existing_note.updated_at = _utcnow()
            counts["notes"] += 1

        for circ in snapshot.circuits:
            existing_circ = await self.session.get(SavedCircuit, circ.id)
            if existing_circ is None:
                self.session.add(
                    SavedCircuit(
                        id=circ.id,
                        user_id=self.user_id,
                        name=circ.name,
                        description=circ.description,
                        num_qubits=circ.num_qubits,
                        gates_json=json.dumps(circ.gates),
                        noise_json=json.dumps(circ.noise),
                        created_at=_parse_dt(circ.created_at) or _utcnow(),
                    )
                )
            elif existing_circ.user_id == self.user_id:
                existing_circ.name = circ.name
                existing_circ.description = circ.description
                existing_circ.num_qubits = circ.num_qubits
                existing_circ.gates_json = json.dumps(circ.gates)
                existing_circ.noise_json = json.dumps(circ.noise)
            else:
                # Clone under a fresh ID so another user's saved circuit row is never overwritten
                self.session.add(
                    SavedCircuit(
                        id=f"circ-{uuid.uuid4().hex[:12]}",
                        user_id=self.user_id,
                        name=circ.name,
                        description=circ.description,
                        num_qubits=circ.num_qubits,
                        gates_json=json.dumps(circ.gates),
                        noise_json=json.dumps(circ.noise),
                        created_at=_parse_dt(circ.created_at) or _utcnow(),
                    )
                )
            counts["circuits"] += 1

        if self.user_id == DEFAULT_LOCAL_USER_ID:
            for ml in snapshot.micro_lessons:
                radar_exists = await self.session.get(RadarItem, ml.radar_item_id)
                if radar_exists is None:
                    continue
                existing_ml = await self.session.get(MicroLesson, ml.id)
                if existing_ml is None:
                    self.session.add(
                        MicroLesson(
                            id=ml.id,
                            radar_item_id=ml.radar_item_id,
                            specialization_id=ml.specialization_id,
                            title_es=ml.title_es,
                            title_en=ml.title_en,
                            summary_es=ml.summary_es,
                            summary_en=ml.summary_en,
                            body_es=ml.body_es,
                            body_en=ml.body_en,
                            key_equations_json=json.dumps(ml.key_equations),
                            quiz_json=json.dumps(ml.quiz),
                            generated_by=ml.generated_by,
                            created_at=_parse_dt(ml.created_at) or _utcnow(),
                        )
                    )
                    counts["micro_lessons"] += 1

        for sub in snapshot.challenge_submissions:
            existing_sub = await self.session.get(
                ChallengeSubmission, (self.user_id, sub.challenge_id)
            )
            if existing_sub is None:
                self.session.add(
                    ChallengeSubmission(
                        user_id=self.user_id,
                        challenge_id=sub.challenge_id,
                        passed=sub.passed,
                        passed_tests=sub.passed_tests,
                        total_tests=sub.total_tests,
                        attempts=sub.attempts,
                        last_code=sub.last_code,
                        completed_at=_parse_dt(sub.completed_at),
                        updated_at=_parse_dt(sub.updated_at) or _utcnow(),
                    )
                )
            else:
                existing_sub.passed = existing_sub.passed or sub.passed
                existing_sub.passed_tests = max(existing_sub.passed_tests, sub.passed_tests)
                existing_sub.total_tests = max(existing_sub.total_tests, sub.total_tests)
                existing_sub.attempts = max(existing_sub.attempts, sub.attempts)
                if sub.last_code:
                    existing_sub.last_code = sub.last_code
                if existing_sub.passed and existing_sub.completed_at is None:
                    existing_sub.completed_at = _parse_dt(sub.completed_at) or _utcnow()
                existing_sub.updated_at = _utcnow()
            counts["challenge_submissions"] += 1

        for rev in snapshot.flashcard_reviews:
            existing_rev = await self.session.get(
                FlashcardReview, (self.user_id, rev.card_id)
            )
            if existing_rev is None:
                self.session.add(
                    FlashcardReview(
                        user_id=self.user_id,
                        card_id=rev.card_id,
                        ease_factor=rev.ease_factor,
                        interval_days=rev.interval_days,
                        repetitions=rev.repetitions,
                        due_at=_parse_dt(rev.due_at) or _utcnow(),
                        last_rating=rev.last_rating,
                        total_reviews=rev.total_reviews,
                        updated_at=_parse_dt(rev.updated_at) or _utcnow(),
                    )
                )
            elif rev.total_reviews >= existing_rev.total_reviews:
                existing_rev.ease_factor = rev.ease_factor
                existing_rev.interval_days = rev.interval_days
                existing_rev.repetitions = rev.repetitions
                existing_rev.due_at = _parse_dt(rev.due_at) or _utcnow()
                existing_rev.last_rating = rev.last_rating
                existing_rev.total_reviews = rev.total_reviews
                existing_rev.updated_at = _utcnow()
            counts["flashcard_reviews"] += 1

        if snapshot.pedagogy is not None:
            await self._stage_pedagogy_state(snapshot.pedagogy, mode=mode)
            counts["pedagogy"] = 1

        await self.session.commit()
        return counts

    async def get_latest_sync_log(self) -> dict[str, Any] | None:
        row = (
            await self.session.scalars(
                select(SyncLog).order_by(SyncLog.finished_at.desc()).limit(1)
            )
        ).first()
        if row is None:
            return None
        return {
            "id": row.id,
            "started_at": row.started_at.isoformat(),
            "finished_at": row.finished_at.isoformat(),
            "items_added": row.items_added,
            "items_updated": row.items_updated,
            "sources": _loads_json(row.sources_json, {}),
            "status": row.status,
            "error_message": row.error_message,
        }
