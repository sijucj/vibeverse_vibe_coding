"""Alembic environment — owns all schema changes (AGENTS.md "What NOT to Do").

AGENTS.md #6: never autogenerate a migration and apply it unread. Use
`alembic revision --autogenerate -m "desc"`, then REVIEW the generated
upgrade()/downgrade() before running `alembic upgrade head`.
"""

from __future__ import annotations

import asyncio
from logging.config import fileConfig

from alembic import context
from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import create_async_engine

from backend.config import get_settings
from backend.db.base import Base

# Alembic Config object for the current .ini file.
config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Metadata used by `--autogenerate` to diff model state against the DB.
target_metadata = Base.metadata

# Import every model so its table is attached to `Base.metadata`.
import backend.models  # noqa: F401, E402, I001


def get_url() -> str:
    """Use the unpooled URL if provided (NeonDB migrations)."""
    settings = get_settings()
    return settings.DATABASE_URL_UNPOOLED or settings.database_url_asyncpg


def run_migrations_offline() -> None:
    """Generate SQL script for offline use (CI / review)."""
    context.configure(url=get_url(), target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()


async def run_migrations_online() -> None:
    """Apply migrations via an async engine."""
    connectable = create_async_engine(get_url(), poolclass=pool.NullPool)
    async with connectable.connect() as connection:
        await connection.run_sync(do_migrations)
    await connectable.dispose()


def do_migrations(connection: Connection) -> None:
    context.configure(connection=connection, target_metadata=target_metadata)
    with context.begin_transaction():
        context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    asyncio.run(run_migrations_online())
