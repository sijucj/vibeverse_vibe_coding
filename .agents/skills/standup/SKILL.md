---
name: standup
description: >
  Produce a complete daily standup briefing by reading tasks, memory, and git
  log. No manual input needed.
---

# Agent: Daily Standup Briefing
# Location: .agents/skills/standup/SKILL.md
# Purpose: Produce a standup briefing from tasks, memory, and git.

## Inputs (read automatically)
- `tasks/active/*.md`       — all active task files
- `memory/known-issues.md`  — current bugs
- `git log --oneline -10`   — recent commits
- `git status`              — uncommitted changes

## Steps

1. Read all files in `tasks/active/`.
   For each task, extract: title, owner, status, next step, blockers.

2. Read `memory/known-issues.md`.
   Note any issues relevant to active tasks.

3. Run `git log --oneline -10` and `git status`.
   Map recent commits to active tasks where possible.

4. Produce the standup output (format below).

## Output Format

### Yesterday
- [task slug] What was completed (inferred from git log)

### Today
- [task slug] Next step from the task file

### Blockers
- [task slug] Blocker description (from task Notes section)
- NONE if no blockers

### Watch Out
- Known issues relevant to today's work

## Notes
- Keep each line to one sentence.
- If a commit does not map to a task, list it under Yesterday as misc.
- Flag any task that has been in `active/` for more than 2 weeks.
