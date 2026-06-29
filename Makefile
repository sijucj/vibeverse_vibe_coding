.PHONY: dev-backend dev-frontend test-backend test-frontend lint-backend lint-frontend migrate-up migrate-down migrate-revision

# ---------------------------------------------------------------------------
# Dev servers
# ---------------------------------------------------------------------------
dev-backend:
	cd backend && uvicorn backend.main:app --reload --port 8000

dev-frontend:
	cd frontend && npm run dev

# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------
test-backend:
	cd backend && pytest

test-frontend:
	cd frontend && npm test

test-all: test-backend test-frontend

# ---------------------------------------------------------------------------
# Lint / format
# ---------------------------------------------------------------------------
lint-backend:
	cd backend && ruff check . && ruff format --check .

lint-frontend:
	cd frontend && npm run lint

lint-all: lint-backend lint-frontend

# ---------------------------------------------------------------------------
# Migrations — REVIEW the generated file before `migrate-up`!
# ---------------------------------------------------------------------------
migrate-revision:
	cd backend && alembic revision --autogenerate -m "$(msg)"

migrate-up:
	cd backend && alembic upgrade head

migrate-down:
	cd backend && alembic downgrade -1
