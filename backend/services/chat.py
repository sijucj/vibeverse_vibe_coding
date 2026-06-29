"""ChatService — keeps route handlers thin and the persistence logic testable.

All methods are async; they run inside the transaction opened by the
`get_db` dependency, so callers don't manage the session lifecycle.
"""

from __future__ import annotations

from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.chat import ChatMessage
from backend.schemas.chat import ChatMessageCreate

_RECENT_LIMIT = 100


class ChatService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def add_message(self, payload: ChatMessageCreate) -> ChatMessage:
        message = ChatMessage(author=payload.author, content=payload.content)
        self.session.add(message)
        await self.session.flush()  # assigns id / created_at without committing
        await self.session.refresh(message)
        return message

    async def list_recent(self, limit: int = _RECENT_LIMIT) -> Sequence[ChatMessage]:
        result = await self.session.execute(
            select(ChatMessage).order_by(ChatMessage.created_at.asc()).limit(limit)
        )
        return result.scalars().all()
