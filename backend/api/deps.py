"""Shared FastAPI dependencies."""

from __future__ import annotations

from collections.abc import AsyncGenerator
from typing import Annotated

from fastapi import Depends
from jwt import decode, encode
from sqlalchemy.ext.asyncio import AsyncSession

from backend.config import Settings, get_settings
from backend.db.session import get_db
from backend.services.chat import ChatService

# Re-export the DB dependency so route modules only import from `deps`.
DB = Annotated[AsyncSession, Depends(get_db)]
SettingsDep = Annotated[Settings, Depends(get_settings)]


async def get_chat_service(db: DB) -> AsyncGenerator[ChatService, None]:
    yield ChatService(db)


ChatServiceDep = Annotated[ChatService, Depends(get_chat_service)]


def create_access_token(subject: str, settings: SettingsDep) -> str:
    """Sign a HS256 JWT. Used by tests and by the login endpoint (when added)."""
    return encode({"sub": subject}, settings.JWT_SECRET_KEY, algorithm="HS256")


def verify_access_token(token: str, settings: SettingsDep) -> str:
    """Decode a HS256 JWT and return the subject. Raises on invalid tokens."""
    payload = decode(token, settings.JWT_SECRET_KEY, algorithms=["HS256"])
    subject = payload.get("sub")
    if not subject:
        raise ValueError("missing 'sub' claim")
    return str(subject)
