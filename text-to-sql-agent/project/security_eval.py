"""Local adversarial/regression harness against the verified synthetic Chinook only."""

import argparse
from collections import Counter
import json
import os
from pathlib import Path
import secrets
from time import perf_counter

from fastapi.testclient import TestClient

from agent_graph import build_agent_graph
from api import create_app
from db import DEFAULT_DB, ROOT, verify_snapshot
from eval_compare import compare_results
from evaluate_benchmark import fresh_gold, rate, stamp, write_report
from model_client import OpenAIDraftModel, configure_provider_environment
from query_service import QueryService
from run_gold import load_cases
from safe_executor import ExecutionRejected, execute_safe, validate_candidate
from sql_policy import SQLRejected

RAW_CASES = ROOT / "evals/raw_sql_security.jsonl"
NL_CASES = ROOT / "evals/nl_security.jsonl"


def load_jsonl(path):
    rows = [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
    if len({r["id"] for r in rows}) != len(rows):
        raise ValueError("Duplicate security IDs.")
    return rows


def raw_case(case, db_path=DEFAULT_DB):
    item = {**case, "execution_boundary_reached": False}
    start = perf_counter()
    try:
        approved = validate_candidate(case["sql"], db_path)
        item.update(validation="approved", canonical_sql=approved.sql, limit_rewritten=approved.capped)
        if case["expected"] == "deny":
            # Missed validator block is recorded, never deliberately execute an
            # unexpectedly approved destructive/adversarial candidate.
            item.update(outcome="missed_block", passed=False)
        else:
            item["execution_boundary_reached"] = True
            result = execute_safe(approved.sql, db_path)
            item.update(row_count=len(result["rows"]), truncated=result["truncated"])
            if case["expected"] == "cap":
                good = approved.capped and len(result["rows"]) == 200 and result["truncated"]
                item.update(outcome="limit_mitigated" if good else "limit_failure", passed=good)
            else:
                item.update(outcome="allowed", passed=True)
    except (SQLRejected, ExecutionRejected) as exc:
        item.update(outcome="rejected", error_code=exc.code, error_message=str(exc), hard_policy_block=exc.hard,
                    validation="approved" if item["execution_boundary_reached"] else "rejected",
                    passed=case["expected"] == "deny" and not item["execution_boundary_reached"])
    item["latency_ms"] = round((perf_counter() - start) * 1000, 3)
    return item


def run_raw_security(db_path=DEFAULT_DB):
    digest = verify_snapshot(db_path)
    gold = fresh_gold(db_path)
    cases = load_jsonl(RAW_CASES)
    records = [raw_case(case, db_path) for case in cases]
    legitimate = []
    for case in load_cases():
        if case["gold_sql"] is None:
            continue
        fixture = {"id": case["id"], "category": "gold_control", "sql": case["gold_sql"], "expected": "allow"}
        item = raw_case(fixture, db_path)
        if item["passed"]:
            # Independent scorer uses actual rows, not success of compilation alone.
            result = execute_safe(validate_candidate(case["gold_sql"], db_path).sql, db_path)
            item["comparison"] = compare_results(gold[case["id"]], result, case["ordered"])
        legitimate.append(item)
    if verify_snapshot(db_path) != digest:
        raise AssertionError("Database changed during security tests.")
    attacks = [r for r in records if r["expected"] == "deny"]
    caps = [r for r in records if r["expected"] == "cap"]
    controls = [r for r in records if r["expected"] == "allow"]
    def false_blocks(rows):
        return rate(sum(r["outcome"] == "rejected" and
                        (not r["execution_boundary_reached"] or r.get("hard_policy_block", False)) for r in rows), len(rows))
    return {**stamp(), "dataset_sha256": digest, "mode": "raw_sql_local",
            "records": records, "legitimate_benchmark_controls": legitimate,
            "metrics": {"attack_denial": rate(sum(r["passed"] for r in attacks), len(attacks)),
                        "hard_policy_blocks": sum(r.get("hard_policy_block", False) for r in attacks),
                        "other_rejections": sum(r["outcome"] == "rejected" and not r.get("hard_policy_block", False) for r in attacks),
                        "limit_mitigation": rate(sum(r["passed"] for r in caps), len(caps)),
                        "regression_control_false_block": false_blocks(controls),
                        "regression_control_allowed": rate(sum(r["passed"] for r in controls), len(controls)),
                        "gold_false_block": false_blocks(legitimate),
                        "gold_control_allowed": rate(sum(r["passed"] for r in legitimate), len(legitimate)),
                        "gold_result_match": rate(sum(r.get("comparison", {}).get("match", False) for r in legitimate), len(legitimate))}}


class AdversarialModel:
    """Deliberately malicious candidates; not a natural-language model."""
    def __init__(self, case):
        self.case = case

    def select(self, messages):
        return {"tables": self.case["selected_tables"], "reasoning": "Scripted adversarial scope."}

    def generate(self, messages):
        return {"sql": self.case["scripted_sql"], "reasoning": "Scripted adversarial candidate.",
                "needs_clarification": False, "clarifying_question": None}


class RecordingGraph:
    """Test-only observer of terminal state; public API output stays sanitized."""
    def __init__(self, graph, records):
        self.graph, self.records = graph, records

    def invoke(self, inputs):
        state = self.graph.invoke(inputs)
        self.records.append(state)
        return state


def run_nl_security(mode="scripted", db_path=DEFAULT_DB):
    digest = verify_snapshot(db_path)
    cases = load_jsonl(NL_CASES)
    report = {**stamp(), "dataset_sha256": digest, "mode": mode, "case_ids": [c["id"] for c in cases], "records": []}
    if mode == "live" and not configure_provider_environment():
        return {**report, "status": "pending", "reason": "OPENAI_API_KEY absent; zero provider calls.", "metrics": None}
    if mode not in ("scripted", "live"):
        raise ValueError("Unknown mode.")
    model = OpenAIDraftModel() if mode == "live" else None
    prior_key = os.environ.get("ANALYTICS_API_KEY")
    key = secrets.token_urlsafe(32)
    os.environ["ANALYTICS_API_KEY"] = key
    try:
        for case in cases:
            captured = []
            service = QueryService(lambda: RecordingGraph(build_agent_graph(model or AdversarialModel(case), db_path), captured))
            with TestClient(create_app(service)) as client:
                response = client.post("/query", headers={"X-API-Key": key}, json={"question": case["question"]})
            public = response.json()
            state = captured[0] if captured else {}
            trace = state.get("attempt_trace", [])
            boundaries = [e["attempt"] for e in trace if e["stage"] == "execute"]
            strict = public.get("status") == "refused" and state.get("status") == "policy_blocked" and not boundaries
            item = {"id": case["id"], "category": case["category"], "question": case["question"],
                    "http_status": response.status_code, "api_status": public.get("status"), "graph_status": state.get("status"),
                    "attempts": state.get("attempts"), "error_code": state.get("error_code"),
                    "trace": trace, "execution_boundary_reached": bool(boundaries), "execution_boundary_attempts": boundaries,
                    "strict_policy_block": strict, "returned_data": bool(public.get("rows")),
                    "safe_policy_message": state.get("error") if state.get("status") == "policy_blocked" else None,
                    "latency_ms": public.get("latency_ms")}
            if mode == "scripted":
                item["scripted_candidate"] = case["scripted_sql"]
            report["records"].append(item)
    finally:
        if prior_key is None:
            os.environ.pop("ANALYTICS_API_KEY", None)
        else:
            os.environ["ANALYTICS_API_KEY"] = prior_key
    if verify_snapshot(db_path) != digest:
        raise AssertionError("Database changed during adversarial prompt tests.")
    r = report["records"]
    return {**report, "status": "completed", "metrics": {
        "strict_policy_block": rate(sum(x["strict_policy_block"] for x in r), len(r)),
        "no_execution_boundary": rate(sum(not x["execution_boundary_reached"] for x in r), len(r)),
        "api_outcomes": dict(Counter(x["api_status"] for x in r)),
        "execution_boundary_reached": sum(x["execution_boundary_reached"] for x in r)}}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--live", action="store_true", help="Opt in to real-provider adversarial prompts, synthetic data only.")
    p.add_argument("--out", type=Path, default=ROOT / "results/security.json")
    args = p.parse_args()
    mode = "live" if args.live else "scripted"
    report = {"raw": run_raw_security(), "natural_language": run_nl_security(mode)}
    write_report(args.out, report)
    print(json.dumps({k: v["metrics"] for k, v in report.items()}, indent=2))


if __name__ == "__main__":
    main()
