---
name: backlog
description: High-level backlog of future work items.
metadata:
  type: reference
---

# Project Backlog

The backlog is the single source of truth for upcoming work. When a new idea is conceived, add a short line here; later a developer can run the **create-task** skill to turn it into a full task file.

## Items (most important → least)

- **Implement real-time chat widget** – Use WebSockets and a shared Zustand store.
- **Add dark-mode toggle** – Theme switching via Tailwind `dark:` utilities and a context provider.
- **Migrate backend to FastAPI async routers** – Refactor current sync endpoints for better concurrency.
- **Improve CI caching** – Cache `node_modules` and Poetry virtualenv across GitHub Actions runs.
- **Write comprehensive end-to-end tests** – Cypress flows for the dashboard, auth, and heat‑map widget.
- **Document UI component library** – Auto‑generate a Storybook site for `packages/ui`.
- **Integrate Sentry error tracking** – Capture both frontend and backend exceptions.

*When a backlog item is ready to be tackled, run:*

```
! ./.agents/skills/create-task/SKILL.md "<title>"
```

*End of backlog.md*