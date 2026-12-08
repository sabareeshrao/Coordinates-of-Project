#!/usr/bin/env sh
set -eu
uv sync --group dev
uv run python -m compileall -q .
uv run pytest -q
