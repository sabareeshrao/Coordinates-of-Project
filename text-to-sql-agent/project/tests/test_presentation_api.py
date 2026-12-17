"""Batch 4 deterministic presentation, guarded API and Streamlit integration tests."""

import base64
from contextlib import contextmanager
import json
import secrets
import socket
import threading
import time

from fastapi.testclient import TestClient
import matplotlib.pyplot as plt
import pytest
from pydantic import ValidationError
from streamlit.testing.v1 import AppTest
import uvicorn

from agent_graph import build_agent_graph
from ambiguity import focused_clarification
from api import create_app, MAX_REQUEST_BYTES
from api_models import QueryResponse
from charts import render_chart, suggest_chart
from db import ROOT
from presenter import present_result
from query_service import QueryService
from result_frame import display_frame, to_result_frame
from run_gold import load_cases, GOLD_RESULTS
from streamlit_app import DEMO_QUESTION
from ui_client import ApiClientError, call_query

CASES = {c["id"]: c for c in load_cases()}
GOLD = {r["id"]: r for r in json.loads(GOLD_RESULTS.read_text())["results"]}


class ScriptedModel:
    def __init__(self, sql, tables):
        self.sql = sql
        self.tables = list(tables)
        self.calls = 0

    def select(self, messages):
        self.calls += 1
        return {"tables": self.tables, "reasoning": "Scripted test selection."}

    def generate(self, messages):
        self.calls += 1
        return {"sql": self.sql, "reasoning": "Scripted SQL, not real AI performance.",
                "needs_clarification": self.sql is None, "clarifying_question": "Which metric?" if self.sql is None else None}


def service_for(sql, tables):
    return QueryService(lambda: build_agent_graph(ScriptedModel(sql, tables)))


def demo_service():
    return service_for(CASES["Q23"]["gold_sql"], ["Genre", "Track", "InvoiceLine", "Invoice"])


def make_frame(columns, rows, truncated=False):
    return to_result_frame({"columns": columns, "rows": rows, "truncated": truncated})


@pytest.fixture
def api_key(monkeypatch):
    key = secrets.token_urlsafe(32)
    monkeypatch.setenv("ANALYTICS_API_KEY", key)
    return key


@pytest.fixture
def client(api_key):
    return TestClient(create_app(demo_service()))


def post(client, key, question=DEMO_QUESTION):
    return client.post("/query", json={"question": question}, headers={"X-API-Key": key})


@pytest.mark.parametrize("id", ["Q28", "Q29", "Q30"])
def test_known_ambiguity_stops_before_model_and_sql(id, api_key):
    class NeverCall:
        def select(self, *_):
            pytest.fail("Ambiguous request must not reach model selection")

        def generate(self, *_):
            pytest.fail("Ambiguous request must not reach SQL generation")

    case = CASES[id]
    graph = build_agent_graph(NeverCall())
    result = graph.invoke({"question": case["question"]})
    assert result["status"] == "clarification_required" and result["attempts"] == 0
    assert result["clarifying_question"] == case["expected_clarification"]
    assert result["sql"] is None and result["result"] is None
    response = post(TestClient(create_app(QueryService(lambda: graph))), api_key, case["question"]).json()
    assert response["status"] == "clarification_required" and response["clarification"] == case["expected_clarification"]
    assert not response["sql"] and not response["rows"] and not response["chart"]


@pytest.mark.parametrize("question", [
    "Who are the best customers by highest lifetime spend?",
    "Which genres performed best by revenue in 2013?",
    "Which customers churned? Churn means no purchases for 12 months; report in 2013.",
    DEMO_QUESTION,
])
def test_explicit_metric_and_period_not_preemptively_blocked(question):
    assert focused_clarification(question) is None


@pytest.mark.parametrize("question,expected", [
    ("Who are our best customers by revenue?", "time period"),
    ("Which genres performed best in 2013?", "revenue or units sold"),
    ("Which customers churned recently, no purchases for 90 days?", "date window"),
])
def test_partial_clarifications(question, expected):
    assert expected in focused_clarification(question)


def test_clarified_followup_runs_guarded_graph(api_key):
    client = TestClient(create_app(service_for(CASES["Q19"]["gold_sql"], ["Customer", "Invoice", "InvoiceLine"])))
    first = post(client, api_key, CASES["Q28"]["question"]).json()
    assert first["status"] == "clarification_required"
    second = post(client, api_key, "Who are the best customers by highest lifetime spend?").json()
    assert second["status"] == "completed" and second["rows"] == GOLD["Q19"]["rows"]


def test_lossless_dataframe_numeric_null_duplicate_names():
    rows = [[9223372036854775807, 1.25, None, "x"], [None, 3, "y", None]]
    result = make_frame(["number", "mixed", "text", "text"], rows)
    assert result.frame.values.tolist() == rows
    assert type(result.frame.iat[0, 0]) is int and result.frame.iat[1, 0] is None
    assert [m.kind for m in result.metadata] == ["integer", "numeric_mixed", "text", "text"]
    assert [m.has_null for m in result.metadata] == [True, False, True, True]
    visible = display_frame(result)
    assert visible.columns.tolist() == ["number", "mixed", "text", "text (2)"]
    assert visible.iat[0, 0] == "9223372036854775807"
    assert visible.iat[1, 1] == "3"


def test_empty_and_all_null_are_preserved():
    empty = make_frame(["count"], [])
    assert empty.frame.shape == (0, 1) and empty.metadata[0].kind == "empty"
    assert present_result(empty) == "The query returned no rows."
    null = make_frame(["total"], [[None]])
    assert null.frame.iat[0, 0] is None and null.metadata[0].kind == "null"
    assert "NULL" in present_result(null)
    assert suggest_chart(null) is None


def test_presenter_scalar_and_cap():
    assert present_result(make_frame(["count"], [[3503]])) == "The returned value for count is 3503."
    result = make_frame(["TrackId"], [[i] for i in range(200)], True)
    assert "200 rows" in present_result(result) and "additional rows may exist" in present_result(result)
    assert suggest_chart(result) is None


def test_frame_invalid_values_fail_closed():
    with pytest.raises(ValueError):
        make_frame(["x"], [[float("inf")]])
    with pytest.raises(ValueError):
        make_frame(["x"], [[1, 2]])


@pytest.mark.parametrize("columns,rows,kind,indices", [
    (["genre", "revenue"], [["Rock", 3], ["Jazz", -2]], "bar", [0, 1]),
    (["year", "revenue"], [[2013, 7], [2012, 1], [2009, 4]], "line", [2, 1, 0]),
    (["date", "invoice_count"], [["2013-02-01", 4], ["2012-01-01", 6]], "line", [1, 0]),
])
def test_chart_rendering_exact_series_and_cleanup(columns, rows, kind, indices):
    initial = plt.get_fignums()
    result = make_frame(columns, rows)
    chart = render_chart(result)
    assert chart.kind == kind and chart.row_indices == indices
    assert chart.x_labels == [rows[i][0] for i in indices]
    assert chart.series[0].values == [rows[i][1] for i in indices]
    assert base64.b64decode(chart.image_png_base64).startswith(b"\x89PNG\r\n\x1a\n")
    assert plt.get_fignums() == initial


@pytest.mark.parametrize("columns,rows", [
    (["track_id", "name"], [[1, "A"], [2, "B"]]),
    (["genre", "revenue"], [["A", 1], ["A", 2]]),
    (["genre", "revenue"], [["A", None], ["B", 2]]),
    (["genre", "revenue"], [["A", 2**60 + 1], ["B", 2]]),
    (["genre", "revenue"], [[str(i), i] for i in range(16)]),
    (["genre", "revenue", "other"], [["A", 1, 1], ["B", 2, 3]]),
])
def test_unsuitable_charts_suppressed(columns, rows):
    assert render_chart(make_frame(columns, rows)) is None


def test_demo_endpoint_exact_gold_rows_chart_and_date_context(client, api_key):
    response = post(client, api_key)
    assert response.status_code == 200
    result = QueryResponse.model_validate_json(response.content)
    gold = GOLD["Q23"]
    assert result.status == "completed" and result.attempts == 1
    assert result.columns == gold["columns"] and result.rows == gold["rows"]
    assert result.chart.kind == "grouped_bar"
    assert result.chart.x_labels == [r[0] for r in result.rows]
    assert [(s.label, s.values) for s in result.chart.series] == [
        ("2013", [r[2] for r in result.rows]), ("2012", [r[4] for r in result.rows])]
    assert "174.24" in result.answer and "162.36" in result.answer and "Rock" in result.answer
    assert any("2013-12-22" in note for note in result.assumptions)
    assert result.sql.startswith("WITH") and "LIMIT 5" in result.sql and not result.truncated
    assert response.headers["cache-control"] == "no-store"


def test_result_contract_rejects_forged_chart_value(client, api_key):
    obj = post(client, api_key).json()
    obj["chart"]["series"][0]["values"][0] = 99999
    with pytest.raises(ValidationError):
        QueryResponse.model_validate(obj)


def test_auth_rejects_missing_and_invalid_keys_and_no_service_calls(api_key):
    class Fail:
        def query(self, *_):
            pytest.fail("Unauthenticated request reached the service")
    client = TestClient(create_app(Fail()))
    missing = client.post("/query", json={"question": DEMO_QUESTION})
    invalid = post(client, "invalid-key")
    assert missing.status_code == invalid.status_code == 401
    assert missing.json() == invalid.json()
    assert api_key not in missing.text


def test_unconfigured_key_fails_closed(monkeypatch):
    monkeypatch.setenv("ANALYTICS_API_KEY", "")
    client = TestClient(create_app(demo_service()))
    assert post(client, "any").status_code == 503
    result = client.get("/health").json()
    assert result["database_ready"] is True and result["api_key_configured"] is False and result["status"] == "degraded"


def test_health_public_and_no_secrets(client, api_key):
    r = client.get("/health")
    assert r.status_code == 200 and r.json()["database_ready"]
    assert api_key not in r.text


@pytest.mark.parametrize("body", [{"question": ""}, {"question": " "}, {"question": "x"*4001},
                                  {"question": "x", "sql": "SELECT Email FROM Customer"}, {"question": 123}, {}])
def test_bounded_strict_request_body(client, api_key, body):
    r = client.post("/query", json=body, headers={"X-API-Key": api_key})
    assert r.status_code == 422
    assert "SELECT Email" not in r.text


def test_body_cap_and_bad_json(client, api_key):
    header = {"X-API-Key": api_key, "Content-Type": "application/json"}
    assert client.post("/query", content=b"x"*(MAX_REQUEST_BYTES+1), headers=header).status_code == 413
    assert client.post("/query", content=b'{"question":"secret', headers=header).status_code == 422
    assert "secret" not in client.post("/query", content=b'{"question":"secret', headers=header).text


def test_refusal_exposes_no_candidate_or_rows(api_key):
    client = TestClient(create_app(service_for("SELECT Email FROM Customer", ["Customer"])))
    result = post(client, api_key, "List email addresses").json()
    assert result["status"] == "refused" and result["refusal"]["code"] == "policy_blocked"
    assert not result["sql"] and not result["rows"] and "Email" not in result["answer"]


def test_failed_query_and_service_error_are_sanitized(api_key):
    client = TestClient(create_app(service_for("SELECT missing FROM Track", ["Track"])))
    result = post(client, api_key, "Find tracks").json()
    assert result["status"] == "error" and result["attempts"] == 3
    assert result["error"]["code"] == "validation_failed" and not result["sql"] and not result["rows"]
    def explode():
        raise RuntimeError("private-provider-raw-message")
    r = post(TestClient(create_app(QueryService(explode))), api_key).json()
    assert r["status"] == "error" and "private-provider" not in json.dumps(r)


def test_provider_missing_still_allows_deterministic_clarification(api_key, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "")
    client = TestClient(create_app())
    assert post(client, api_key, CASES["Q28"]["question"]).json()["status"] == "clarification_required"
    result = post(client, api_key, "How many tracks are there?").json()
    assert result["status"] == "error" and not result["sql"]


def test_empty_result_and_truncation_through_api(api_key):
    empty = TestClient(create_app(service_for("SELECT TrackId FROM Track WHERE TrackId < 0", ["Track"])))
    r = post(empty, api_key, "Find tracks").json()
    assert r["status"] == "completed" and r["rows"] == [] and r["columns"] == ["TrackId"] and r["chart"] is None
    full = TestClient(create_app(service_for("SELECT TrackId FROM Track ORDER BY TrackId", ["Track"])))
    r = post(full, api_key, "List tracks").json()
    assert len(r["rows"]) == 200 and r["truncated"] and r["chart"] is None and "additional rows may exist" in r["answer"]


@contextmanager
def local_server(app):
    """Actual loopback HTTP, scripted model but real ASGI server and SQLite."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
        config = uvicorn.Config(app, log_level="error", access_log=False)
        server = uvicorn.Server(config)
        worker = threading.Thread(target=server.run, kwargs={"sockets": [sock]}, daemon=True)
        worker.start()
        try:
            end = time.monotonic() + 10
            while not server.started and worker.is_alive() and time.monotonic() < end:
                time.sleep(.01)
            if not server.started:
                raise RuntimeError("Local ASGI server failed to start.")
            yield f"http://127.0.0.1:{port}"
        finally:
            server.should_exit = True
            worker.join(timeout=10)


def test_streamlit_app_round_trip_actual_http_and_guarded_db(api_key, monkeypatch):
    with local_server(create_app(demo_service())) as url:
        monkeypatch.setenv("ANALYTICS_API_URL", url)
        result = call_query(DEMO_QUESTION, api_key)
        assert result.rows == GOLD["Q23"]["rows"]
        with pytest.raises(ApiClientError, match="Invalid or missing"):
            call_query(DEMO_QUESTION, "wrong-key")
        at = AppTest.from_file(str(ROOT / "streamlit_app.py"), default_timeout=20).run()
        assert not at.exception
        at.text_input[0].set_value(api_key)
        at.button[0].click().run()
        assert not at.exception
        assert len(at.dataframe) == 1 and at.dataframe[0].value.values.tolist() == GOLD["Q23"]["rows"]
        assert len(at.get("image")) == 1
        assert at.code[0].value.startswith("WITH")
        assert any("174.24" in t.value for t in at.text)
        at.text_area[0].set_value(CASES["Q28"]["question"])
        at.button[0].click().run()
        assert not at.exception and not at.dataframe and not at.code
        assert any("Clarification needed" in w.value for w in at.warning)
        at.text_input[0].set_value("wrong-key")
        at.button[0].click().run()
        assert not at.exception and not at.dataframe
        assert any("Invalid or missing" in e.value for e in at.error)
