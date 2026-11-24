"""Add cohorts, user_profiles.cohort_id, and user_pedagogy_state tables.

Revision ID: 0003_pedagogy_and_cohorts
Revises: 0002_user_profiles_b2b
Create Date: 2026-11-23 00:00:00.000000
"""

from __future__ import annotations

import sqlalchemy as sa
from alembic import op

revision = "0003_pedagogy_and_cohorts"
down_revision = "0002_user_profiles_b2b"
branch_labels = None
depends_on = None


def upgrade() -> None:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    tables = set(inspector.get_table_names())
    dialect = bind.dialect.name

    if "cohorts" not in tables:
        op.create_table(
            "cohorts",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column("name", sa.String(length=120), nullable=False),
            sa.Column("code", sa.String(length=32), nullable=False),
            sa.Column("description", sa.Text(), nullable=False, server_default=""),
            sa.Column("created_by", sa.String(length=64), nullable=True),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        )
        op.create_index("ix_cohorts_code", "cohorts", ["code"], unique=True)
        op.create_index("ix_cohorts_created_by", "cohorts", ["created_by"], unique=False)

    if "user_profiles" in tables:
        cols = {col["name"] for col in inspector.get_columns("user_profiles")}
        if "cohort_id" not in cols:
            if dialect == "postgresql":
                op.add_column(
                    "user_profiles",
                    sa.Column(
                        "cohort_id",
                        sa.String(length=64),
                        sa.ForeignKey("cohorts.id", ondelete="SET NULL"),
                        nullable=True,
                    ),
                )
            else:
                op.execute(
                    sa.text(
                        "ALTER TABLE user_profiles "
                        "ADD COLUMN cohort_id VARCHAR(64) REFERENCES cohorts(id) ON DELETE SET NULL"
                    )
                )
        indexes = {idx["name"] for idx in inspector.get_indexes("user_profiles")}
        if "ix_user_profiles_cohort_id" not in indexes:
            op.create_index("ix_user_profiles_cohort_id", "user_profiles", ["cohort_id"], unique=False)

    if "user_pedagogy_state" not in tables:
        op.create_table(
            "user_pedagogy_state",
            sa.Column(
                "user_id",
                sa.String(length=64),
                sa.ForeignKey("user_profiles.id", ondelete="CASCADE"),
                primary_key=True,
            ),
            sa.Column("state_json", sa.Text(), nullable=False, server_default="{}"),
            sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        )


def downgrade() -> None:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    tables = set(inspector.get_table_names())
    dialect = bind.dialect.name

    if "user_pedagogy_state" in tables:
        op.drop_table("user_pedagogy_state")

    if "user_profiles" in tables:
        cols = {col["name"] for col in inspector.get_columns("user_profiles")}
        if "cohort_id" in cols:
            if dialect == "sqlite":
                op.execute(sa.text("DROP INDEX IF EXISTS ix_user_profiles_cohort_id"))
                op.execute(sa.text("DROP INDEX IF EXISTS ix_user_profiles_username"))
                op.create_table(
                    "user_profiles_v2",
                    sa.Column("id", sa.String(length=64), primary_key=True),
                    sa.Column("username", sa.String(length=80), nullable=False),
                    sa.Column("display_name", sa.String(length=120), nullable=False),
                    sa.Column("role", sa.String(length=24), nullable=False, server_default="learner"),
                    sa.Column("password_hash", sa.String(length=256), nullable=False, server_default=""),
                    sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
                    sa.Column("last_active_at", sa.DateTime(timezone=True), nullable=False),
                )
                op.execute(
                    sa.text(
                        "INSERT INTO user_profiles_v2 "
                        "(id, username, display_name, role, password_hash, created_at, last_active_at) "
                        "SELECT id, username, display_name, role, password_hash, created_at, last_active_at "
                        "FROM user_profiles"
                    )
                )
                op.drop_table("user_profiles")
                op.rename_table("user_profiles_v2", "user_profiles")
                op.create_index("ix_user_profiles_username", "user_profiles", ["username"], unique=True)
            else:
                op.drop_index("ix_user_profiles_cohort_id", table_name="user_profiles")
                op.drop_column("user_profiles", "cohort_id")

    if "cohorts" in tables:
        op.execute(sa.text("DROP INDEX IF EXISTS ix_cohorts_created_by"))
        op.execute(sa.text("DROP INDEX IF EXISTS ix_cohorts_code"))
        op.drop_table("cohorts")
