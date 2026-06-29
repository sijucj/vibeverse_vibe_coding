---
name: code-review
description: >
  Review changes before merge against this project's conventions for
  FastAPI, SQLAlchemy, Alembic, React + Tailwind, and security. Use before
  opening or approving a pull request.
---

# Agent: Pre-Merge Code Review
# Location: .agents/skills/code-review/SKILL.md
# Purpose: Catch convention and safety violations before merge.

## Inputs
- `git diff` against the base branch (or the staged diff).
- `AGENTS.md` "Coding Conventions" and "What NOT to Do" sections.

## Review Checklist

### Backend (FastAPI / SQLAlchemy / Pydantic)
- [ ] Routes return Pydantic response models, not raw ORM objects.
- [ ] Routes are versioned/resource-oriented (`/api/...`).
- [ ] No blocking/synchronous DB calls inside `async def` without a thread pool
      or async session (would block the Uvicorn event loop).
- [ ] Public functions are type-hinted; formatted with ruff/black.
- [ ] No secrets, `DATABASE_URL`, or Neon strings committed.

### Database / Migrations (Alembic + NeonDB)
- [ ] Every schema change has a matching Alembic migration.
- [ ] No `Base.metadata.create_all()` in production code paths.
- [ ] Migration `upgrade()`/`downgrade()` reviewed for dropped columns or
      data loss; autogenerate output was read, not blindly applied.

### Frontend (React + Tailwind + TS)
- [ ] Functional components + hooks only; one component per file.
- [ ] `PascalCase` components, `camelCase` props/vars.
- [ ] Utility-first Tailwind; repeated utilities extracted into components.
- [ ] No tokens/secrets in `localStorage` or the bundle.
- [ ] API calls go through `frontend/src/lib/api.ts`, not scattered fetches.

### UI from Google Stitch
- [ ] UI derived from the relevant Stitch prompt was refactored into Tailwind
      components rather than pasted as raw markup.

## Output
A categorised list of findings: Blocking, Should-fix, Nit. Reference file +
line for each. End with an explicit APPROVE or REQUEST-CHANGES.
