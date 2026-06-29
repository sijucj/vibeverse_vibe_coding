---
name: stitch-ui
description: >
  Turn a Google Stitch UI prompt into clean React + Tailwind components, and
  record the prompt + screen spec. Use when building or revising a UI screen.
---

# Skill: Google Stitch → React + Tailwind
# Location: .agents/skills/stitch-ui/SKILL.md
# Purpose: Standardise the prompt-driven UI workflow.

## When to use
Any time a new screen or significant UI change is needed. Start from a Stitch
prompt — never hand-build large UI from scratch when a prompt can generate it.

## Steps

1. Check `memory/stitch-prompts.md` for an existing prompt/spec for this screen.
   Reuse and refine it rather than starting over.

2. If new, draft a Google Stitch prompt describing the screen: purpose, layout,
   key components, states (empty/loading/error), and responsive behaviour.

3. Take the Stitch output and refactor it into the project conventions:
   - One component per file under `frontend/src/components/`.
   - Functional components + hooks; `PascalCase` names, `camelCase` props.
   - Utility-first Tailwind; extract repeated utility groups into subcomponents.
   - Pull design tokens (colors, spacing, fonts) into `tailwind.config.js`.

4. Wire data through `frontend/src/lib/api.ts` against the FastAPI `/api/*`
   endpoints — no scattered `fetch` calls inside components.

5. Record the work in `memory/stitch-prompts.md`:
   - The exact Stitch prompt used.
   - The screen name and resulting component file(s).
   - Any manual deviations from the Stitch output and why.

## Output
- New/updated component files under `frontend/src/components/`.
- An updated entry in `memory/stitch-prompts.md`.

## Notes
- Do not paste raw Stitch markup into the app — always refactor into components.
- Keep accessibility (labels, roles, focus states) in the final Tailwind markup.
