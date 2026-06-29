---
name: wrap-up
description: >
  Update task files and memory before ending a coding session, so context is
  never lost. Use at the end of every AI session on this project.
---

# Skill: Session Wrap-Up
# Location: .agents/skills/wrap-up/SKILL.md
# Purpose: Persist everything learned this session back into the repo.

## Steps

1. For each task touched this session, open its file in `tasks/active/`:
   - Update `Status` (in-progress | blocked | review | done).
   - Tick completed items under `### Steps` and add the next step.
   - Record any decision or edge case under `### Notes & Gotchas`.

2. If a task is now `done`, move its file to `tasks/done/` (never delete it).

3. If a design decision was made, append a date-stamped entry to
   `memory/architecture-decisions.md` (context, options, decision, consequences).

4. If a new bug or workaround surfaced, append a date-stamped entry to
   `memory/known-issues.md`.

5. If a new Google Stitch prompt was used, record the prompt + resulting screen
   spec in `memory/stitch-prompts.md`.

6. Run the checks before declaring work done:
   - Backend: `cd backend && pytest`
   - Frontend: `cd frontend && npm run lint && npm run build`
   - Schema changes: confirm a reviewed Alembic migration exists.

## Output
A short summary of: task files updated, memory entries added, and any
follow-up items left for next session.

## Notes
- Never leave a session with undocumented decisions — that defeats the system.
- Do not commit secrets or `.env` files.
