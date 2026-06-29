---
name: session-init
description: >
  Load all project context at the start of every coding session.
  Use when starting a new AI session on this project. Every tool
  thin-wrapper points here.
---

# Skill: Session Initialisation
# Location: .agents/skills/session-init/SKILL.md
# Purpose: Load all project context at the start of every coding session.

## Steps

1. Read `AGENTS.md`.
   Internalize the stack (React+Tailwind / FastAPI+Uvicorn / NeonDB+SQLAlchemy /
   Alembic / Google Stitch), architecture, coding conventions, key file
   locations, and the "What NOT to Do" section.

2. Read `memory/architecture-decisions.md`.
   Understand why things are built the way they are. Never suggest reversing a
   decision without knowing its context.

3. Read `memory/known-issues.md`.
   Know the current bugs and active workarounds before touching code.

4. If the task touches UI, skim `memory/stitch-prompts.md` for the relevant
   Google Stitch prompt and screen spec.

5. List and read all files in `tasks/active/`.
   Know what is in progress, who owns it, and the next step.

6. Run: `git log --oneline -5`
   Orient to what has changed recently.

## Output
Print a brief session summary:
- Project: one-line description
- Active tasks: name, owner, status, next action
- Blockers: any task marked blocked
- Recent commits: last 5 with one-line summary
- Watch out: top 3 items from the "What NOT to Do" section

## Notes
- This skill should complete in under 30 seconds.
- Do not ask clarifying questions during init — just execute.
- If a file is missing, note it in the summary and continue.
