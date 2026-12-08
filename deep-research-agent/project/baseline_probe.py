"""Instrument the preserved baseline without modifying its source.

Run with Python from the separate baseline environment. No evidence is fabricated:
capture exactly the search snippets supplied to its original synthesis function.
"""
import argparse
import importlib.util
import json
import os
import time
from pathlib import Path


def load_baseline():
    path = Path(__file__).resolve().parent / "baseline" / "agent.py"
    spec = importlib.util.spec_from_file_location("original_web_research_agent", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def instrument(module):
    evidence, usage = [], {"input_tokens": 0, "output_tokens": 0, "search_calls": 0, "model_calls": 0, "missing_usage": 0}
    original_search, original_chat = module.TavilySearch, module.ChatOpenAI

    class SearchProbe:
        def __init__(self, *args, **kwargs):
            self.client = original_search(*args, **kwargs)

        def invoke(self, query):
            usage["search_calls"] += 1
            response = self.client.invoke(query)
            results = response.get("results", []) if isinstance(response, dict) else response if isinstance(response, list) else []
            for row in results:
                if isinstance(row, dict) and row.get("url"):
                    evidence.append({"url": str(row["url"]), "title": str(row.get("title", "N/A")), "snippet": str(row.get("content", ""))[:500]})
            return response

    class ChatProbe:
        def __init__(self, *args, **kwargs):
            self.client = original_chat(*args, **kwargs)

        def invoke(self, messages):
            response = self.client.invoke(messages)
            usage["model_calls"] += 1
            record = getattr(response, "usage_metadata", None) or {}
            if not record:
                usage["missing_usage"] += 1
            usage["input_tokens"] += record.get("input_tokens", 0)
            usage["output_tokens"] += record.get("output_tokens", 0)
            return response

    module.TavilySearch, module.ChatOpenAI = SearchProbe, ChatProbe
    return evidence, usage


def measure(question, module=None):
    module = module or load_baseline()
    evidence, usage = instrument(module)
    start = time.perf_counter()
    output = module.build_graph().invoke({"query": question, "search_results": []})
    elapsed = time.perf_counter() - start
    # Rates are user-supplied; the baseline has a separate model price configuration.
    cost = 0.0
    complete = not usage["missing_usage"]
    for count, key, divisor in [
        (usage["input_tokens"], "BASELINE_INPUT_USD_PER_M", 1_000_000),
        (usage["output_tokens"], "BASELINE_OUTPUT_USD_PER_M", 1_000_000),
        (usage["search_calls"], "SEARCH_USD_PER_CALL", 1),
    ]:
        rate = os.getenv(key, "").strip()
        if count and not rate:
            complete = False
        elif count:
            cost += count * float(rate) / divisor
    return {"report": output.get("report", ""), "verdict": "baseline", "evidence": evidence,
            "metrics": {**usage, "latency_seconds": round(elapsed, 3),
                        "estimated_cost_usd": round(cost, 6) if complete else None}}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("question")
    args = parser.parse_args()
    print(json.dumps(measure(args.question), ensure_ascii=False))


if __name__ == "__main__":
    main()
