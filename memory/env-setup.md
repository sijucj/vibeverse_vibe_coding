---
name: env-setup
description: Environment variables, dev‑setup steps, and secrets placeholders.
metadata:
  type: reference
---

# Environment Setup

## Required Variables
| Variable | Description | Example |
|---|---|---|
| `DATABASE_URL` | PostgreSQL connection string (NeonDB) | `postgresql://user:pass@<host>/<db>` |
| `NEXT_PUBLIC_API` | URL of the FastAPI backend for the frontend | `https://api.vibe.dev` |
| `VITE_APP_NAME` | Front‑end app name used in meta tags | `Vibe` |
| `WEBSOCKET_PING_INTERVAL` | Seconds between client‑side ping frames (default 30) | `30` |
| `JWT_SECRET_KEY` | Secret for signing JWTs (keep secret) | `***` |

## Local Development Steps
1. Copy the template file:
   ```bash
   cp .env.example .env
   ```
2. Fill in the values above.
3. Install dependencies:
   ```bash
   pnpm install          # Node/TS packages
   pip install -r backend/requirements.txt
   ```
4. Start the app:
   ```bash
   pnpm dev              # Frontend (Vite)
   uvicorn backend.main:app --reload   # Backend (FastAPI)
   ```

## Secrets Placeholder
- Never commit real secrets. Use `.env.example` to list the variable names.
- For CI/CD, store values in GitHub Secrets with the same keys.

---