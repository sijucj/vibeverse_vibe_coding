"""Alias to the async session factory so chat routes can `async with` their
own transaction per broadcast without creating a circular import through
`backend.api.deps`.

Routes call: `async with async_session_factory() as session: ...`
"""

from backend.db.session import async_session_factory

__all__ = ["async_session_factory"]
