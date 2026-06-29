"""Shared pytest fixtures.

Tests run with `asyncio_mode = auto` (see `backend/pyproject.toml`). Point
`DATABASE_URL` at a disposable database — the suite truncates tables between
tests but must never touch production.
"""

from __future__ import annotations

from collections.abc import AsyncGenerator
from typing import Any

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from backend.config import Settings
from backend.db.base import Base
from backend.db.session import engine as app_engine
from backend.main import create_app


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"


@pytest.fixture
def test_settings(tmp_path: Any, monkeypatch: pytest.MonkeyPatch) -> Settings:
    """Settings pointed at a throwaway SQLite-compatible async DB.

    For real runs, set `DATABASE_URL` to a real Postgres test DB. For a
    smoke test of the app boot without a DB, this fallback is sufficient
    because only the health endpoint is exercised without a live DB.
    """
    dsn = "sqlite+aiosqlite:///:memory:"
    monkeypatch.setenv("DATABASE_URL", dsn)
    monkeypatch.setenv("JWT_SECRET_KEY", "test-secret-key-for-test-suite")
    monkeypatch.setenv("ALLOWLED_ORIGINS", "http://testserver,http://localhost:5173")
    monkeypatch.setenv("ENVIRONMENT", "test")
    return Settings.model_validate({})


@pytest_asyncio.fixture
async def test_engine(test_settings: Settings) -> AsyncGenerator[AsyncEngine, None]:
    engine = create_async_engine(test_settings.database_url_asyncpg, echo=False)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield engine
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await engine.dispose()


@pytest_asyncio.fixture
async def db(test_engine: AsyncEngine) -> AsyncGenerator[AsyncSession, None]:
    session_factory = async_sessionmaker(test_engine, class_=AsyncSession, expire_on_commit=False)
    async with session_factory() as session:
        yield session
        await session.rollback()


@pytest_asyncio.fixture
async def client(test_engine: AsyncEngine) -> AsyncGenerator[AsyncClient, None]:
    """Test client wired to a real HTTP transport. With FastAPI>=0.110 you can
    also use `ASGITransport(app=create_app())` directly."""
    transport = ASGITransport(app=create_app())
    async with AsyncClient(transport=transport, base_url="http://testserver") as c:
        yield c


@pytest.fixture
def sample_message_payload() -> dict[str, str]:
    return {"author": "tester", "content": "hello from pytest"}
