"""Application configuration, loaded from environment / `.env` via pydantic-settings.

See `backend/.env.example` for the full list of variables and their descriptions.
"""

from __future__ import annotations

from functools import lru_cache
from typing import List

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    DATABASE_URL: str
    DATABASE_URL_UNPOOLED: str | None = None
    JWT_SECRET_KEY: str
    ALLOWED_ORIGINS: List[str] = ["http://localhost:5173"]
    VITE_API_BASE_URL: str = "http://localhost:8000"
    WEBSOCKET_PING_INTERVAL: int = 30
    ENVIRONMENT: str = "development"

    @field_validator("ALLOWED_ORIGINS", mode="before")
    @classmethod
    def _split_origins(cls, v: str | List[str]) -> List[str]:
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(",") if origin.strip()]
        return list(v)

    @property
    def database_url_asyncpg(self) -> str:
        """Return a connection string using the `asyncpg` driver for SQLAlchemy.

        NeonDB URLs arrive as `postgresql://...`; SQLAlchemy needs
        `postgresql+asyncpg://...` for the async engine.
        """
        url = self.DATABASE_URL
        if url.startswith("postgresql://"):
            return "postgresql+asyncpg://" + url[len("postgresql://") :]
        if url.startswith("postgresql+psycopg2://"):
            return "postgresql+asyncpg://" + url[len("postgresql+psycopg2://") :]
        return url

    @property
    def is_production(self) -> bool:
        return self.ENVIRONMENT == "production"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Cached settings instance — build once, reuse across the process."""
    return Settings()  # type: ignore[call-arg]
