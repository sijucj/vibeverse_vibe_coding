---
name: task-004-dark-mode
description: Add a dark-mode toggle with Tailwind `dark:` utilities.
metadata:
  type: project
  status: pending
  created: 2026-06-26
  priority: medium
---

# Dark-Mode Toggle

## Goal
Enable users to switch between light and dark themes, persisting the preference across sessions.

## Acceptance Criteria
- [ ] Add a `ThemeProvider` context using React Context.
- [ ] Store the user’s choice in `localStorage` and hydrate on app start.
- [ ] Update `tailwind.config.cjs` to enable `darkMode: 'class'`.
- [ ] Provide a UI toggle button in the header component.
- [ ] Write unit tests for the provider and toggle component.

## Related Files
- `packages/ui/src/context/ThemeProvider.tsx`
- `packages/ui/src/components/Header.tsx`

## Notes
- Follow the **UI Guidelines** in `memory/ui-guidelines.md`.
- Ensure the dark-mode class is applied to the `<html>` element, not `<body>`.

---