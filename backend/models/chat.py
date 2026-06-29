"""ChatMessage — the single model in v1.

More models get added per-task. This one backs the real-time chat widget
(`tasks/active/task-003-chat-widget.md`) and the "messages lost after refresh"
workaround (`memory/known-issues.md` #3).
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import TYPE_CHECKING
from uuid import uuid4

from sqlalchemy import String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from backend.db.base import Base

if TYPE_CHECKING:
    pass


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid4())
    )
    author: Mapped[str] = mapped_column(String(120), nullable=False, index=True)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        nullable=False,
        server_default=func.now(),
        default=lambda: datetime.now(timezone.utc),
    )

    def __repr__(self) -> str:
        return f"<ChatMessage author={self.author!r} id={self.id!r}>"
