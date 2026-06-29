---
name: create-task
description: >
  Scaffold a new, well-formed task file under tasks/active/. Use when the user
  wants to start tracking a new piece of work.
---

# Skill: Create Task
# Location: .agents/skills/create-task/SKILL.md
# Purpose: Scaffold a new task file with the standard template.

## Steps

1. Determine the next task number: inspect `tasks/active/` and `tasks/done/`,
   find the highest `task-{NNN}` and add 1. Zero-pad to 3 digits.

2. Create a short, actionable slug from the title
   (e.g. "Fix Neon pool timeout on /api/items 500" → `neon-pool-timeout`).

3. Write the file `tasks/active/task-{NNN}-{slug}.md` using the template below.

4. Confirm the created path and a one-line summary back to the user.

## Task File Template

```markdown
## Task: {Short Title}

**Status:**    in-progress
**Owner:**     {name}
**Priority:**  high | medium | low
**Branch:**    feature/{slug}

### Context
Why does this task exist? What problem does it solve? Link relevant files,
Stitch prompts, or prior architecture decisions in memory/.

### Acceptance Criteria
- [ ] Clear, testable condition 1
- [ ] Clear, testable condition 2

### Steps
- [ ] First step
- [ ] Next step

### Notes & Gotchas
Edge cases, decisions made mid-task, things that bit you.

### References
PRs, issues, ADRs in memory/, Stitch screen specs.
```

## Notes
- Task titles must be actionable. "Fix auth" is useless; name the symptom and route.
- For UI tasks, reference the relevant Stitch prompt in `memory/stitch-prompts.md`.
