"""Additional offline tests for instrumentation, evaluation and recovery."""
import json
from types import SimpleNamespace
from pathlib import Path
import pytest
from baseline_probe import measure
from evaluate import comparable_metrics
from summarize_results import summarize
from models import FactualLabel, Support
from graph import ResearchNodes
from run import execute, checkpoint
from test_core import FakeServices


class BaselineModule:
    class TavilySearch:
        def __init__(self, **kwargs):
            pass

        def invoke(self, query):
            return {"results": [{"url": "https://example.org/study", "title": "Study", "content": "Evidence " * 100}]}

    class ChatOpenAI:
        def __init__(self, **kwargs):
            pass

        def invoke(self, messages):
            return SimpleNamespace(content="Report", usage_metadata={"input_tokens": 11, "output_tokens": 7})

    @classmethod
    def build_graph(cls):
        def invoke(state):
            cls.TavilySearch(max_results=5).invoke(state["query"])
            response = cls.ChatOpenAI().invoke([])
            return {"report": response.content}
        return SimpleNamespace(invoke=invoke)


def test_baseline_probe_preserves_snippet_limit_and_usage():
    result = measure("Question", BaselineModule)
    assert len(result["evidence"][0]["snippet"]) == 500
    assert result["metrics"]["input_tokens"] == 11
    assert result["metrics"]["output_tokens"] == 7
    assert result["metrics"]["search_calls"] == 1


class Judge:
    def structured(self, schema, instructions, payload):
        if schema is FactualLabel:
            return FactualLabel(factual_indices=list(range(len(payload["sentences"]))))
        return Support(supported=True, reason="Mock evidence supports the claim")


def test_comparison_resolves_explicit_numbered_baseline():
    evidence = [{"url": "https://example.org/study", "snippet": "Evidence supports claim."}]
    report = "A claim [1]. Another claim [9].\n\n## Sources\n- [1] https://example.org/study"
    result = comparable_metrics(report, Judge(), evidence)
    assert result["citation_coverage"] == 1
    assert result["broken_citation_rate"] == .5
    assert result["support_rate"] == .5
    assert result["source_count"] == 1


def test_comparison_does_not_guess_source_order():
    result = comparable_metrics("A claim [1].", Judge(), [{"url": "https://example.org", "snippet": "Evidence"}])
    assert result["broken_citation_rate"] == 1
    assert result["support_rate"] == 0


def test_counter_evidence_is_explicitly_dispatched():
    plan = ResearchNodes(FakeServices()).planner({"question": "Question?"})
    assert len(plan["sub_questions"]) == 3
    assert plan["sub_questions"][2].startswith("Criticism, limitations and counter-evidence:")


def test_interrupted_run_can_resume(tmp_path):
    db = str(tmp_path / "interrupted.sqlite")
    def interrupt(message):
        if message.startswith("Planned"):
            raise RuntimeError("test interruption")
    with checkpoint(db) as saver:
        with pytest.raises(RuntimeError, match="test interruption"):
            execute("Question?", FakeServices(), saver, thread_id="resume-test", progress=interrupt)
    with checkpoint(db) as saver:
        result = execute(None, FakeServices(), saver, thread_id="resume-test", resume=True)
    assert result["verdict"] == "passed"
    assert result["metrics"]["resumed_partial_usage"]


def test_aggregation_preserves_missing_values(tmp_path):
    records = [{"system": "baseline", "verdict": "baseline", "report": "ok", "metrics": {}, "comparison": {}},
               {"system": "deep", "verdict": "passed", "report": "ok", "metrics": {"estimated_cost_usd": 0.02}, "comparison": {}}]
    for name, data in [("runs.json", records), ("blind_review.json", []), ("blind_key.json", {}), ("calibration.json", [])]:
        (tmp_path / name).write_text(json.dumps(data), encoding="utf-8")
    report = summarize(tmp_path)
    assert "| Estimated cost (USD) | N/A | 0.02 (n=1) |" in report
    assert "pending human calibration" in report
