FROM python:3.14-slim AS builder
WORKDIR /code
COPY --from=ghcr.io/astral-sh/uv:0.13.13 /uv /uvx /bin/

COPY pyproject.toml ./
COPY uv.lock ./
ENV UV_PYTHON_DOWNLOADS=0 UV_NO_DEV=1
RUN uv sync --frozen --no-install-project


FROM python:3.14-slim AS runtime
WORKDIR /code
COPY --from=builder /code/.venv /code/.venv
ENV PATH="/code/.venv/bin:$PATH"
COPY app ./app
COPY data/requisitions.csv ./data/requisitions.csv
COPY data/schema.sql ./data/schema.sql
COPY scripts/seed_db.py ./scripts/seed_db.py

RUN python scripts/seed_db.py
EXPOSE 8000
RUN useradd --create-home appuser && chown -R appuser /code
USER appuser
CMD ["fastapi", "run", "app/main.py", "--port", "8000"]
