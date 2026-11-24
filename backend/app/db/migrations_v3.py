"""Lossless runtime migration v2 -> v3: cohorts, user_profiles.cohort_id, user_pedagogy_state."""

from __future__ import annotations

from sqlalchemy import inspect, text
from sqlalchemy.engine import Connection

from app.db.models import Cohort, UserPedagogyState


def upgrade_pedagogy_and_cohorts_sync(sync_conn: Connection) -> None:
    """Idempotently add cohorts, user_profiles.cohort_id, and user_pedagogy_state."""
    inspector = inspect(sync_conn)
    tables = set(inspector.get_table_names())

    if "cohorts" not in tables:
        Cohort.__table__.create(sync_conn, checkfirst=True)

    if "user_profiles" in tables:
        cols = {col["name"] for col in inspector.get_columns("user_profiles")}
        if "cohort_id" not in cols:
            dialect = sync_conn.dialect.name
            if dialect == "postgresql":
                sync_conn.execute(
                    text(
                        "ALTER TABLE user_profiles "
                        "ADD COLUMN IF NOT EXISTS cohort_id VARCHAR(64) "
                        "REFERENCES cohorts(id) ON DELETE SET NULL"
                    )
                )
            else:
                sync_conn.execute(
                    text(
                        "ALTER TABLE user_profiles "
                        "ADD COLUMN cohort_id VARCHAR(64) REFERENCES cohorts(id) ON DELETE SET NULL"
                    )
                )
        indexes = {idx["name"] for idx in inspector.get_indexes("user_profiles")}
        if "ix_user_profiles_cohort_id" not in indexes:
            sync_conn.execute(
                text("CREATE INDEX IF NOT EXISTS ix_user_profiles_cohort_id ON user_profiles (cohort_id)")
            )

    if "user_pedagogy_state" not in tables:
        UserPedagogyState.__table__.create(sync_conn, checkfirst=True)
