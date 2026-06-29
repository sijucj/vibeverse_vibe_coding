FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install system deps for asyncpg / pyjwt
RUN apt-get update \
    && apt-get install -y --no-install-recommends libpq-dev gcc \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml backend/ /app/backend/ 2>/dev/null || true
# Build backend into its own layer so deps cache unless pyproject changes
COPY backend/ /app/backend/
RUN pip install --no-cache-dir -e "backend"

# Drop build tooling in the same layer
RUN apt-get purge -y gcc \
    && apt-get autoremove -y \
    && rm -rf /var/lib/apt/lists/*

EXPOSE 8000

# Use unpooled DATABASE_URL for migrations in production if provided
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
