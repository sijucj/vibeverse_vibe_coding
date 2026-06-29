"""Declarative base for all SQLAlchemy ORM models.

Import every model module *before* running Alembic so the `Base.metadata`
contains the full schema. See `backend/models/__init__.py`.
"""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass
