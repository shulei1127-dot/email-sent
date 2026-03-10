"""add ai review placeholder fields to reports

Revision ID: 20260310_0002
Revises: 20260309_0001
Create Date: 2026-03-10 18:10:00
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "20260310_0002"
down_revision: Union[str, None] = "20260309_0001"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "reports",
        sa.Column("ai_review_status", sa.String(length=32), nullable=False, server_default="pending"),
    )
    op.add_column("reports", sa.Column("ai_review_result", sa.Text(), nullable=True))


def downgrade() -> None:
    op.drop_column("reports", "ai_review_result")
    op.drop_column("reports", "ai_review_status")
