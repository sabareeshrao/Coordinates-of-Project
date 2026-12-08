"""Offline checks using fake providers; no credentials or external requests."""
from types import SimpleNamespace
from models import Plan, Finding, Extraction, Reflection, Support, FactualLabel
from services import filter_results, retry
from citations import grounded_findings, number_sources, inspect_report
from graph import build_graph
from run import execute, checkpoint


TEXT = "A controlled study found a measurable improvement in the tested population."


def test_sources_must_be_fetched_and_exact():
    sources = filter_results([{"url": "https://example.org/p#part", "title": "Study", "raw_content": TEXT * 3},
        {"url": "https://other.org", "content": TEXT * 3}])
    assert len(sources) == 1
    items = Extraction(findings=[
        Finding(sub_question="q", claim="Improvement", url="https://example.org/p", snippet=TEXT),
        Finding(sub_question="q", claim="Invented", url="https://other.org", snippet=TEXT),
        Finding(sub_question="q", claim="Invented", url="https://example.org/p", snippet="Invented quotation not present in page"),
    ])
    findings = grounded_findings(items, sources, "q")
    assert len(findings) == 1
    assert list(number_sources(findings)) == ["1"]


def test_unknown_and_missing_citations():
    errors, _, metrics = inspect_report("## Summary\nA claim [99].\n\nAnother claim.\n\n## What we don't know\n", {"1": {}})
    assert errors
    assert metrics["broken_citation_rate"] == 1
    assert metrics["citation_coverage"] == .5


def test_retry_is_bounded():
    calls = []
    def fail():
        calls.append(1)
        raise TimeoutError()
    try:
        retry(fail, sleep=lambda _: None)
    except TimeoutError:
        pass
    assert len(calls) == 3


class FakeServices:
    settings = SimpleNamespace(max_concurrency=3)

    def __init__(self, always_fail=False):
        self.writes = 0
        self.always_fail = always_fail

    def search(self, question):
        return [{"url": "https://example.org/p", "title": "Study", "text": TEXT * 3}]

    def structured(self, schema, instructions, payload):
        if schema is Plan:
            return Plan(sub_questions=["question A", "question B", "counter-evidence"], counter_evidence_index=2)
        if schema is Extraction:
            return Extraction(findings=[Finding(sub_question=payload["sub_question"], claim="Improvement", url="https://example.org/p", snippet=TEXT)])
        if schema is Reflection:
            return Reflection(gaps=["remaining gap"], done=False)
        if schema is FactualLabel:
            return FactualLabel(factual_indices=[0])
        if schema is Support:
            return Support(supported=True, reason="Supported")
        raise AssertionError(schema)

    def write(self, instructions, payload):
        self.writes += 1
        ref = 99 if self.always_fail or self.writes == 1 else 1
        sentence = f"The controlled study observed an improvement in its tested population [{ref}]."
        body = " ".join([sentence] * 65)
        return f"## Summary\n{sentence}\n\n## Key Findings\n{body}\n\n## What we don't know\nFurther research is needed."

    def usage_summary(self):
        return {"estimated_cost_usd": None}


def test_graph_round_and_rewrite_limits():
    services = FakeServices()
    with checkpoint() as saver:
        result = execute("Question?", services, saver)
    assert result["verdict"] == "passed"
    assert result["metrics"]["research_rounds"] == 3
    assert result["metrics"]["rewrites"] == 1
    assert services.writes == 2
    assert "[1]" in result["report"]


def test_graph_withholds_failed_report():
    services = FakeServices(always_fail=True)
    with checkpoint() as saver:
        result = execute("Question?", services, saver)
    assert result["verdict"] == "failed"
    assert result["report"] == ""
    assert services.writes == 2


def test_bad_length_and_direct_url_are_rejected():
    errors, _, _ = inspect_report("## Summary\nSee https://invented.example [1].\n\n## Key Findings\nA claim [1].\n\n## What we don't know\n", {"1": {}})
    assert any("600–1000" in e for e in errors)
    assert any("raw links" in e for e in errors)


def test_sqlite_checkpoint_round_trip(tmp_path):
    from run import inspect
    db = str(tmp_path / "research.sqlite")
    with checkpoint(db) as saver:
        result = execute("Question?", FakeServices(), saver, thread_id="offline-test")
    with checkpoint(db) as saver:
        snapshot = inspect(FakeServices(), saver, "offline-test")
    assert snapshot["verdict"] == "passed"
    assert "[1]" in snapshot["report"]
