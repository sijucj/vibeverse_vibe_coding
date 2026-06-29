"""Async SQLAlchemy engine + session factory.

AGENTS.md "What NOT to Do" #4: never run a blocking / synchronous DB call
inside an `async def` route. We use `create_async_engine` + `AsyncSession`
everywhere, so all DB operations are awaited.
"""

from __future__ import annotations

from collections.abc import AsyncGenerator
from typing import Any

from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from backend.config import get_settings


def _build_engine(url: str, **kwargs: Any) -> AsyncEngine:
    """Create an async engine. Pooling is disabled for test runs."""
    return create_async_engine(url, echo=False, **kwargs)


def get_engine() -> AsyncEngine:
    settings = get_settings()
    return _build_engine(settings.database_url_asyncpg)


engine = get_engine()
async_session_factory: async_sessionmaker[AsyncSession] = async_sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """FastAPI dependency that yields a transactional async session.

    The session is committed on success and rolled back on error, so route
    handlers don't have to manage the transaction themselves.
    """
    async with async_session_factory() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()
