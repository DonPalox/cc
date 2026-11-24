"""Add user_profiles table and user_id scoping across learner persistence tables.

Revision ID: 0002_user_profiles_b2b
Revises: 0001_initial_schema
Create Date: 2026-11-22 21:35:00
"""

from __future__ import annotations

from typing import Sequence, Union

from alembic import op
from sqlalchemy import text

from app.db.migrations_v2 import upgrade_user_scoping_sync
from app.db.models import DEFAULT_LOCAL_USER_ID

revision: str = "0002_user_profiles_b2b"
down_revision: Union[str, Sequence[str], None] = "0001_initial_schema"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    upgrade_user_scoping_sync(op.get_bind())


def downgrade() -> None:
    conn = op.get_bind()
    is_sqlite = conn.dialect.name == "sqlite"

    if is_sqlite:
        conn.execute(
            text(
                "CREATE TABLE lesson_progress_v1 ("
                "lesson_id VARCHAR(120) NOT NULL PRIMARY KEY, "
                "completed BOOLEAN NOT NULL, "
                "best_quiz_score INTEGER NOT NULL, "
                "attempts INTEGER NOT NULL, "
                "completed_at DATETIME, "
                "updated_at DATETIME NOT NULL)"
            )
        )
        conn.execute(
            text(
                "INSERT INTO lesson_progress_v1 "
                "(lesson_id, completed, best_quiz_score, attempts, completed_at, updated_at) "
                "SELECT lesson_id, completed, best_quiz_score, attempts, completed_at, updated_at "
                f"FROM lesson_progress WHERE user_id = '{DEFAULT_LOCAL_USER_ID}'"
            )
        )
        conn.execute(text("DROP TABLE lesson_progress"))
        conn.execute(text("ALTER TABLE lesson_progress_v1 RENAME TO lesson_progress"))

        conn.execute(
            text(
                "CREATE TABLE user_notes_v1 ("
                "lesson_id VARCHAR(120) NOT NULL PRIMARY KEY, "
                "content TEXT NOT NULL, "
                "updated_at DATETIME NOT NULL)"
            )
        )
        conn.execute(
            text(
                "INSERT INTO user_notes_v1 (lesson_id, content, updated_at) "
                f"SELECT lesson_id, content, updated_at FROM user_notes WHERE user_id = '{DEFAULT_LOCAL_USER_ID}'"
            )
        )
        conn.execute(text("DROP TABLE user_notes"))
        conn.execute(text("ALTER TABLE user_notes_v1 RENAME TO user_notes"))

        conn.execute(text("DROP INDEX IF EXISTS ix_saved_circuits_user_id"))
        conn.execute(
            text(
                "CREATE TABLE saved_circuits_v1 ("
                "id VARCHAR(64) NOT NULL PRIMARY KEY, "
                "name VARCHAR(160) NOT NULL, "
                "description TEXT NOT NULL, "
                "num_qubits INTEGER NOT NULL, "
                "gates_json TEXT NOT NULL, "
                "noise_json TEXT NOT NULL, "
                "created_at DATETIME NOT NULL)"
            )
        )
        conn.execute(
            text(
                "INSERT INTO saved_circuits_v1 "
                "(id, name, description, num_qubits, gates_json, noise_json, created_at) "
                "SELECT id, name, description, num_qubits, gates_json, noise_json, created_at "
                f"FROM saved_circuits WHERE user_id = '{DEFAULT_LOCAL_USER_ID}'"
            )
        )
        conn.execute(text("DROP TABLE saved_circuits"))
        conn.execute(text("ALTER TABLE saved_circuits_v1 RENAME TO saved_circuits"))

        conn.execute(
            text(
                "CREATE TABLE challenge_submissions_v1 ("
                "challenge_id VARCHAR(120) NOT NULL PRIMARY KEY, "
                "passed BOOLEAN NOT NULL, "
                "passed_tests INTEGER NOT NULL, "
                "total_tests INTEGER NOT NULL, "
                "attempts INTEGER NOT NULL, "
                "last_code TEXT NOT NULL, "
                "completed_at DATETIME, "
                "updated_at DATETIME NOT NULL)"
            )
        )
        conn.execute(
            text(
                "INSERT INTO challenge_submissions_v1 "
                "(challenge_id, passed, passed_tests, total_tests, attempts, last_code, completed_at, updated_at) "
                "SELECT challenge_id, passed, passed_tests, total_tests, attempts, last_code, completed_at, updated_at "
                f"FROM challenge_submissions WHERE user_id = '{DEFAULT_LOCAL_USER_ID}'"
            )
        )
        conn.execute(text("DROP TABLE challenge_submissions"))
        conn.execute(text("ALTER TABLE challenge_submissions_v1 RENAME TO challenge_submissions"))

        conn.execute(
            text(
                "CREATE TABLE flashcard_reviews_v1 ("
                "card_id VARCHAR(120) NOT NULL PRIMARY KEY, "
                "ease_factor FLOAT NOT NULL, "
                "interval_days INTEGER NOT NULL, "
                "repetitions INTEGER NOT NULL, "
                "due_at DATETIME NOT NULL, "
                "last_rating INTEGER NOT NULL, "
                "total_reviews INTEGER NOT NULL, "
                "updated_at DATETIME NOT NULL)"
            )
        )
        conn.execute(
            text(
                "INSERT INTO flashcard_reviews_v1 "
                "(card_id, ease_factor, interval_days, repetitions, due_at, last_rating, total_reviews, updated_at) "
                "SELECT card_id, ease_factor, interval_days, repetitions, due_at, last_rating, total_reviews, updated_at "
                f"FROM flashcard_reviews WHERE user_id = '{DEFAULT_LOCAL_USER_ID}'"
            )
        )
        conn.execute(text("DROP TABLE flashcard_reviews"))
        conn.execute(text("ALTER TABLE flashcard_reviews_v1 RENAME TO flashcard_reviews"))
    else:
        for tbl, pk_col in (
            ("lesson_progress", "lesson_id"),
            ("user_notes", "lesson_id"),
            ("challenge_submissions", "challenge_id"),
            ("flashcard_reviews", "card_id"),
        ):
            conn.execute(
                text(f"DELETE FROM {tbl} WHERE user_id <> '{DEFAULT_LOCAL_USER_ID}'")
            )
            conn.execute(text(f"ALTER TABLE {tbl} DROP CONSTRAINT IF EXISTS {tbl}_pkey"))
            conn.execute(text(f"ALTER TABLE {tbl} DROP COLUMN IF EXISTS user_id"))
            conn.execute(text(f"ALTER TABLE {tbl} ADD CONSTRAINT {tbl}_pkey PRIMARY KEY ({pk_col})"))
        conn.execute(text(f"DELETE FROM saved_circuits WHERE user_id <> '{DEFAULT_LOCAL_USER_ID}'"))
        conn.execute(text("DROP INDEX IF EXISTS ix_saved_circuits_user_id"))
        conn.execute(text("ALTER TABLE saved_circuits DROP COLUMN IF EXISTS user_id"))

    conn.execute(text("DROP INDEX IF EXISTS ix_user_profiles_username"))
    conn.execute(text("DROP TABLE IF EXISTS user_profiles"))
