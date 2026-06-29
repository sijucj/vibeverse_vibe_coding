---
name: known-issues
description: List of current bugs, limitations, and work‑arounds.
metadata:
  type: reference
---

# Known Issues

1. **CORS errors on local dev** – The backend restricts origins to `*.vercel.app`.
   - *Work‑around:* Add `http://localhost:5173` to `ALLOWED_ORIGINS` in `.env`.

2. **Tailwind JIT builds slow on CI** – Large `purge` list causes long scans.
   - *Work‑around:* Limit purge to `src/**/*.tsx` in `tailwind.config.cjs`.

3. **Realtime chat loses messages after page refresh** – No persistence layer yet.
   - *Work‑around:* Store messages in `localStorage` until the backend socket is ready.

4. **GitHub Actions cache misses on dependency updates** – Cache key only uses `package-lock.json`.
   - *Work‑around:* Include `pnpm-lock.yaml` and `pyproject.toml` in the cache key.

---