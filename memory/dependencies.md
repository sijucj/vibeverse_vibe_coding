---
name: dependencies
description: List of the core libraries used in the project with version constraints.
metadata:
  type: reference
---

# Core Dependencies

## Frontend (`package.json`)
| Package | Version range | Reason |
|---|---|---|
| `react` | ^18.2.0 | UI library |
| `react-dom` | ^18.2.0 | DOM rendering |
| `vite` | ^5.0.0 | Fast dev server |
| `tailwindcss` | ^3.4.0 | Utility‑first styling |
| `zustand` | ^4.5.0 | Simple global state |
| `@headlessui/react` | ^1.7.0 | Accessible UI primitives |
| `typescript` | ^5.4.0 | Static typing |
| `eslint` + plugins | ^9.0.0 | Linting conventions |

## Backend (`pyproject.toml` / `requirements.txt`)
| Package | Version | Reason |
|---|---|---|
| `fastapi` | >=0.110,<0.112 | ASGI framework |
| `uvicorn[standard]` | >=0.30,<0.33 | Server |
| `pydantic` | >=2.7,<2.9 | Data validation |
| `sqlalchemy` | >=2.0,<2.1 | ORM |
| `alembic` | >=1.13,<1.14 | Migrations |
| `psycopg2-binary` | >=2.9,<3.0 | Postgres driver |
| `python-dotenv` | >=1.0,<2.0 | Env handling |

## Dev / CI
- `pytest`, `pytest-asyncio` – backend testing.
- `cypress` – e2e testing.
- `eslint-plugin-react`, `eslint-plugin-typescript` – lint rules.

**Why this file matters:**
Whenever a new library is added, update this list and bump the version range. The `session-init` skill can surface it during pre‑flight checks.

---