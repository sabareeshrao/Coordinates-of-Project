"""Explicitly opt into a real provider-backed, guarded Chinook query."""
import argparse
import json
import logging

from agent_graph import build_agent_graph, summarize_result
from draft_run import configured_db
from model_client import OpenAIDraftModel, configure_provider_environment


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question")
    parser.add_argument("--run", action="store_true", help="Opt in to provider calls and guarded read-only execution")
    args = parser.parse_args()
    if not args.run:
        parser.error("Pass --run to opt in to the provider and guarded execution.")
    if not configure_provider_environment():
        raise SystemExit("OPENAI_API_KEY is not configured; no provider call made.")
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    graph = build_agent_graph(OpenAIDraftModel(), configured_db())
    state = graph.invoke({"question": args.question})
    print(json.dumps(summarize_result(state), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
