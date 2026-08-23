FROM python:3.12-slim

ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy PYTHONDONTWRITEBYTECODE=1
RUN pip install --no-cache-dir uv
WORKDIR /workspace
COPY pyproject.toml README.md ./
COPY src ./src
RUN uv pip install --system --no-cache .
USER 1000:1000
