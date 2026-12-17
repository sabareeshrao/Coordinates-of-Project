"""Optional development-only ten-question live drafting probe (no SQL execution)."""

import argparse
import json
import logging
from pathlib import Path

import sqlglot
from sqlglot import exp

from db import ROOT
from draft_graph import build_draft_graph
from draft_run import configured_db, summarize_draft
from model_client import OpenAIDraftModel, configure_provider_environment
from run_gold import load_cases

EASY_IDS = tuple(f"Q{i:02}" for i in range(1, 11))


def easy_cases() -> list[dict]:
    cases = [c for c in load_cases() if c["id"] in EASY_IDS]
    if len(cases) != 10 or any(c["type"] != "single_table" for c in cases):
        raise ValueError("Generation probe requires the original ten single-table questions")
    return cases


def syntax_diagnostic(sql: str | None) -> bool | None:
    """Parse-only diagnostic, never a security approval or execution score."""
    if sql is None:
        return None
    try:
        statements = sqlglot.parse(sql, read="sqlite")
        return len(statements) == 1 and isinstance(statements[0], exp.Select)
    except sqlglot.errors.SqlglotError:
        return False


def run_probe(output: Path) -> dict:
    cases = easy_cases()
    report = {"case_ids": list(EASY_IDS), "mode": "generation_only",
              "execution_accuracy": None, "results": []}
    if not configure_provider_environment():
        report.update(status="blocked", reason="OPENAI_API_KEY absent; no provider call made.")
    else:
        try:
            model = OpenAIDraftModel()
        except Exception as exc:
            # Do not include potentially sensitive provider error text.
            report.update(status="blocked", reason=f"Model initialization failed ({type(exc).__name__}).")
        else:
            graph = build_draft_graph(model, configured_db())
            report.update(status="attempted", model=model.model)
            for case in cases:
                state = graph.invoke({"question": case["question"]})
                report["results"].append({"id": case["id"], **summarize_draft(state),
                                          "parsed_as_single_select": syntax_diagnostic(state.get("sql"))})
    report["drafts_returned"] = sum(r["status"] == "draft_unvalidated" for r in report["results"])
    report["clarifications_returned"] = sum(r["status"] == "clarification_required" for r in report["results"])
    report["errors_returned"] = sum(r["status"] not in ("draft_unvalidated", "clarification_required") for r in report["results"])
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true", help="Opt in to live provider calls")
    parser.add_argument("--out", type=Path, default=ROOT / "results/draft_evaluation.json")
    args = parser.parse_args()
    if not args.run:
        print(json.dumps([{"id": c["id"], "question": c["question"]} for c in easy_cases()], indent=2))
        return
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    result = run_probe(args.out)
    print(f"Draft probe {result['status']}: {len(result['results'])}/10, "
          f"{result['drafts_returned']} unvalidated drafts; no SQL executed.")
    if result["status"] == "blocked":
        print(result["reason"])


if __name__ == "__main__":
    main()
