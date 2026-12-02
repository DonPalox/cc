"""Shared lossless 0001 -> 0002 (B2B multi-profile user_id) schema migration helper."""

from __future__ import annotations

from datetime import UTC, datetime

from sqlalchemy import Connection, DateTime, bindparam, inspect, text

from app.db.models import DEFAULT_LOCAL_USER_ID


def ensure_default_profile_sync(conn: Connection) -> None:
    """Insert the default single-user local profile if missing."""
    now = datetime.now(UTC)
    existing = conn.execute(
        text("SELECT 1 FROM user_profiles WHERE id = :uid"),
        {"uid": DEFAULT_LOCAL_USER_ID},
    ).first()
    if existing is None:
        stmt = text(
            "INSERT INTO user_profiles "
            "(id, username, display_name, role, password_hash, created_at, last_active_at) "
            "VALUES (:id, :username, :display_name, :role, :password_hash, :created_at, :last_active_at)"
        ).bindparams(
            bindparam("created_at", type_=DateTime(timezone=True)),
            bindparam("last_active_at", type_=DateTime(timezone=True)),
        )
        conn.execute(
            stmt,
            {
                "id": DEFAULT_LOCAL_USER_ID,
                "username": "local",
                "display_name": "Local Learner",
                "role": "instructor",
                "password_hash": "",
                "created_at": now,
                "last_active_at": now,
            },
        )


def upgrade_user_scoping_sync(conn: Connection) -> None:
    """Losslessly upgrade 0001 single-user tables to 0002 multi-profile user_id schema."""
    insp = inspect(conn)
    table_names = set(insp.get_table_names())
    is_sqlite = conn.dialect.name == "sqlite"
    ts_type = "DATETIME" if is_sqlite else "TIMESTAMPTZ"

    if "user_profiles" not in table_names:
        conn.execute(
            text(
                "CREATE TABLE user_profiles ("
                "id VARCHAR(64) NOT NULL PRIMARY KEY, "
                "username VARCHAR(80) NOT NULL UNIQUE, "
                "display_name VARCHAR(120) NOT NULL, "
                "role VARCHAR(24) NOT NULL, "
                "password_hash VARCHAR(256) NOT NULL, "
                f"created_at {ts_type} NOT NULL, "
                f"last_active_at {ts_type} NOT NULL)"
            )
        )
        conn.execute(
            text("CREATE INDEX IF NOT EXISTS ix_user_profiles_username ON user_profiles (username)")
        )

    ensure_default_profile_sync(conn)

    if "radar_items" in table_names:
        conn.execute(
            text("CREATE INDEX IF NOT EXISTS ix_radar_items_published_at ON radar_items (published_at)")
        )
        conn.execute(
            text("CREATE INDEX IF NOT EXISTS ix_radar_items_impact_score ON radar_items (impact_score)")
        )
    if "micro_lessons" in table_names:
        conn.execute(
            text("CREATE INDEX IF NOT EXISTS ix_micro_lessons_radar_item_id ON micro_lessons (radar_item_id)")
        )
        conn.execute(
            text("CREATE INDEX IF NOT EXISTS ix_micro_lessons_specialization_id ON micro_lessons (specialization_id)")
        )

    def _has_col(tbl: str, col: str) -> bool:
        if tbl not in table_names:
            return True
        return any(c["name"] == col for c in insp.get_columns(tbl))

    if is_sqlite:
        if "lesson_progress" in table_names and not _has_col("lesson_progress", "user_id"):
            conn.execute(
                text(
                    "CREATE TABLE lesson_progress_v2 ("
                    "user_id VARCHAR(64) NOT NULL, "
                    "lesson_id VARCHAR(120) NOT NULL, "
                    "completed BOOLEAN NOT NULL, "
                    "best_quiz_score INTEGER NOT NULL, "
                    "attempts INTEGER NOT NULL, "
                    "completed_at DATETIME, "
                    "updated_at DATETIME NOT NULL, "
                    "PRIMARY KEY (user_id, lesson_id))"
                )
            )
            conn.execute(
                text(
                    "INSERT INTO lesson_progress_v2 "
                    "(user_id, lesson_id, completed, best_quiz_score, attempts, completed_at, updated_at) "
                    f"SELECT '{DEFAULT_LOCAL_USER_ID}', lesson_id, completed, best_quiz_score, attempts, completed_at, updated_at "
                    "FROM lesson_progress"
                )
            )
            conn.execute(text("DROP TABLE lesson_progress"))
            conn.execute(text("ALTER TABLE lesson_progress_v2 RENAME TO lesson_progress"))

        if "user_notes" in table_names and not _has_col("user_notes", "user_id"):
            conn.execute(
                text(
                    "CREATE TABLE user_notes_v2 ("
                    "user_id VARCHAR(64) NOT NULL, "
                    "lesson_id VARCHAR(120) NOT NULL, "
                    "content TEXT NOT NULL, "
                    "updated_at DATETIME NOT NULL, "
                    "PRIMARY KEY (user_id, lesson_id))"
                )
            )
            conn.execute(
                text(
                    "INSERT INTO user_notes_v2 (user_id, lesson_id, content, updated_at) "
                    f"SELECT '{DEFAULT_LOCAL_USER_ID}', lesson_id, content, updated_at FROM user_notes"
                )
            )
            conn.execute(text("DROP TABLE user_notes"))
            conn.execute(text("ALTER TABLE user_notes_v2 RENAME TO user_notes"))

        if "saved_circuits" in table_names and not _has_col("saved_circuits", "user_id"):
            conn.execute(
                text(
                    f"ALTER TABLE saved_circuits ADD COLUMN user_id VARCHAR(64) NOT NULL DEFAULT '{DEFAULT_LOCAL_USER_ID}'"
                )
            )
        if "saved_circuits" in table_names:
            conn.execute(
                text("CREATE INDEX IF NOT EXISTS ix_saved_circuits_user_id ON saved_circuits (user_id)")
            )

        if "challenge_submissions" in table_names and not _has_col("challenge_submissions", "user_id"):
            conn.execute(
                text(
                    "CREATE TABLE challenge_submissions_v2 ("
                    "user_id VARCHAR(64) NOT NULL, "
                    "challenge_id VARCHAR(120) NOT NULL, "
                    "passed BOOLEAN NOT NULL, "
                    "passed_tests INTEGER NOT NULL, "
                    "total_tests INTEGER NOT NULL, "
                    "attempts INTEGER NOT NULL, "
                    "last_code TEXT NOT NULL, "
                    "completed_at DATETIME, "
                    "updated_at DATETIME NOT NULL, "
                    "PRIMARY KEY (user_id, challenge_id))"
                )
            )
            conn.execute(
                text(
                    "INSERT INTO challenge_submissions_v2 "
                    "(user_id, challenge_id, passed, passed_tests, total_tests, attempts, last_code, completed_at, updated_at) "
                    f"SELECT '{DEFAULT_LOCAL_USER_ID}', challenge_id, passed, passed_tests, total_tests, attempts, last_code, completed_at, updated_at "
                    "FROM challenge_submissions"
                )
            )
            conn.execute(text("DROP TABLE challenge_submissions"))
            conn.execute(text("ALTER TABLE challenge_submissions_v2 RENAME TO challenge_submissions"))

        if "flashcard_reviews" in table_names and not _has_col("flashcard_reviews", "user_id"):
            conn.execute(
                text(
                    "CREATE TABLE flashcard_reviews_v2 ("
                    "user_id VARCHAR(64) NOT NULL, "
                    "card_id VARCHAR(120) NOT NULL, "
                    "ease_factor FLOAT NOT NULL, "
                    "interval_days INTEGER NOT NULL, "
                    "repetitions INTEGER NOT NULL, "
                    "due_at DATETIME NOT NULL, "
                    "last_rating INTEGER NOT NULL, "
                    "total_reviews INTEGER NOT NULL, "
                    "updated_at DATETIME NOT NULL, "
                    "PRIMARY KEY (user_id, card_id))"
                )
            )
            conn.execute(
                text(
                    "INSERT INTO flashcard_reviews_v2 "
                    "(user_id, card_id, ease_factor, interval_days, repetitions, due_at, last_rating, total_reviews, updated_at) "
                    f"SELECT '{DEFAULT_LOCAL_USER_ID}', card_id, ease_factor, interval_days, repetitions, due_at, last_rating, total_reviews, updated_at "
                    "FROM flashcard_reviews"
                )
            )
            conn.execute(text("DROP TABLE flashcard_reviews"))
            conn.execute(text("ALTER TABLE flashcard_reviews_v2 RENAME TO flashcard_reviews"))
    else:
        for tbl, pk_col in (
            ("lesson_progress", "lesson_id"),
            ("user_notes", "lesson_id"),
            ("challenge_submissions", "challenge_id"),
            ("flashcard_reviews", "card_id"),
        ):
            if tbl in table_names and not _has_col(tbl, "user_id"):
                conn.execute(
                    text(
                        f"ALTER TABLE {tbl} ADD COLUMN user_id VARCHAR(64) NOT NULL DEFAULT '{DEFAULT_LOCAL_USER_ID}'"
                    )
                )
                conn.execute(text(f"ALTER TABLE {tbl} DROP CONSTRAINT IF EXISTS {tbl}_pkey"))
                conn.execute(
                    text(f"ALTER TABLE {tbl} ADD CONSTRAINT {tbl}_pkey PRIMARY KEY (user_id, {pk_col})")
                )
        if "saved_circuits" in table_names and not _has_col("saved_circuits", "user_id"):
            conn.execute(
                text(
                    f"ALTER TABLE saved_circuits ADD COLUMN user_id VARCHAR(64) NOT NULL DEFAULT '{DEFAULT_LOCAL_USER_ID}'"
                )
            )
            conn.execute(
                text("CREATE INDEX IF NOT EXISTS ix_saved_circuits_user_id ON saved_circuits (user_id)")
            )
