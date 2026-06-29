"""Initial schema — `chat_messages` for the real-time chat widget.

Revision ID: 001_initial
Revises:
Create Date: 2026-06-26 00:00:00.000000

AGENTS.md "What NOT to Do" #6: this initial migration was reviewed by hand
before committing.
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "001_initial"
down_revisions: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "chat_messages",
        sa.Column("id", sa.String(36), primary_key=True, nullable=False),
        sa.Column("author", sa.String(120), nullable=False, index=True),
        sa.Column("content", sa.Text, nullable=False),
        sa.Column("created_at", sa.DateTime, nullable=False, server_default=sa.func.now()),
    )


def downgrade() -> None:
    op.drop_table("chat_messages")
