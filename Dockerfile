FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

ENV PATH="/root/.local/bin/:$PATH"

WORKDIR /app

COPY pyproject.toml pyproject.toml 
RUN uv sync

COPY . .

CMD ["uv", "run", "src/main.py"]