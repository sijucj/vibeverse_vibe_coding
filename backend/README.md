# Vibe — Backend

FastAPI + SQLAlchemy (async) + Alembic + NeonDB backend for the Vibe real-time
analytics dashboard.

## Python

Requires Python 3.11+. Use a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate        # fish: source .venv/bin/activate.fish
pip install -e ".[dev]"
```

## Run (dev)

```bash
cp .env.example .env             # fill in real values
uvicorn backend.main:app --reload --port 8000
```

API: http://localhost:8000  
OpenAPI docs: http://localhost:8000/docs  
Health: http://localhost:8000/api/health

## Database / migrations

```bash
# After changing a model in backend/models/:
alembic revision --autogenerate -m "describe your change"
# ALWAYS review the generated file before applying:
alembic upgrade head
```

Rules (see `AGENTS.md` "What NOT to Do"):
- **Never** edit NeonDB by hand.
- **Never** call `Base.metadata.create_all()` outside tests.
- **Never** autogenerate a migration and apply it unread.

NeonDB needs an unpooled connection for migrations — set `DATABASE_URL_UNPOOLED`
if your Alembic runs against Neon.

## Tests

```bash
pytest
# With a real DB (defaults to DATABASE_URL from env):
pytest backend/tests
```

`backend/tests/conftest.py` truncates tables between tests. Point `DATABASE_URL`
at a disposable test database — never run the suite against production.

## Lint / format

```bash
ruff check .                     # lint
ruff format --check .           # format check
ruff check --fix . ruff format . # auto-fix
```

## WebSocket endpoint

`ws://localhost:8000/ws/chat?token=<jwt>` — JWT is required. Broadcasting rules
and heartbeat interval are defined in `memory/real-time-communication.md`.
