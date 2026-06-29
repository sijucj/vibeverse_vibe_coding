# AGENTS.md — Project Brief

> Single source of truth for this project. Every AI tool and every new developer
> reads this file first. CLAUDE.md, Cursor, Copilot, and VS Code all delegate here.

## Project Overview
<!-- One paragraph: what this project does and why it exists. -->
A full-stack web application with a React + Tailwind CSS frontend and a
Python FastAPI backend, backed by a serverless Postgres database on Neon.
UI screens are designed via Google Stitch prompts and translated into
React + Tailwind components.

## Tech Stack
- **Frontend:** React 18 + Vite, Tailwind CSS, TypeScript
- **Backend:** FastAPI (Python 3.11), served by Uvicorn (ASGI)
- **Database:** NeonDB (serverless Postgres), accessed via SQLAlchemy 2.x ORM
- **Migrations:** Alembic (script-based, autogenerate + manual review)
- **UI Design:** Google Stitch — prompt-driven UI generation → React/Tailwind
- **Validation:** Pydantic v2 (request/response schemas)

## Architecture
```
React + Tailwind (Vite)  ──HTTP/JSON──►  FastAPI (Uvicorn)  ──SQLAlchemy──►  NeonDB (Postgres)
        ▲                                       │
   Google Stitch                           Alembic migrations
   (UI prompts → JSX)                      (schema versioning)
```
- Frontend calls the backend over REST (`/api/*`) and renders JSON responses.
- FastAPI defines routes, Pydantic schemas, and SQLAlchemy models.
- SQLAlchemy talks to NeonDB over a pooled connection string (`DATABASE_URL`).
- Alembic owns all schema changes — the database is never edited by hand.
- Google Stitch produces UI mockups/markup that are refined into Tailwind components.

## Coding Conventions
- **Python:** PEP 8, `snake_case` for functions/vars, `PascalCase` for classes.
  Format with `ruff`/`black`; type-hint all public functions; Pydantic for I/O.
- **React/TS:** `PascalCase` components, `camelCase` props/vars, functional
  components + hooks only. One component per file under `frontend/src/components/`.
- **Tailwind:** utility-first; extract repeated utility groups into components,
  not `@apply` soup. Keep design tokens in `tailwind.config.js`.
- **API:** versioned, resource-oriented routes (`/api/users`, `/api/items/{id}`).
  Always return Pydantic response models, never raw ORM objects.
- **DB:** every schema change = a reviewed Alembic migration. Never `create_all`
  in production code paths.

## Key File Locations
- Backend entry:       `backend/main.py` (FastAPI app + Uvicorn target)
- API routes:          `backend/app/api/routes/`
- SQLAlchemy models:   `backend/app/models/`
- Pydantic schemas:    `backend/app/schemas/`
- DB session/engine:   `backend/app/db/session.py`
- Alembic config:      `backend/alembic.ini`, migrations in `backend/alembic/versions/`
- Frontend entry:      `frontend/src/main.tsx`
- React components:    `frontend/src/components/`
- API client:          `frontend/src/lib/api.ts`
- Tailwind config:     `frontend/tailwind.config.js`
- Stitch prompts:      `memory/stitch-prompts.md` (prompt history + screen specs)

## What NOT to Do
<!-- Anti-patterns first — this is the most valuable section. -->
- **Never** edit the NeonDB schema by hand or call `Base.metadata.create_all()`
  outside tests — all schema changes go through Alembic migrations.
- **Never** commit a `.env`, `DATABASE_URL`, or Neon connection string. Use
  `.env` + `.gitignore`; document variable *names* only in `memory/env-setup.md`.
- **Never** run a blocking/synchronous DB call inside an `async def` route without
  a thread pool or async session — it blocks the Uvicorn event loop.
- **Never** return SQLAlchemy model instances directly from FastAPI — map to a
  Pydantic response schema.
- **Never** autogenerate an Alembic migration and apply it unread — always review
  the generated `upgrade()`/`downgrade()` for dropped columns/data loss.
- **Never** hand-write large UI from scratch when a Stitch prompt exists — start
  from the Stitch output, then refactor into Tailwind components.
- **Never** store secrets or tokens in the React bundle / `localStorage`.

## External Dependencies
- **NeonDB** — serverless Postgres. Requires `DATABASE_URL` (pooled) and optionally
  `DATABASE_URL_UNPOOLED` for migrations. See `memory/env-setup.md`.
- **Google Stitch** — UI design generation from prompts. Prompts and resulting
  screen specs are tracked in `memory/stitch-prompts.md`.
- Environment variables (names only): `DATABASE_URL`, `DATABASE_URL_UNPOOLED`,
  `VITE_API_BASE_URL`, `ENVIRONMENT`. Full list in `memory/env-setup.md`.

## Current Focus
<!-- Update every sprint — stale focus is worse than no focus. -->
- Scaffolding the FastAPI + SQLAlchemy + Alembic backend skeleton.
- Wiring the React + Tailwind frontend to the `/api` layer.
- Establishing the Google Stitch → Tailwind component workflow.

---
_See `ONBOARDING.md` to start a session, `tasks/active/` for current work, and
`memory/` for decisions, gotchas, glossary, and environment setup._
