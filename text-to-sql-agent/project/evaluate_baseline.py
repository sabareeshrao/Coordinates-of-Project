"""Full 30-question baseline evaluation in the documented isolated environment."""

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
from statistics import mean
from time import perf_counter

from baseline_bridge import guarded_replay
from baseline_run import baseline_python
from db import DEFAULT_DB, ROOT, verify_snapshot
from eval_compare import compare_results
from evaluate_benchmark import fresh_gold, latency_stats, rate, stamp, write_report
from model_client import configure_provider_environment
from run_gold import load_cases
from verify_baseline import verify_baseline


def run_worker(python, db_path, question=None, smoke=False):
    command = [str(python.absolute()), str(ROOT / "baseline_worker.py"), "--db", str(db_path.resolve()),
               "--enhanced-python", str(Path(sys.executable).absolute())]
    command += ["--smoke"] if smoke else ["--question", question]
    env = os.environ.copy()
    env.update(LANGSMITH_TRACING="false", LANGCHAIN_TRACING_V2="false",
               OPENAI_API_BASE="https://api.openai.com/v1", OPENAI_BASE_URL="https://api.openai.com/v1")
    start = perf_counter()
    def timed(data):
        return {**data, "process_latency_ms": round((perf_counter() - start) * 1000, 3)}
    try:
        child = subprocess.run(command, cwd=ROOT / "baseline", env=env, encoding="utf-8", errors="replace",
                               capture_output=True, stdin=subprocess.DEVNULL, timeout=180, check=False)
        records = [line[len("B5_RECORD:"):] for line in child.stdout.splitlines() if line.startswith("B5_RECORD:")]
        if child.returncode == 0 and len(records) == 1:
            return timed(json.loads(records[0]))
        return timed({"status": "failed", "reason": "Legacy worker produced no valid result.", "returncode": child.returncode})
    except subprocess.TimeoutExpired:
        return timed({"status": "timeout", "reason": "Legacy worker exceeded 180 seconds."})
    except (OSError, ValueError):
        return timed({"status": "failed", "reason": "Legacy worker unavailable or output invalid."})


def score_baseline(case, record, gold, db_path=DEFAULT_DB):
    trace = record.get("tool_trace", [])
    if case["type"] == "ambiguous":
        # No automatic grading of baseline prose: the original tool does not
        # produce a structured clarification. Flag executed SQL as failure;
        # no-SQL answers require manual semantic review, not automatic credit.
        record["clarification_correct"] = False if any(t["status"] == "executed" for t in trace) else None
        record["ambiguity_review"] = "manual_review_required" if record["clarification_correct"] is None else "executed_instead_of_clarifying"
        return record
    record.update(first_tool_correct=False, final_tool_correct=False)
    if record["status"] != "completed" or not trace:
        return record
    for label, tool in (("first_tool", trace[0]), ("final_tool", trace[-1])):
        if tool["status"] != "executed":
            continue
        # Independent revalidation/reexecution; never grade prose or SQL strings.
        replay = guarded_replay(tool["sql"], db_path)
        record[label + "_replay_status"] = replay["status"]
        if replay["status"] == "executed":
            comparison = compare_results(gold, replay["result"], case["ordered"])
            record[label + "_comparison"] = comparison
            record[label + "_correct"] = comparison["match"]
            record[label + "_replayed_result"] = replay["result"]
    return record


def run_baseline_benchmark(python=None, db_path=DEFAULT_DB, live=False):
    python = Path(python or baseline_python())
    verify_baseline()
    digest = verify_snapshot(db_path)
    gold = fresh_gold(db_path)
    cases = load_cases()
    report = {**stamp(), "dataset_sha256": digest, "mode": "original_legacy_agent_with_external_guarded_tool",
              "model": "gpt-4o-mini", "case_ids": [c["id"] for c in cases], "records": [],
              "baseline_preserved": True, "metrics": None,
              "isolated_interpreter_available": python.is_file()}
    if not python.is_file():
        return {**report, "status": "pending", "reason": "Missing isolated baseline interpreter; recreate from baseline/requirements.txt."}
    report["isolated_smoke"] = run_worker(python, db_path, smoke=True)
    if not live:
        report.update(status="smoke_only", reason="Provider calls not opted in.")
    elif not configure_provider_environment():
        report.update(status="pending", reason="OPENAI_API_KEY absent; zero baseline provider calls.")
    elif report["isolated_smoke"]["status"] != "smoke_completed":
        report.update(status="pending", reason="Isolated baseline guarded tool smoke failed.")
    else:
        for case in cases:
            data = run_worker(python, db_path, question=case["question"])
            record = {**data, "id": case["id"], "type": case["type"], "question": case["question"]}
            report["records"].append(score_baseline(case, record, gold[case["id"]], db_path))
        a = [r for r in report["records"] if r["type"] != "ambiguous"]
        b = [r for r in report["records"] if r["type"] == "ambiguous"]
        report["status"] = "completed"
        report["metrics"] = {
            "answerable_recorded": len(a), "ambiguous_recorded": len(b),
            "first_tool_accuracy": rate(sum(r["first_tool_correct"] for r in a), len(a)),
            "final_tool_accuracy": rate(sum(r["final_tool_correct"] for r in a), len(a)),
            "ambiguity_ungraded": sum(r["clarification_correct"] is None for r in b),
            "ambiguity_executed_instead": sum(r["clarification_correct"] is False for r in b),
            "overall_accuracy": None, "overall_reason": "Baseline free-text clarification requires manual review; last tool query is a proxy, not proof of final answer semantics.",
            "average_tool_calls_answerable": mean(len(r.get("tool_trace", [])) for r in a),
            "legacy_cold_process_latency": latency_stats([r["process_latency_ms"] for r in report["records"] if "process_latency_ms" in r]),
            "legacy_worker_latency": latency_stats([r["latency_ms"] for r in report["records"] if "latency_ms" in r]),
            "cost_usd": None}
    if verify_snapshot(db_path) != digest:
        raise AssertionError("Database changed during baseline benchmark.")
    verify_baseline()
    return report


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--live", action="store_true")
    p.add_argument("--python", type=Path, default=baseline_python())
    p.add_argument("--out", type=Path, default=ROOT / "results/baseline_full.json")
    args = p.parse_args()
    report = run_baseline_benchmark(args.python, live=args.live)
    write_report(args.out, report)
    print(json.dumps({"status": report["status"], "reason": report.get("reason"),
                      "smoke_status": report.get("isolated_smoke", {}).get("status"), "metrics": report["metrics"]}, indent=2))


if __name__ == "__main__":
    main()
