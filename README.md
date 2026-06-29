# Vibe

Real-time analytics dashboard. React + Tailwind frontend, FastAPI + SQLAlchemy
async backend, NeonDB (serverless Postgres) for storage.

## Layout

```
frontend/   React 19 + Vite 8 + Tailwind v4 + TypeScript
backend/    FastAPI + SQLAlchemy (async) + Alembic
memory/     Architecture decisions, stitch prompts, env setup, CI, ...

## Quick start

```bash
# 1. Backend
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env                  # fill in real values
uvicorn backend.main:app --reload --port 8000

# 2. Frontend (separate shell)
cd frontend
npm install
npm run dev                           # http://localhost:5173

# 3. Database (when you change a model)
cd backend
alembic revision --autogenerate -m "describe change"
alembic upgrade head                  # REVIEW the file first
```

## Conventions

- Every schema change goes through Alembic — never edit NeonDB by hand.
- Always return Pydantic response models, never raw SQLAlchemy objects.
- Never run a sync DB call inside an `async def` route.
- Start UI work from the relevant Google Stitch prompt in `memory/stitch-prompts.md`.

See `AGENTS.md` for the full brief and the "What NOT to Do" anti-patterns.
