---
name: ci-pipeline
description: Overview of the GitHub Actions CI workflow for the project.
metadata:
  type: reference
---

# CI/CD Pipeline (GitHub Actions)

## Jobs

1. **lint**
   - Runs `npm run lint` and `ruff check` for Python.
2. **test-unit**
   - Executes `npm test` (Jest) and `pytest` (backend).
3. **test-e2e**
   - Starts the dev servers, then runs `cypress run`.
4. **build-frontend**
   - `npm run build` → Vite production bundle.
5. **deploy-frontend**
   - Deploys the Vite `dist/` folder to Vercel via the `vercel-action`.
6. **deploy-backend**
   - Pushes Docker image to Railway (or Railway CLI) and triggers a rollout.

## Caching
- Node modules cached via `actions/cache@v4` with `package-lock.json` key.
- Poetry/venv cached similarly.

## Artifacts
- Test reports (`junit.xml`) uploaded for the PR view.
- Coverage (`coverage.xml`) stored as an artifact for the `code-coverage` badge.

## Secrets (stored in repo settings)
- `VITE_PUBLIC_API_URL`
- `RAILWAY_TOKEN`
- `VERCEL_TOKEN`

## How to Apply
- When adding a new test framework, extend the appropriate job.
- If a new language runtime is introduced, add a fresh job to install it.

**Related Memory:** [[known-issues]] – notes CI cache slowness; see the work‑around in this file.

---