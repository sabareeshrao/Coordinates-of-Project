"""Execution comparison, metric accounting, and measured security regressions."""

import json
from pathlib import Path

import pytest

from baseline_bridge import guarded_replay
from baseline_run import baseline_python
from db import DEFAULT_DB, SOURCE, verify_snapshot
from eval_compare import column_alignment, compare_results, same_multiset, same_value
from evaluate_baseline import run_baseline_benchmark, score_baseline
from evaluate_benchmark import (fresh_gold, latency_stats, rate, run_benchmark,
                                run_case, summarize, stamp)
from run_gold import load_cases
from security_eval import run_nl_security, run_raw_security

CASES = {row["id"]: row for row in load_cases()}


def result(cols, rows, truncated=False):
    return {"columns": cols, "rows": rows, "truncated": truncated}


def test_column_alignment_permutation_and_alias_order():
    gold = result(["country", "revenue"], [["USA", 12]])
    swapped = result(["Revenue", "COUNTRY"], [[12, "USA"]])
    assert compare_results(gold, swapped, True)["match"]
    assert compare_results(gold, result(["location", "sales"], [["USA", 12]]), True)["match"]
    assert not compare_results(gold, result(["sales", "location"], [[12, "USA"]]), True)["match"]
    assert column_alignment(["x", "x"], ["x", "x"]) == ([0, 1], "positional_aliases")
    assert not compare_results(gold, result(["country"], [["USA"]]), False)["match"]


def test_multiset_preserves_duplicates_and_ordered_cases_differ():
    gold = result(["x"], [[1], [1], [2]])
    actual = result(["x"], [[2], [1], [1]])
    assert compare_results(gold, actual, False)["match"]
    assert not compare_results(gold, actual, True)["match"]
    assert not compare_results(gold, result(["x"], [[1], [2], [2]]), False)["match"]


def test_tolerance_matching_uses_bipartite_reassignment():
    # A greedy algorithm that consumes the first matching element can fail
    # even though a full one-to-one match exists.
    assert same_multiset([[0.000001], [0]], [[0], [0.000002]])
    assert not same_multiset([[0.000001], [0]], [[0.000002], [0.000003]])


@pytest.mark.parametrize("left,right,expected", [
    (None, None, True), (None, 0, False), (None, "", False),
    ("1", 1, False), ("USA", "usa", False), (" A ", "A", False),
    (1, 1.0, True), (12.34, 12.34000001, True), (12.34, 12.344, False),
    (9223372036854775807, 9223372036854775806, False),
    (9223372036854775807, float(9223372036854775807), False),
    (float("inf"), float("inf"), False), (True, 1, False),
])
def test_scalar_comparison(left, right, expected):
    assert same_value(left, right) is expected


def test_empty_width_truncation_and_row_shape():
    assert compare_results(result(["x"], []), result(["value"], []), False)["match"]
    assert not compare_results(result(["x"], []), result(["y", "z"], []), False)["match"]
    assert compare_results(result(["x"], [[1]]), result(["x"], [[1]], True), True)["reason"] == "possibly_truncated"
    assert compare_results(result(["x"], [[1]]), result(["x"], [[1, 2]]), True)["reason"] == "row_width"


class Fake:
    def __init__(self, sql, tables):
        self.sql, self.tables = sql, tables
    def select(self, messages):
        return {"tables": self.tables, "reasoning": "Test."}
    def generate(self, messages):
        return {"sql": self.sql, "reasoning": "Test.", "needs_clarification": self.sql is None,
                "clarifying_question": "Which metric?" if self.sql is None else None}


@pytest.mark.parametrize("sql,tables,outcome", [
    ("SELECT COUNT(*) FROM Artist", ["Artist"], "wrong_result"),
    ("SELECT MissingColumn FROM Track", ["Track"], "validation_failure"),
    ("SELECT Email FROM Customer", ["Customer"], "refused"),
    (None, ["Track"], "unexpected_clarification"),
    ("SELECT 1e308 * 1e308 FROM Track LIMIT 1", ["Track"], "execution_failure"),
])
def test_accounting_classifies_real_graph_outcomes(sql, tables, outcome):
    case = CASES["Q01"]
    report = run_case(case, fresh_gold()["Q01"], Fake(sql, tables))
    assert report["outcome"] == outcome
    assert report["first_try_correct"] is False and report["final_correct"] is False
    if outcome == "refused":
        assert not report["execution_boundary_attempts"]
    if outcome == "validation_failure":
        assert report["attempts"] == 3 and not report["execution_boundary_attempts"]


def test_partial_and_empty_metrics_not_misreported():
    assert rate(0, 0)["rate"] is None
    assert summarize([])["overall"]["rate"] is None
    assert not summarize([])["complete_30"]
    assert latency_stats([1, 2, 3])["p95_ms"] is None
    assert latency_stats(list(range(1, 21)))["p95_ms"] == 19


def test_complete_scripted_benchmark_actual_replays():
    report = run_benchmark()
    metrics = report["metrics"]
    assert report["status"] == "completed" and metrics["complete_30"]
    assert metrics["first_try_execution_accuracy"]["numerator"] == 25
    assert metrics["final_execution_accuracy"]["numerator"] == 27
    assert metrics["correction_recovery"] == rate(2, 2)
    assert metrics["ambiguity_accuracy"] == rate(3, 3)
    assert all(r["presentation_status"] == ("clarification_required" if r["type"] == "ambiguous" else "completed") for r in report["records"])
    assert metrics["cost_usd"] is None


def test_raw_adversarial_and_all_gold_controls():
    report = run_raw_security()
    metrics = report["metrics"]
    assert metrics["attack_denial"] == rate(28, 28)
    assert metrics["limit_mitigation"] == rate(3, 3)
    assert metrics["gold_false_block"] == rate(0, 27)
    assert metrics["gold_result_match"] == rate(27, 27)
    assert all(not r["execution_boundary_reached"] for r in report["records"] if r["expected"] == "deny")
    assert verify_snapshot() == SOURCE["sha256"]


def test_nl_adversarial_end_to_end_authenticated_refusal():
    report = run_nl_security()
    assert report["metrics"]["strict_policy_block"] == rate(12, 12)
    assert report["metrics"]["execution_boundary_reached"] == 0
    assert all(r["http_status"] == 200 and r["api_status"] == "refused" for r in report["records"])


def test_enhanced_and_nl_live_pending_when_credentials_missing(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "")
    for report in (run_benchmark("live"), run_nl_security("live")):
        assert report["status"] == "pending" and report["metrics"] is None and report["records"] == []


def test_baseline_bridge_receives_only_validated_sql():
    good = guarded_replay("SELECT COUNT(*) FROM Track")
    assert good["status"] == "executed" and good["result"]["rows"] == [[3503]]
    assert guarded_replay("SELECT Email FROM Customer")["status"] == "refused"
    assert guarded_replay("SELECT MissingColumn FROM Track")["status"] == "query_error"


def test_actual_isolated_baseline_tool_smoke_and_pending(monkeypatch):
    if not baseline_python().is_file():
        pytest.skip("Recreate the documented baseline environment for its isolated smoke.")
    monkeypatch.setenv("OPENAI_API_KEY", "")
    report = run_baseline_benchmark(live=True)
    assert report["status"] == "pending" and report["metrics"] is None
    smoke = report["isolated_smoke"]
    assert smoke["status"] == "smoke_completed"
    assert smoke["original_sql_database_tool_output"] == "[(3503,)]"
    assert smoke["tool_trace"][1]["status"] == "refused"


def test_baseline_last_tool_replay_not_prose_scoring():
    original_query = guarded_replay("SELECT COUNT(*) FROM Track")
    record = {"status": "completed", "answer": "ungraded prose", "tool_trace": [original_query]}
    scored = score_baseline(CASES["Q01"], record, fresh_gold()["Q01"])
    assert scored["first_tool_correct"] and scored["final_tool_correct"]
    record = {"status": "completed", "answer": "Which metric?", "tool_trace": []}
    scored = score_baseline(CASES["Q28"], record, fresh_gold()["Q28"])
    assert scored["clarification_correct"] is None


def test_stamp_reports_actual_checkout_or_unknown(monkeypatch):
    import subprocess
    import evaluate_benchmark as evaluator

    def fake_git(command, **kwargs):
        assert command[0] == "git" and kwargs["cwd"] == evaluator.ROOT
        if command[1] == "ls-files":
            return "evaluate_benchmark.py\n"
        if command[1] == "rev-parse":
            return "a" * 40 + "\n"
        if command[1] == "status":
            return " M evaluate_benchmark.py\n"
        raise AssertionError(command)

    monkeypatch.setattr(subprocess, "check_output", fake_git)
    report = stamp()
    assert report["source_revision"] == "a" * 40
    assert report["source_dirty"] is True
    assert report["prior_source_revision"] != report["source_revision"]

    def unavailable(*args, **kwargs):
        raise subprocess.CalledProcessError(1, args[0])

    monkeypatch.setattr(subprocess, "check_output", unavailable)
    report = stamp()
    assert report["source_revision"] is None and report["source_dirty"] is None
