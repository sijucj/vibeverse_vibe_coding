"""Top-level API router. Mounted at `/api` in `backend/main.py`."""

from fastapi import APIRouter

from backend.api.routes.chat import router as chat_router
from backend.api.routes.health import router as health_router

api_router = APIRouter(prefix="/api")
api_router.include_router(health_router)
api_router.include_router(chat_router)
