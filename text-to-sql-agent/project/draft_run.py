"""Opt-in CLI for structured drafting; never runs model SQL."""

import argparse
import json
import logging
import os
from pathlib import Path

from db import ROOT
from draft_graph import build_draft_graph
from model_client import OpenAIDraftModel, configure_provider_environment


def configured_db() -> Path:
    raw = Path(os.environ.get("CHINOOK_DB", "data/chinook.db"))
    return raw if raw.is_absolute() else ROOT / raw


def summarize_draft(state: dict) -> dict:
    """Show scope and draft status without echoing sample rows or entire prompts."""
    return {key: state.get(key) for key in (
        "status", "model_selected_tables", "glossary_required_tables", "added_join_tables",
        "selected_tables", "date_context", "sql", "reasoning", "needs_clarification",
        "clarifying_question", "attempts", "sql_validated", "result", "error",
    )}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question")
    parser.add_argument("--run", action="store_true", help="Explicitly send the question and approved context to OpenAI")
    args = parser.parse_args()
    if not args.run:
        parser.error("Pass --run to opt in to live provider calls; no SQL is executed.")
    if not configure_provider_environment():
        raise SystemExit("OPENAI_API_KEY is not configured; no provider call made.")
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    graph = build_draft_graph(OpenAIDraftModel(), configured_db())
    state = graph.invoke({"question": args.question})
    print(json.dumps(summarize_draft(state), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
