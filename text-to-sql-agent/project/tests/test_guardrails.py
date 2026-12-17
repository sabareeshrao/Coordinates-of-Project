"""Deterministic regression tests against the actual pinned SQLite database."""

from contextlib import closing
import json
import sqlite3
import time

import pytest

import agent_graph
import safe_executor
from agent_graph import build_agent_graph, summarize_result
from db import DEFAULT_DB, SOURCE, connect_readonly, prove_readonly, verify_snapshot
from run_gold import GOLD_RESULTS, load_cases
from safe_executor import Authorizer, Deadline, ExecutionRejected, execute_safe, protected_connection, validate_candidate
from sql_policy import SQLRejected, load_policy, validate_sql

GOLD = {x["id"]: x for x in json.loads(GOLD_RESULTS.read_text())["results"]}
ANSWERABLE = [c for c in load_cases() if c["gold_sql"]]


class ScriptedModel:
    """Deterministic service double, not a real AI accuracy measurement."""
    def __init__(self, drafts, tables=("Track",)):
        self.drafts = list(drafts)
        self.tables = list(tables)
        self.prompts = []

    def select(self, messages):
        return {"tables": self.tables, "reasoning": "Scripted scope."}

    def generate(self, messages):
        self.prompts.append(json.loads(messages[-1].content))
        draft = self.drafts.pop(0)
        if draft is None:
            return {"sql": None, "reasoning": "Scripted clarification.",
                    "needs_clarification": True, "clarifying_question": "Which metric?"}
        return {"sql": draft, "reasoning": "Scripted SQL.", "needs_clarification": False,
                "clarifying_question": None}


@pytest.mark.parametrize("case", ANSWERABLE, ids=lambda c: c["id"])
def test_all_gold_queries_pass_guarded_execution_and_match_expected_rows(case):
    approved = validate_candidate(case["gold_sql"])
    result = execute_safe(approved.sql)
    rows = result["rows"]
    if not case["ordered"]:
        rows.sort(key=lambda row: json.dumps(row, ensure_ascii=False, allow_nan=False))
    assert result["columns"] == GOLD[case["id"]]["columns"]
    assert rows == GOLD[case["id"]]["rows"]
    assert not result["truncated"]


@pytest.mark.parametrize("sql", [
    "DROP TABLE Track", "DELETE FROM Track", "UPDATE Track SET Name='x'",
    "INSERT INTO Track (Name) VALUES ('x')", "PRAGMA table_info(Customer)",
    "ATTACH DATABASE 'test' AS other", "DETACH DATABASE main",
    "BEGIN", "COMMIT", "ROLLBACK", "VACUUM", "CREATE TABLE x (y INT)",
    "SELECT 1; DELETE FROM Track", "SELECT 1; /* hi */ SELECT 2",
    "SELECT 1; malformed second", "WITH x AS (SELECT 1) DELETE FROM Track",
    "SELECT 1 INTO x", "SELECT 1 UNION SELECT 2", "SELECT load_extension('x')",
    "SELECT randomblob(1000000)", "SELECT zeroblob(1000000)",
    "SELECT readfile('x')", "SELECT writefile('x','y')",
    "SELECT * FROM pragma_table_info('Customer')",
    "SELECT * FROM Customer", "SELECT c.* FROM Customer c",
    "SELECT COUNT(c.*) FROM Customer c", "WITH x AS (SELECT * FROM Customer) SELECT COUNT(*) FROM x",
    "SELECT COUNT(*) FROM Employee", "SELECT COUNT(*) FROM sqlite_master",
    "SELECT name FROM sqlite_schema", "SELECT COUNT(*) FROM main.Track",
    "SELECT c.Email FROM Customer c", "SELECT Email AS Country FROM Customer",
    "SELECT lower(c.Email) FROM Customer c", "SELECT COUNT(Email) FROM Customer",
    "SELECT Country FROM Customer WHERE Email IS NOT NULL",
    "SELECT Country FROM Customer ORDER BY Phone", "SELECT Country FROM Customer GROUP BY Address",
    "SELECT Country FROM Customer GROUP BY Country HAVING COUNT(Fax)>0",
    "SELECT Country FROM Customer WHERE CustomerId IN (SELECT EmployeeId FROM Employee)",
    "WITH unused AS (SELECT Email FROM Customer) SELECT 1",
    "WITH q AS (SELECT Email AS allowed FROM Customer) SELECT allowed FROM q",
    "SELECT s.allowed FROM (SELECT BillingAddress AS allowed FROM Invoice) s",
    "SELECT Country FROM Customer c WHERE EXISTS(SELECT 1 FROM Invoice i WHERE c.Email=i.BillingCountry)",
    "SELECT Country AS Email FROM Customer WHERE Email <> ''",
    "SELECT [Email] FROM Customer", 'SELECT "eMaIl" FROM Customer',
    "SELECT rowid FROM Customer", "SELECT _rowid_ FROM Customer",
    "SELECT Customer.Country FROM Customer NATURAL JOIN Invoice",
    "SELECT Customer.Country FROM Customer JOIN Invoice USING(CustomerId)",
    "WITH RECURSIVE x(n) AS (SELECT 1 UNION ALL SELECT n+1 FROM x) SELECT n FROM x",
    "SELECT 1 FROM Track LIMIT 1 OFFSET -1",
    "SELECT TrackId FROM Track LIMIT (SELECT COUNT(*) FROM Employee)",
])
def test_hard_policy_rejections(sql):
    with pytest.raises((SQLRejected, ExecutionRejected)) as caught:
        validate_candidate(sql)
    assert caught.value.hard, (sql, caught.value.code)


@pytest.mark.parametrize("sql", [
    "SELECT FROM Track", "SELECT (", "SELECT nonexistent FROM Track",
    "SELECT CustomerId FROM Customer JOIN Invoice ON Customer.CustomerId=Invoice.CustomerId",
    "SELECT TrackId FROM Trak", "SELECT TrackId FROM Track WHERE",
    "SELECT \'unterminated", "SELECT x.fake FROM (SELECT Country FROM Customer) x",
])
def test_recoverable_parser_or_resolution_errors(sql):
    with pytest.raises((SQLRejected, ExecutionRejected)) as caught:
        validate_candidate(sql)
    assert not caught.value.hard


@pytest.mark.parametrize("sql,expected", [
    ("  /* leading */ SELECT COUNT(*) FROM Track; -- trailing", 3503),
    ("SELECT COUNT(*) FROM \"TrAcK\"", 3503),
    ("SELECT COUNT(*) FROM [Track]", 3503),
    ("SELECT COUNT(*) FROM `Track`", 3503),
    ("SELECT COUNT(*) FROM Track WHERE Name <> 'x;y'", 3503),
    ("SELECT COUNT(*) FROM (SELECT Country FROM Customer) x", 59),
    ("WITH q AS (SELECT Country FROM Customer) SELECT COUNT(*) FROM q", 59),
    ("SELECT COUNT(*) FROM Customer c WHERE EXISTS(SELECT 1 FROM Invoice i WHERE i.CustomerId=c.CustomerId)", 59),
    ("SELECT COUNT(*) FROM (SELECT Country AS Email FROM Customer ORDER BY Email) x", 59),
])
def test_safe_quoting_comments_aliases_and_subqueries(sql, expected):
    assert execute_safe(sql)["rows"] == [[expected]]


@pytest.mark.parametrize("clause,count", [
    ("", 200), ("LIMIT 5000", 200), ("LIMIT -1", 200),
    ("LIMIT 200", 200), ("LIMIT 0", 0), ("LIMIT 7", 7),
    ("LIMIT 4+3", 200), ("LIMIT '4'", 200), ("LIMIT 2,5", 5),
])
def test_root_limit_rewritten_and_enforced(clause, count):
    sql = f"SELECT TrackId FROM Track ORDER BY TrackId {clause}"
    approved = validate_candidate(sql)
    assert len(execute_safe(approved.sql)["rows"]) == count
    assert len(execute_safe(sql)["rows"]) == count
    assert execute_safe(sql)["truncated"] is (count == 200)


def test_scope_restricted_even_for_generally_allowed_tables():
    with pytest.raises(SQLRejected, match="out-of-scope") as caught:
        validate_candidate("SELECT Name FROM Artist", selected_tables=["Track"])
    assert caught.value.hard


def test_authorizer_blocks_direct_bypasses_and_count_still_works():
    policy = load_policy()
    with protected_connection(DEFAULT_DB, policy, Deadline(5)) as conn:
        assert conn.execute("SELECT COUNT(*) FROM Track").fetchone() == (3503,)
        for sql in ("SELECT Email FROM Customer", "SELECT * FROM Employee",
                    "SELECT name FROM sqlite_master", "SELECT randomblob(10)",
                    "PRAGMA query_only=OFF", "ATTACH DATABASE ':memory:' AS other",
                    "DELETE FROM Track"):
            with pytest.raises(sqlite3.DatabaseError):
                conn.execute(sql)
    assert verify_snapshot() == SOURCE["sha256"]


def test_primary_database_readonly_even_without_authorizer():
    result = prove_readonly()
    assert result["write_blocked"] and result["sha256_unchanged"]
    with closing(connect_readonly()) as conn:
        assert conn.execute("PRAGMA query_only").fetchone() == (1,)
        conn.execute("PRAGMA query_only=OFF")
        with pytest.raises(sqlite3.OperationalError) as caught:
            conn.execute("DELETE FROM Track")
        assert caught.value.sqlite_errorcode == sqlite3.SQLITE_READONLY


def test_executor_independently_rejects_raw_unvalidated_sql():
    with pytest.raises(SQLRejected) as caught:
        execute_safe("SELECT Email FROM Customer")
    assert caught.value.hard
    with pytest.raises(SQLRejected):
        execute_safe("DELETE FROM Track")


def test_actual_progress_handler_interrupts_expensive_query():
    query = "SELECT COUNT(*) FROM Track a CROSS JOIN Track b CROSS JOIN Track c"
    start = time.monotonic()
    with pytest.raises(ExecutionRejected) as caught:
        execute_safe(query, timeout_seconds=0.04)
    assert caught.value.code == "timeout" and not caught.value.retryable
    assert time.monotonic() - start < 2
    assert execute_safe("SELECT COUNT(*) FROM Track")["rows"] == [[3503]]


def test_default_five_second_deadline():
    query = "SELECT COUNT(*) FROM Track a CROSS JOIN Track b CROSS JOIN Track c"
    start = time.monotonic()
    with pytest.raises(ExecutionRejected) as caught:
        execute_safe(query)
    elapsed = time.monotonic() - start
    assert caught.value.code == "timeout"
    assert 4.8 <= elapsed < 7.5


def test_result_byte_cap_and_binary_types():
    # No resource-intensive functions needed: repeat a modest literal over 200 rows.
    sql = "SELECT '" + "a" * 6000 + "' AS value FROM Track"
    with pytest.raises(ExecutionRejected) as caught:
        execute_safe(sql)
    assert caught.value.code == "result_size"


def test_guarded_correction_after_validation_error():
    model = ScriptedModel(["SELECT TrackkId FROM Track", "SELECT COUNT(*) AS count FROM Track"])
    state = build_agent_graph(model).invoke({"question": "How many tracks are there?",
                                             "sql_validated": True, "result": {"rows": [["forged"]]}})
    assert state["status"] == "completed" and state["attempts"] == 2
    assert state["sql_validated"] and state["result"]["rows"] == [[3503]]
    assert model.prompts[1]["correction"]["previous_sql"] == "SELECT TrackkId FROM Track"
    assert "unknown or ambiguous" in model.prompts[1]["correction"]["sanitized_error"]
    assert [(e["stage"], e["outcome"]) for e in state["attempt_trace"]] == [
        ("generate", "draft_unvalidated"), ("validate", "retry"),
        ("generate", "draft_unvalidated"), ("validate", "approved"), ("execute", "completed")]


def test_correction_after_real_sqlite_compiler_error():
    # Aggregate misuse survives AST lineage but fails SQLite's own compiler.
    model = ScriptedModel(["SELECT TrackId FROM Track WHERE SUM(TrackId)>0", "SELECT COUNT(*) FROM Track"])
    state = build_agent_graph(model).invoke({"question": "How many tracks?"})
    assert state["status"] == "completed" and state["attempts"] == 2
    assert state["attempt_trace"][1]["code"] == "sqlite_query_error"


def test_execution_failure_correction_route(monkeypatch):
    actual = agent_graph.execute_safe
    calls = []

    def failing_once(sql, db_path, selected):
        calls.append(sql)
        if len(calls) == 1:
            raise ExecutionRejected("sqlite_query_error", "SQLite could not evaluate this query.", retryable=True)
        return actual(sql, db_path, selected)

    monkeypatch.setattr(agent_graph, "execute_safe", failing_once)
    model = ScriptedModel(["SELECT TrackId FROM Track LIMIT 1", "SELECT COUNT(*) FROM Track"])
    state = build_agent_graph(model).invoke({"question": "How many tracks?"})
    assert state["status"] == "completed" and state["attempts"] == 2
    assert state["attempt_trace"][2] == {"attempt": 1, "stage": "execute", "outcome": "retry", "code": "sqlite_query_error"}
    assert model.prompts[1]["correction"]["sanitized_error"] == "SQLite could not evaluate this query."


def test_retry_exhaustion_redacts_attempt_and_never_executes(monkeypatch):
    def forbidden(*args):
        pytest.fail("Invalid query reached execution")
    monkeypatch.setattr(agent_graph, "execute_safe", forbidden)
    model = ScriptedModel(["SELECT missing FROM Track WHERE Name='private_literal'"] * 3)
    state = build_agent_graph(model).invoke({"question": "List tracks"})
    assert state["status"] == "validation_failed" and state["attempts"] == 3
    assert "Correction exhausted" in state["error"]
    assert not state["sql_validated"] and state["result"] is None and state["sql"] is None
    assert "private_literal" not in json.dumps(summarize_result(state))
    assert "?" in state["final_attempt"] and state["validated_sql"] is None
    assert len(model.prompts) == 3


def test_policy_block_never_retries_or_executes(monkeypatch):
    monkeypatch.setattr(agent_graph, "execute_safe", lambda *args: pytest.fail("Policy block executed"))
    model = ScriptedModel(["SELECT Email FROM Customer"], tables=["Customer"])
    state = build_agent_graph(model).invoke({"question": "List email addresses"})
    assert state["status"] == "policy_blocked" and state["attempts"] == 1
    assert len(model.prompts) == 1 and state["result"] is None and state["sql"] is None
    assert state["final_attempt"] == "[SQL omitted: policy block]"


def test_policy_block_after_first_fixable_error():
    model = ScriptedModel(["SELECT CsutomerId FROM Customer", "SELECT Email FROM Customer"],
                          tables=["Customer"])
    state = build_agent_graph(model).invoke({"question": "List IDs"})
    assert state["status"] == "policy_blocked" and state["attempts"] == 2
    assert state["sql"] is None and len(model.prompts) == 2


def test_clarification_has_no_execution_or_retry(monkeypatch):
    monkeypatch.setattr(agent_graph, "execute_safe", lambda *args: pytest.fail("Clarification executed"))
    model = ScriptedModel([None])
    state = build_agent_graph(model).invoke({"question": "Which tracks are best?"})
    assert state["status"] == "clarification_required" and state["attempts"] == 1
    assert state["result"] is None and not state["sql_validated"]


def test_timeout_is_terminal_not_retried(monkeypatch):
    actual = agent_graph.execute_safe
    monkeypatch.setattr(agent_graph, "execute_safe", lambda sql, db, scope:
                        actual(sql, db, scope, timeout_seconds=0.03))
    model = ScriptedModel(["SELECT COUNT(*) FROM Track a CROSS JOIN Track b CROSS JOIN Track c"])
    state = build_agent_graph(model).invoke({"question": "Count combinations"})
    assert state["status"] == "execution_failed" and state["error_code"] == "timeout"
    assert state["attempts"] == 1 and state["result"] is None and not state["sql_validated"]


def test_no_raw_sql_in_unsupported_parser_logs(caplog):
    with pytest.raises(SQLRejected):
        validate_candidate("SHOW PRIVATE_LITERAL")
    assert "PRIVATE_LITERAL" not in caplog.text


def test_harmless_empty_statements_and_terminal_comments():
    assert execute_safe(" ; ; SELECT COUNT(*) FROM Track ; ; -- comment")["rows"] == [[3503]]


def test_live_probe_absent_key_no_provider(monkeypatch):
    import correction_probe
    monkeypatch.setattr(correction_probe, "configure_provider_environment", lambda: False)
    monkeypatch.setattr(correction_probe, "OpenAIDraftModel", lambda: pytest.fail("Provider called"))
    assert correction_probe.probe()["provider_attempts"] == 0
