# Starting a Session

Paste this at the top of any new AI chat, or let your tool run it via
`.agents/skills/session-init/SKILL.md`.

## Step 1 — Read project context
Read `AGENTS.md` for the full project brief (stack, architecture, conventions).

## Step 2 — Read long-term memory
Read `memory/architecture-decisions.md` for key design choices.
Read `memory/known-issues.md` for current bugs and workarounds.
Skim `memory/stitch-prompts.md` if you are touching UI.

## Step 3 — Check active work
List files in `tasks/active/` and read each one.
Focus on tasks with status `in-progress` or `blocked`.

## Step 4 — Orient via git
Run: `git log --oneline -5`
Run: `git status`

## Step 5 — Start the stack
```bash
# Backend (FastAPI + Uvicorn)
cd backend
uvicorn main:app --reload

# Frontend (React + Vite + Tailwind)
cd frontend
npm run dev
```

## Step 6 — Database & migrations (when schema changes)
```bash
cd backend
alembic revision --autogenerate -m "describe change"   # then REVIEW the script
alembic upgrade head
```
Use `DATABASE_URL_UNPOOLED` for migrations against NeonDB if defined.

## Conventions reminder
- Schema changes go through Alembic only — never edit NeonDB by hand.
- Return Pydantic response models, never raw SQLAlchemy objects.
- Never store secrets/tokens in the browser or in markdown — use `.env`.
- Start UI work from the relevant Google Stitch prompt in `memory/stitch-prompts.md`.
- Run `pytest` (backend) and lint before marking any task done.

## Stuck?
1. Check `memory/architecture-decisions.md` first.
2. Check `memory/known-issues.md` for known bugs.
3. Document new findings in `memory/` before asking for help.
