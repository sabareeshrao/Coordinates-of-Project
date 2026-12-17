"""Opt-in provider correction of a seeded bad draft, not a model accuracy benchmark."""
import argparse
import json

from agent_graph import build_agent_graph, summarize_result
from draft_run import configured_db
from model_client import OpenAIDraftModel, configure_provider_environment


class SeededCorrectionModel:
    """Real provider receives a deliberately seeded, not model-generated, first error."""
    def __init__(self, provider):
        self.provider = provider
        self.calls = 0

    def select(self, messages):
        # Keep the probe's scope deterministic to isolate real model correction.
        return {"tables": ["Track"], "reasoning": "Seeded correction probe scope."}

    def generate(self, messages):
        self.calls += 1
        if self.calls == 1:
            return {"sql": "SELECT COUNT(TrakId) FROM Track",
                    "reasoning": "Deliberately seeded misspelled column.",
                    "needs_clarification": False, "clarifying_question": None}
        return self.provider.generate(messages)


def probe() -> dict:
    if not configure_provider_environment():
        return {"status": "blocked", "provider_attempts": 0,
                "reason": "OPENAI_API_KEY absent; no provider call made."}
    model = SeededCorrectionModel(OpenAIDraftModel())
    state = build_agent_graph(model, configured_db()).invoke({"question": "How many tracks are in the catalog?"})
    return {"mode": "seeded_bad_draft_then_real_correction", "provider_attempts": max(0, model.calls - 1),
            **summarize_result(state)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true", help="Opt in to real provider correction and guarded execution")
    if not parser.parse_args().run:
        parser.error("Pass --run to opt in.")
    print(json.dumps(probe(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
