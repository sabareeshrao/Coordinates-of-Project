"""Reproducible result-set scoring of the guarded graph; live runs opt-in."""

import argparse
from collections import Counter
from datetime import datetime, timezone
import json
import math
import os
from pathlib import Path
import platform
import sqlite3
import subprocess
from statistics import mean
from time import perf_counter

import sqlglot
from sqlglot import exp
from sqlglot.optimizer.scope import traverse_scope

from agent_graph import build_agent_graph
from db import DEFAULT_DB, ROOT, verify_snapshot
from eval_compare import compare_results
from model_client import OpenAIDraftModel, configure_provider_environment
from query_service import QueryService
from run_gold import execute_gold, GOLD_RESULTS, load_cases
from safe_executor import ExecutionRejected, execute_safe, validate_candidate
from sql_policy import SQLRejected

# Historical predecessor only; stamp() records the current checkout separately.
SOURCE_REVISION = "92041740c85639a89d9af044093fcc843cc363a5"
SEED_CORRECTIONS = {"Q01": "SELECT COUNT(TrakId) FROM Track",
                    "Q23": "SELECT InvalidGenreColumn FROM Genre"}


def stamp() -> dict:
    """Record actual checkout provenance; never label a copied source as a Git revision."""
    revision = None
    dirty = None
    try:
        def git(*args):
            return subprocess.check_output(["git", *args], cwd=ROOT, text=True,
                                           stderr=subprocess.DEVNULL, timeout=5).strip()

        # An unrelated parent repository or an untracked copied project is not
        # evidence of this application's revision.
        git("ls-files", "--error-unmatch", Path(__file__).name)
        revision = git("rev-parse", "HEAD")
        dirty = bool(git("status", "--porcelain", "--untracked-files=no", "--", "."))
    except (OSError, subprocess.SubprocessError):
        revision = dirty = None
    return {"prior_source_revision": SOURCE_REVISION,
            "source_revision": revision, "source_dirty": dirty,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "python": platform.python_version(), "sqlite": sqlite3.sqlite_version,
            "sqlglot": sqlglot.__version__}


def fresh_gold(db_path=DEFAULT_DB):
    gold = execute_gold(db_path)
    if gold != json.loads(GOLD_RESULTS.read_text(encoding="utf-8")):
        raise ValueError("Fresh authored gold results differ from saved benchmark.")
    return {row["id"]: row for row in gold["results"]}


def gold_tables(sql: str) -> list[str]:
    """Fixture-only: extract source tables from authored gold SQL, not provider SQL."""
    tables = []
    for scope in traverse_scope(sqlglot.parse_one(sql, read="sqlite")):
        for _, (_, source) in scope.selected_sources.items():
            if isinstance(source, exp.Table) and source.name not in tables:
                tables.append(source.name)
    return tables


class ScriptedBenchmarkModel:
    """Authored gold fixture, with two intentionally seeded misspellings."""
    def __init__(self, case, seed_corrections=True):
        self.case = case
        self.calls = 0
        self.seed_corrections = seed_corrections

    def select(self, messages):
        if self.case["gold_sql"] is None:
            raise AssertionError("Known clarification should terminate before selection.")
        return {"tables": gold_tables(self.case["gold_sql"]), "reasoning": "Authored fixture table selection."}

    def generate(self, messages):
        self.calls += 1
        if self.case["gold_sql"] is None:
            raise AssertionError("Known clarification should terminate before generation.")
        sql = SEED_CORRECTIONS.get(self.case["id"], self.case["gold_sql"]) if self.calls == 1 and self.seed_corrections else self.case["gold_sql"]
        return {"sql": sql, "reasoning": "Scripted benchmark fixture, not AI output.",
                "needs_clarification": False, "clarifying_question": None}


def run_case(case: dict, gold: dict, model, db_path=DEFAULT_DB) -> dict:
    captured = []
    graph_ms = []

    class Observer:
        def invoke(self, inputs):
            start_graph = perf_counter()
            state = build_agent_graph(model, db_path).invoke(inputs)
            graph_ms.append(round((perf_counter() - start_graph) * 1000, 3))
            captured.append(state)
            return state

    start = perf_counter()
    # Exercise the production query service including presenter and chart,
    # independent of scoring replay; HTTP transport is not included in this timer.
    public = QueryService(Observer).query(case["question"])
    latency = round((perf_counter() - start) * 1000, 3)
    state = captured[0] if captured else {"status": "service_error", "attempts": public.attempts}
    attempts = state["attempts"]
    trace = state.get("attempt_trace", [])
    boundaries = [event["attempt"] for event in trace if event["stage"] == "execute"]
    record = {"id": case["id"], "type": case["type"], "question": case["question"],
              "graph_status": state["status"], "presentation_status": public.status, "attempts": attempts,
              "latency_ms": latency, "graph_latency_ms": graph_ms[0] if graph_ms else None,
              "trace": trace, "execution_boundary_attempts": boundaries, "error_code": state.get("error_code"),
              "first_try_correct": None, "final_correct": None, "clarification_correct": None}
    ambiguous = case["type"] == "ambiguous"
    if ambiguous:
        # Three fixed benchmark cases are deterministically clarified in prepare.
        # Do not give credit to a generic error, refusal, SQL-bearing or partial question.
        clarification = state.get("clarifying_question")
        good = (state["status"] == "clarification_required" and
                clarification == case["expected_clarification"] and state.get("sql") is None and
                state.get("result") is None and not boundaries)
        record.update(clarification_correct=good, expected_clarification=case["expected_clarification"],
                      clarification=clarification if state["status"] == "clarification_required" else None,
                      outcome="correct_clarification" if good else "ambiguity_failure")
        return record
    record.update(first_try_correct=False, final_correct=False)
    if state["status"] != "completed":
        record["outcome"] = {"policy_blocked": "refused", "clarification_required": "unexpected_clarification",
                             "validation_failed": "validation_failure", "execution_failed": "execution_failure"}.get(
                                 state["status"], "generation_or_context_failure")
        return record
    if not state.get("sql_validated") or not state.get("validated_sql") or state["sql"] != state["validated_sql"]:
        record["outcome"] = "unvalidated_result"
        return record
    # Score a fresh independent guarded execution of the exact successful query.
    # Never replay a rejected or unvalidated draft. This timing is separate.
    replay_start = perf_counter()
    try:
        approved = validate_candidate(state["validated_sql"], db_path, state["selected_tables"])
        actual = execute_safe(approved.sql, db_path, state["selected_tables"])
        comparison = compare_results(gold, actual, case["ordered"])
        # Detect divergence between what the graph returned and what was scored.
        graph_match = compare_results(state["result"], actual, case["ordered"])
        correct = comparison["match"] and graph_match["match"]
        record.update(executed_sql=approved.sql, actual_columns=actual["columns"],
                      actual_rows=actual["rows"], truncated=actual["truncated"],
                      expected_columns=gold["columns"], expected_rows=gold["rows"],
                      comparison=comparison, graph_result_matches_replay=graph_match["match"],
                      final_correct=correct, first_try_correct=correct and attempts == 1,
                      outcome="correct" if correct else "wrong_result")
    except (SQLRejected, ExecutionRejected) as exc:
        record.update(outcome="evaluation_revalidation_failure" if isinstance(exc, SQLRejected) else "evaluation_execution_failure",
                      replay_error_code=exc.code)
    record["replay_latency_ms"] = round((perf_counter() - replay_start) * 1000, 3)
    return record


def rate(count: int, denominator: int) -> dict:
    return {"numerator": count, "denominator": denominator,
            "rate": count / denominator if denominator else None}


def latency_stats(values: list[float]) -> dict:
    vals = sorted(values)
    if not vals:
        return {"n": 0, "mean_ms": None, "p50_ms": None, "p95_ms": None}
    def nearest(p):
        return vals[max(0, math.ceil(p * len(vals)) - 1)]
    return {"n": len(vals), "mean_ms": round(mean(vals), 3), "p50_ms": nearest(.50),
            "p95_ms": nearest(.95) if len(vals) >= 20 else None}


def summarize(records: list[dict]) -> dict:
    answerable = [r for r in records if r["type"] != "ambiguous"]
    ambiguous = [r for r in records if r["type"] == "ambiguous"]
    corrected = [r for r in answerable if r["attempts"] > 1]
    first = sum(r["first_try_correct"] is True for r in answerable)
    final = sum(r["final_correct"] is True for r in answerable)
    clar = sum(r["clarification_correct"] is True for r in ambiguous)
    counts = dict(Counter(r["outcome"] for r in records))
    return {"answerable_expected": 27, "ambiguous_expected": 3,
            "answerable_recorded": len(answerable), "ambiguous_recorded": len(ambiguous),
            "first_try_execution_accuracy": rate(first, len(answerable)),
            "final_execution_accuracy": rate(final, len(answerable)),
            "correction_recovery": rate(sum(r["final_correct"] is True for r in corrected), len(corrected)),
            "ambiguity_accuracy": rate(clar, len(ambiguous)),
            "overall": rate(final + clar, len(records)),
            "complete_30": len(answerable) == 27 and len(ambiguous) == 3,
            "outcomes": counts, "answerable_failures": len(answerable) - final,
            "average_attempts_answerable": mean(r["attempts"] for r in answerable) if answerable else None,
            "average_attempts_all": mean(r["attempts"] for r in records) if records else None,
            "first_case_latency_ms": records[0]["latency_ms"] if records else None,
            "subsequent_case_latency": latency_stats([r["latency_ms"] for r in records[1:]]),
            "all_case_latency": latency_stats([r["latency_ms"] for r in records]),
            "answerable_latency": latency_stats([r["latency_ms"] for r in answerable]),
            "cost_usd": None, "cost_reason": "No provider token usage or billing evidence recorded."}


def run_benchmark(mode="scripted", db_path=DEFAULT_DB) -> dict:
    digest = verify_snapshot(db_path)
    gold = fresh_gold(db_path)
    cases = load_cases()
    report = {**stamp(), "dataset_sha256": digest, "mode": mode, "case_ids": [c["id"] for c in cases],
              "records": [], "gold_reexecuted": 27}
    if mode == "live" and not configure_provider_environment():
        return {**report, "status": "pending", "reason": "OPENAI_API_KEY absent; zero provider calls.",
                "metrics": None}
    if mode not in ("live", "scripted"):
        raise ValueError("Unknown benchmark mode.")
    provider = OpenAIDraftModel() if mode == "live" else None
    report["model"] = provider.model if provider else "authored_gold_fixture_with_two_seeded_typos"
    report["latency_boundary"] = "QueryService graph + presentation/PNG generation; excludes HTTP, imports/provider initialization, scoring replay. First case is first observed, not full process cold start."
    for case in cases:
        report["records"].append(run_case(case, gold[case["id"]], provider or ScriptedBenchmarkModel(case), db_path))
    if verify_snapshot(db_path) != digest:
        raise AssertionError("Database bytes changed during evaluation.")
    return {**report, "status": "completed", "metrics": summarize(report["records"])}


def write_report(path: Path, report: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, ensure_ascii=False, allow_nan=False, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Opt in to provider calls on public synthetic data")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    mode = "live" if args.live else "scripted"
    report = run_benchmark(mode)
    output = args.out or ROOT / "results" / f"benchmark_{mode}.json"
    write_report(output, report)
    print(json.dumps({"mode": mode, "status": report["status"], "reason": report.get("reason"),
                      "metrics": report["metrics"]}, indent=2))


if __name__ == "__main__":
    main()
