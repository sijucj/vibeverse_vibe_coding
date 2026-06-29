"""Pydantic v2 schemas for the chat feature.

AGENTS.md "Coding Conventions": always return Pydantic response models,
never raw ORM objects. `ChatMessageResponse` uses `model_config` with
`from_attributes = True` so it can be built straight from an ORM instance.
"""

from __future__ import annotations

from datetime import datetime
from typing import Annotated
from uuid import uuid4

from pydantic import BaseModel, Field, field_validator

_AUTHOR_MAX = 120
_CONTENT_MAX = 5000


class ChatMessageCreate(BaseModel):
    author: Annotated[str, Field(min_length=1, max=_AUTHOR_MAX)]
    content: Annotated[str, Field(min_length=1, max=_CONTENT_MAX)]

    @field_validator("author", "content")
    @classmethod
    def _strip(cls, v: str) -> str:
        return v.strip()


class ChatMessageResponse(BaseModel):
    model_config = {"from_attributes": True}

    id: str = Field(default_factory=lambda: str(uuid4()))
    author: str
    content: str
    created_at: datetime
