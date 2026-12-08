FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir uv
COPY pyproject.toml ./
ENV UV_TORCH_BACKEND=cpu
RUN uv sync --no-dev --no-group eval
COPY . .
ENV PATH="/app/.venv/bin:$PATH"
CMD ["uvicorn","api:app","--host","0.0.0.0","--port","8000"]
