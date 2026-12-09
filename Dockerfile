FROM python:3.12-slim

LABEL org.opencontainers.image.source=https://github.com/bchu01/ETL-Data-Pipeline-Project

COPY --from=ghcr.io/astral-sh/uv:0.12.15 /uv /uvx /bin/

WORKDIR /app

COPY pyproject.toml uv.lock ./
RUN uv sync --locked --all-groups --no-install-project

COPY src src
COPY tests tests
COPY data data

CMD ["uv", "run", "--no-sync", "python", "src/main.py"]