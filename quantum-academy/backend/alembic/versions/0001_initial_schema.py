"""Initial QuantaAtlas local schema covering all 8 SQLAlchemy tables.

Revision ID: 0001_initial_schema
Revises:
Create Date: 2026-11-22 20:42:00
"""
from __future__ import annotations

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "0001_initial_schema"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "lesson_progress",
        sa.Column("lesson_id", sa.String(length=120), primary_key=True),
        sa.Column("completed", sa.Boolean(), nullable=False),
        sa.Column("best_quiz_score", sa.Integer(), nullable=False),
        sa.Column("attempts", sa.Integer(), nullable=False),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_table(
        "user_notes",
        sa.Column("lesson_id", sa.String(length=120), primary_key=True),
        sa.Column("content", sa.Text(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_table(
        "saved_circuits",
        sa.Column("id", sa.String(length=64), primary_key=True),
        sa.Column("name", sa.String(length=160), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("num_qubits", sa.Integer(), nullable=False),
        sa.Column("gates_json", sa.Text(), nullable=False),
        sa.Column("noise_json", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_table(
        "radar_items",
        sa.Column("id", sa.String(length=180), primary_key=True),
        sa.Column("source", sa.String(length=120), nullable=False),
        sa.Column("source_type", sa.String(length=40), nullable=False),
        sa.Column("title", sa.String(length=500), nullable=False),
        sa.Column("summary_en", sa.Text(), nullable=False),
        sa.Column("summary_es", sa.Text(), nullable=False),
        sa.Column("url", sa.String(length=600), nullable=False),
        sa.Column("published_at", sa.String(length=64), nullable=False),
        sa.Column("authors_json", sa.Text(), nullable=False),
        sa.Column("specialization_ids_json", sa.Text(), nullable=False),
        sa.Column("module_ids_json", sa.Text(), nullable=False),
        sa.Column("impact_score", sa.Integer(), nullable=False),
        sa.Column("tags_json", sa.Text(), nullable=False),
        sa.Column("fetched_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_table(
        "micro_lessons",
        sa.Column("id", sa.String(length=120), primary_key=True),
        sa.Column(
            "radar_item_id",
            sa.String(length=180),
            sa.ForeignKey("radar_items.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("specialization_id", sa.String(length=80), nullable=False),
        sa.Column("title_es", sa.String(length=300), nullable=False),
        sa.Column("title_en", sa.String(length=300), nullable=False),
        sa.Column("summary_es", sa.Text(), nullable=False),
        sa.Column("summary_en", sa.Text(), nullable=False),
        sa.Column("body_es", sa.Text(), nullable=False),
        sa.Column("body_en", sa.Text(), nullable=False),
        sa.Column("key_equations_json", sa.Text(), nullable=False),
        sa.Column("quiz_json", sa.Text(), nullable=False),
        sa.Column("generated_by", sa.String(length=40), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_table(
        "sync_logs",
        sa.Column("id", sa.String(length=64), primary_key=True),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("finished_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("items_added", sa.Integer(), nullable=False),
        sa.Column("items_updated", sa.Integer(), nullable=False),
        sa.Column("sources_json", sa.Text(), nullable=False),
        sa.Column("status", sa.String(length=32), nullable=False),
        sa.Column("error_message", sa.Text(), nullable=False),
    )
    op.create_table(
        "challenge_submissions",
        sa.Column("challenge_id", sa.String(length=120), primary_key=True),
        sa.Column("passed", sa.Boolean(), nullable=False),
        sa.Column("passed_tests", sa.Integer(), nullable=False),
        sa.Column("total_tests", sa.Integer(), nullable=False),
        sa.Column("attempts", sa.Integer(), nullable=False),
        sa.Column("last_code", sa.Text(), nullable=False),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_table(
        "flashcard_reviews",
        sa.Column("card_id", sa.String(length=120), primary_key=True),
        sa.Column("ease_factor", sa.Float(), nullable=False),
        sa.Column("interval_days", sa.Integer(), nullable=False),
        sa.Column("repetitions", sa.Integer(), nullable=False),
        sa.Column("due_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("last_rating", sa.Integer(), nullable=False),
        sa.Column("total_reviews", sa.Integer(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("flashcard_reviews")
    op.drop_table("challenge_submissions")
    op.drop_table("sync_logs")
    op.drop_table("micro_lessons")
    op.drop_table("radar_items")
    op.drop_table("saved_circuits")
    op.drop_table("user_notes")
    op.drop_table("lesson_progress")
