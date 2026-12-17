"""CI-only loopback fixture server; never use as the production application."""
import os
from pathlib import Path
import runpy
import sys

if os.environ.get("COORDINATE_QA_ONLY") != "1" or not os.environ.get("ANALYTICS_API_KEY"):
    raise SystemExit("Explicit CI-only fixture opt-in and ephemeral API key required.")
root = Path(__file__).resolve().parent / "project"
sys.path.insert(0, str(root))
import uvicorn
from api import create_app

# Existing integration fixture supplies only known authored Q23 SQL.
# The original guardrails, actual DB, presenter, chart and HTTP API remain active.
fixture = runpy.run_path(str(root / "tests/test_presentation_api.py"))
uvicorn.run(create_app(fixture["demo_service"]()), host="127.0.0.1", port=18765, log_level="warning")
