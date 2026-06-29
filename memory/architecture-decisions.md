---
name: architecture-decisions
description: Rationale for major architectural choices (stack, patterns, tooling).
metadata:
  type: reference
---

# Architecture Decisions

## 1. Monorepo Layout
- **Why:** Simplifies cross‑package imports and keeps CI configuration central.
- **How to apply:** All shared code lives under `packages/`; each app (frontend, backend) lives in `apps/`.

## 2. FastAPI Backend (Python) + SQLAlchemy ORM
- **Why:** Async‑first framework with excellent type‑hints via Pydantic; SQLAlchemy gives fine‑grained DB control.
- **How to apply:** Define request/response schemas in `backend/schemas/*.py`; use async sessions from `sqlalchemy.ext.asyncio`.

## 3. React + Vite Frontend
- **Why:** Hot‑module reloading, fast builds, and seamless TypeScript support.
- **How to apply:** All UI components live in `packages/ui/`; entry point is `apps/web/src/main.tsx`.

## 4. PNPM Workspace
- **Why:** Deterministic dependency graph, fast install, and built‑in workspace scripts.
- **How to apply:** Run `pnpm -w add <pkg>` for root dependencies; `pnpm -F <package> add <pkg>` for a specific workspace.

## 5. Alembic for Migrations
- **Why:** Keeps migrations in Python, works well with async SQLAlchemy engines.
- **How to apply:** `alembic revision --autogenerate -m "desc"` then `alembic upgrade head`.

---