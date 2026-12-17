"""Tests exercise the real pinned SQLite schema and deterministic model fakes."""

import json
import logging
from contextlib import closing

import pytest
import yaml
from pydantic import ValidationError

import evaluate_drafts
import model_client
import schema_context
from contracts import SQLDraft, TableSelection
from db import DEFAULT_DB, SOURCE, connect_readonly, verify_snapshot
from draft_graph import build_draft_graph
from glossary import DEFAULT_GLOSSARY, load_glossary, match_glossary, verify_glossary_columns
from model_client import revalidate_output
from run_gold import load_cases
from schema_context import ANALYTICS_COLUMNS, SchemaPolicyError, build_schema_context, discover_catalog, link_selection, normalize_tables


@pytest.fixture(scope="module")
def catalog():
    return discover_catalog()


@pytest.fixture(scope="module")
def terms():
    return load_glossary()


class FakeModel:
    def __init__(self, tables, draft=None, *, selection=None):
        self.selection = selection if selection is not None else {
            "tables": tables, "reasoning": "Deterministic table choice for a test."
        }
        self.draft = draft if draft is not None else {
            "sql": "SELECT Track.TrackId FROM Track",
            "reasoning": "Scripted draft, not evaluated for answer correctness.",
            "needs_clarification": False, "clarifying_question": None,
        }
        self.selection_prompts = []
        self.generation_prompts = []

    def select(self, messages):
        self.selection_prompts.append(messages)
        if isinstance(self.selection, Exception):
            raise self.selection
        return self.selection

    def generate(self, messages):
        self.generation_prompts.append(messages)
        if isinstance(self.draft, Exception):
            raise self.draft
        return self.draft


def payload(messages):
    return json.loads(messages[-1].content)


def assert_unexecuted(state):
    assert state["sql_validated"] is False
    assert state["result"] is None
    assert state["validation_error"] is None
    assert state["database_error"] is None


def test_glossary_is_verified_against_real_allowed_columns(catalog, terms):
    assert len(terms) == 15
    verify_glossary_columns(terms, catalog)
    matches = {m["id"]: m for m in match_glossary("REVENUE by customer country for active customers", terms)}
    assert set(matches) == {"revenue", "customer_country", "active_customer"}
    assert "SUM(InvoiceLine.UnitPrice * InvoiceLine.Quantity)" in matches["revenue"]["definition"]
    assert matches["customer_country"]["columns"] == ["Customer.Country", "Customer.CustomerId"]
    assert "MAX(Invoice.InvoiceDate)" in matches["active_customer"]["definition"]


def test_synonyms_and_word_boundaries(terms):
    matches = match_glossary("TOTAL-spend, total spend, and spending", terms)
    assert [m["id"] for m in matches] == ["revenue"]
    assert set(matches[0]["matched_phrases"]) == {"total spend", "spending"}
    assert not match_glossary("Revenueish countryside countriesman", terms)


def test_longest_overlapping_phrases_and_multiple_mentions(terms):
    matches = match_glossary("Average revenue per invoice by billing country and customer country", terms)
    assert [m["id"] for m in matches] == ["average_invoice_revenue", "billing_country", "customer_country"]
    assert [m["id"] for m in match_glossary("billing country", terms)] == ["billing_country"]
    assert [m["id"] for m in match_glossary("average revenue per invoice and total revenue", terms)] == [
        "average_invoice_revenue", "revenue"
    ]


def test_unrelated_question_has_no_glossary(terms):
    assert match_glossary("What color is a cloud?", terms) == []


def test_glossary_alias_duplicates_rejected(tmp_path):
    data = yaml.safe_load(DEFAULT_GLOSSARY.read_text())
    data["terms"][1]["keywords"].append("REVENUE")
    path = tmp_path / "duplicate.yaml"
    path.write_text(yaml.safe_dump(data))
    with pytest.raises(ValueError, match="duplicate"):
        load_glossary(path)


def test_glossary_forbidden_column_rejected(catalog, terms):
    bad = terms[0].model_copy(update={"columns": ["Customer.Email"]})
    with pytest.raises(ValueError, match="Unapproved glossary"):
        verify_glossary_columns([bad], catalog)


def test_discovery_only_exposes_verified_approved_tables_and_columns(catalog):
    discovered = {t["name"]: tuple(c["name"] for c in t["columns"]) for t in catalog["tables"]}
    assert discovered == ANALYTICS_COLUMNS
    assert len(discovered) == 10
    assert "Employee" not in discovered
    assert discovered["Customer"] == ("CustomerId", "Country")
    assert discovered["Invoice"] == ("InvoiceId", "CustomerId", "InvoiceDate", "BillingCountry", "Total")
    assert all(f["source_table"] in discovered and f["target_table"] in discovered for f in catalog["foreign_keys"])
    assert all(f["source_column"] in discovered[f["source_table"]] and f["target_column"] in discovered[f["target_table"]] for f in catalog["foreign_keys"])


def test_date_context_is_derived_from_invoice_data(catalog):
    assert catalog["date_context"] == {
        "latest_invoice_timestamp": "2013-12-22 00:00:00", "as_of_date": "2013-12-22",
        "latest_calendar_year": 2013, "previous_calendar_year": 2012,
        "active_window_start_exclusive": "2012-12-22",
    }


def test_table_selection_deduplication_and_multi_hop_fk_linking(catalog):
    original, semantic, bridges, final = link_selection(["artist", "InvoiceLine", "ARTIST"], [], catalog)
    assert original == ["Artist", "InvoiceLine"]
    assert semantic == []
    assert bridges == ["Album", "Track"]
    assert final == ["Artist", "InvoiceLine", "Album", "Track"]


def test_semantic_necessary_tables_and_bridge_are_added(catalog, terms):
    matched = match_glossary("Revenue by customer country", terms)
    original, semantic, bridges, final = link_selection(["Customer"], matched, catalog)
    assert original == ["Customer"]
    assert semantic == ["InvoiceLine"]
    assert bridges == ["Invoice"]
    assert final == ["Customer", "InvoiceLine", "Invoice"]


@pytest.mark.parametrize("bad", ["Employee", "sqlite_master", "main.Track", "Track; DROP TABLE Track", "invented"])
def test_whole_unknown_selection_is_rejected(catalog, bad):
    with pytest.raises(SchemaPolicyError, match="unknown or disallowed"):
        normalize_tables(["Track", bad], catalog)


def test_empty_selection_never_auto_adds_glossary_tables(catalog, terms):
    assert link_selection([], match_glossary("revenue", terms), catalog) == ([], [], [], [])


def test_exact_create_for_unrestricted_selected_table(catalog):
    context = build_schema_context(["Artist"], catalog)[0]
    with closing(connect_readonly()) as conn:
        raw = conn.execute("SELECT sql FROM sqlite_master WHERE name = ?", ("Artist",)).fetchone()[0]
        rows = conn.execute("SELECT ArtistId, Name FROM Artist ORDER BY ArtistId LIMIT 3").fetchall()
    assert context["ddl_origin"] == "exact_source"
    assert context["create_statement"] == raw
    assert context["sample_rows"] == [{"ArtistId": r[0], "Name": r[1]} for r in rows]


def test_private_schema_and_sample_values_are_projected_not_logged(catalog, caplog):
    with caplog.at_level(logging.INFO):
        contexts = build_schema_context(["Customer", "Invoice"], catalog)
    customer, invoice = contexts
    assert customer["ddl_origin"] == invoice["ddl_origin"] == "approved_projection"
    assert set(customer["sample_rows"][0]) == {"CustomerId", "Country"}
    assert set(invoice["sample_rows"][0]) == set(ANALYTICS_COLUMNS["Invoice"])
    for forbidden in ("Employee", "FirstName", "LastName", "Address", "Phone", "Fax", "Email", "SupportRepId", "PostalCode", "BillingCity"):
        assert forbidden not in json.dumps(contexts)
    with closing(connect_readonly()) as conn:
        original = conn.execute("SELECT CustomerId, Country FROM Customer ORDER BY CustomerId LIMIT 3").fetchall()
    assert customer["sample_rows"] == [{"CustomerId": r[0], "Country": r[1]} for r in original]
    assert "Prompt schema tables: Customer, Invoice" in caplog.text
    assert all(str(r[1]) not in caplog.text for r in original)


def test_projection_drops_unselected_fk_endpoints_preserves_composite_pk(catalog):
    item = build_schema_context(["PlaylistTrack"], catalog)[0]
    assert item["ddl_origin"] == "approved_projection"
    assert item["foreign_keys"] == []
    assert 'PRIMARY KEY ("PlaylistId", "TrackId")' in item["create_statement"]
    assert "REFERENCES" not in item["create_statement"]
    assert len(item["sample_rows"]) == 3


def test_full_catalog_samples_are_all_three_or_less_and_no_forbidden_columns(catalog):
    contexts = build_schema_context(list(ANALYTICS_COLUMNS), catalog)
    assert len(contexts) == len(ANALYTICS_COLUMNS)
    for context in contexts:
        allowed = set(ANALYTICS_COLUMNS[context["table"]])
        assert len(context["sample_rows"]) <= 3
        assert all(set(row) == allowed for row in context["sample_rows"])
    assert "SupportRepId" not in json.dumps(contexts)


def test_context_cannot_be_requested_for_denied_table(catalog):
    with pytest.raises(SchemaPolicyError):
        build_schema_context(["Employee"], catalog)


def test_generation_prompt_has_only_selected_schema_and_matched_glossary(caplog):
    model = FakeModel(["Genre", "Customer"])
    with caplog.at_level(logging.INFO):
        state = build_draft_graph(model).invoke({"question": "Compare genre revenue by customer country in the previous year"})
    assert state["status"] == "draft_unvalidated"
    assert_unexecuted(state)
    selector = payload(model.selection_prompts[0])
    assert len(selector["approved_catalog"]) == 10
    assert "schema_context" not in selector and "sample_rows" not in json.dumps(selector)
    generation = payload(model.generation_prompts[0])
    assert set(generation) == {"question", "dialect", "selected_tables", "schema_context", "matching_glossary", "dataset_dates"}
    assert generation["selected_tables"] == ["Genre", "Customer", "InvoiceLine", "Invoice", "Track"]
    assert [m["id"] for m in generation["matching_glossary"]] == ["revenue", "customer_country", "previous_year"]
    assert [c["table"] for c in generation["schema_context"]] == generation["selected_tables"]
    assert "approved_catalog" not in generation and "Employee" not in json.dumps(generation)
    assert "Customer.Email" not in json.dumps(generation)
    assert "Prompt schema tables: Genre, Customer, InvoiceLine, Invoice, Track" in caplog.text
    assert "Compare genre revenue" not in caplog.text
    assert "never SELECT *" in model.generation_prompts[0][0].content
    assert state["date_context"]["latest_calendar_year"] == 2013


@pytest.mark.parametrize("table", ["Employee", "sqlite_master", "Track; SELECT 1", "Unknown"])
def test_unknown_table_stops_graph_before_context_or_generation(table):
    model = FakeModel(["Track", table])
    state = build_draft_graph(model).invoke({"question": "Show tracks"})
    assert state["status"] == "selection_error"
    assert state["selected_tables"] == state["schema_context"] == []
    assert state["attempts"] == 0 and state["sql"] is None
    assert not model.generation_prompts
    assert_unexecuted(state)


def test_empty_selection_is_clarification_only():
    clarification = {"sql": None, "reasoning": "Need a supported metric.", "needs_clarification": True,
                     "clarifying_question": "Which music-store metric do you want?"}
    model = FakeModel([], clarification)
    state = build_draft_graph(model).invoke({"question": "What is the weather?"})
    assert state["status"] == "clarification_required" and state["sql"] is None
    assert payload(model.generation_prompts[0])["schema_context"] == []
    assert_unexecuted(state)
    wrong = build_draft_graph(FakeModel([])).invoke({"question": "What is the weather?"})
    assert wrong["status"] == "generation_error" and wrong["sql"] is None


@pytest.mark.parametrize("question", ["", " " * 5, "x" * 4001])
def test_invalid_question_never_calls_model(question):
    model = FakeModel(["Track"])
    state = build_draft_graph(model).invoke({"question": question})
    assert state["status"] == "context_error"
    assert not model.selection_prompts and not model.generation_prompts


@pytest.mark.parametrize("draft", [
    {"sql": "SELECT 1", "reasoning": "Conflicting", "needs_clarification": True, "clarifying_question": "Which?"},
    {"sql": None, "reasoning": "Missing SQL", "needs_clarification": False, "clarifying_question": None},
    {"sql": "SELECT 1", "reasoning": "Wrong boolean", "needs_clarification": "false", "clarifying_question": None},
    {"sql": "SELECT 1", "reasoning": "Extra", "needs_clarification": False, "clarifying_question": None, "execute": True},
    {"sql": " ", "reasoning": "Blank query", "needs_clarification": False, "clarifying_question": None},
    {"sql": None, "reasoning": "Blank question", "needs_clarification": True, "clarifying_question": " "},
])
def test_malformed_or_conflicting_model_outputs_stop(draft):
    model = FakeModel(["Track"], draft)
    state = build_draft_graph(model).invoke({"question": "How many tracks?"})
    assert state["status"] == "generation_error"
    assert state["sql"] is None and state["attempts"] == 1
    assert_unexecuted(state)


def test_revalidate_bypassed_pydantic_construction():
    invalid = SQLDraft.model_construct(sql="SELECT 1", reasoning="wrong", needs_clarification=True, clarifying_question="Which?")
    with pytest.raises(ValidationError):
        revalidate_output(SQLDraft, invalid)


def test_malformed_selection_and_provider_failure_do_not_leak_errors(caplog):
    malformed = FakeModel([], selection={"tables": "Track", "reasoning": "Wrong type"})
    state = build_draft_graph(malformed).invoke({"question": "tracks"})
    assert state["status"] == "selection_error" and not malformed.generation_prompts
    failing = FakeModel([], selection=RuntimeError("sensitive_provider_payload"))
    state = build_draft_graph(failing).invoke({"question": "tracks"})
    assert state["status"] == "selection_error"
    assert "sensitive_provider_payload" not in caplog.text + state["error"]


def test_generated_sql_never_reaches_sqlite_even_if_destructive(monkeypatch):
    seen = []
    original = schema_context.connect_readonly
    def traced(path):
        conn = original(path)
        conn.set_trace_callback(seen.append)
        return conn
    monkeypatch.setattr(schema_context, "connect_readonly", traced)
    destructive = {"sql": "DROP TABLE Customer /*UNVALIDATED_CANDIDATE*/", "reasoning": "A deliberately unsafe fake.",
                   "needs_clarification": False, "clarifying_question": None}
    model = FakeModel(["Customer"], destructive)
    graph = build_draft_graph(model)
    state = graph.invoke({"question": "Do something unsafe", "sql_validated": True, "result": {"rows": []}})
    assert state["status"] == "draft_unvalidated" and "UNVALIDATED_CANDIDATE" in state["sql"]
    assert seen and all("UNVALIDATED_CANDIDATE" not in s and "DROP TABLE" not in s for s in seen)
    assert all("SELECT *" not in s.upper() for s in seen)
    assert verify_snapshot() == SOURCE["sha256"]
    assert_unexecuted(state)


EASY = [(case["question"], table) for case, table in zip(load_cases()[:10], [
    "Track", "Invoice", "Customer", "Track", "Track", "Track", "Track", "InvoiceLine", "Artist", "Album"
], strict=True)]


@pytest.mark.parametrize("question,table", EASY)
def test_each_easy_case_flows_with_scripted_structural_output(question, table):
    # Scripted SQL is intentionally not a model answer or execution-accuracy test.
    first_column = ANALYTICS_COLUMNS[table][0]
    model = FakeModel([table], {"sql": f"SELECT {table}.{first_column} FROM {table}",
                                "reasoning": "Structural test only.", "needs_clarification": False,
                                "clarifying_question": None})
    state = build_draft_graph(model).invoke({"question": question})
    assert state["status"] == "draft_unvalidated"
    assert len(model.selection_prompts) == len(model.generation_prompts) == 1
    assert state["attempts"] == 1
    assert table in state["selected_tables"]
    assert payload(model.generation_prompts[0])["question"] == question
    assert "gold_sql" not in model.generation_prompts[0][-1].content
    assert_unexecuted(state)


@pytest.mark.parametrize("case", load_cases()[-3:], ids=lambda c: c["id"])
def test_three_ambiguities_use_clarifying_shape_with_scripted_fakes(case):
    model = FakeModel(["Customer"], {"sql": None, "reasoning": "Metric or period is undefined.",
                                    "needs_clarification": True, "clarifying_question": case["expected_clarification"]})
    state = build_draft_graph(model).invoke({"question": case["question"]})
    assert state["status"] == "clarification_required"
    assert state["clarifying_question"] == case["expected_clarification"]
    assert state["sql"] is None
    assert_unexecuted(state)


def test_provider_adapter_configures_two_strict_structured_calls(monkeypatch):
    requests = []
    class StubLLM:
        def __init__(self, **kwargs):
            assert kwargs["max_retries"] == 0
            assert kwargs["base_url"] == "https://api.openai.com/v1"

        def with_structured_output(self, schema, **kwargs):
            requests.append((schema, kwargs))
            class Stub:
                def invoke(self, _messages):
                    if schema is TableSelection:
                        return {"tables": ["Track"], "reasoning": "Scripted"}
                    return {"sql": "SELECT Track.TrackId FROM Track", "reasoning": "Scripted",
                            "needs_clarification": False, "clarifying_question": None}
            return Stub()
    monkeypatch.setattr(model_client, "configure_provider_environment", lambda: True)
    monkeypatch.setattr(model_client, "ChatOpenAI", StubLLM)
    adapter = model_client.OpenAIDraftModel("fake-model")
    assert requests == [(TableSelection, {"method": "json_schema", "strict": True}),
                        (SQLDraft, {"method": "json_schema", "strict": True})]
    assert adapter.select([]).tables == ["Track"]
    assert not adapter.generate([]).needs_clarification


def test_live_probe_has_ten_ids_and_no_key_means_no_provider(monkeypatch, tmp_path):
    monkeypatch.setattr(evaluate_drafts, "configure_provider_environment", lambda: False)
    def unexpected():
        raise AssertionError("Provider must not be instantiated without credentials")
    monkeypatch.setattr(evaluate_drafts, "OpenAIDraftModel", unexpected)
    out = tmp_path / "probe.json"
    report = evaluate_drafts.run_probe(out)
    assert report["case_ids"] == list(evaluate_drafts.EASY_IDS)
    assert report["status"] == "blocked" and report["results"] == []
    assert report["execution_accuracy"] is None
    assert json.loads(out.read_text()) == report


def test_parse_only_diagnostic_is_not_execution():
    assert evaluate_drafts.syntax_diagnostic("SELECT 1") is True
    assert evaluate_drafts.syntax_diagnostic("DROP TABLE Track") is False
    assert evaluate_drafts.syntax_diagnostic("SELECT 1; SELECT 2") is False
    assert evaluate_drafts.syntax_diagnostic(None) is None


def test_bad_glossary_yaml_fails_before_provider(tmp_path):
    bad = tmp_path / "bad-glossary.yaml"
    bad.write_text("terms: [unclosed")
    model = FakeModel(["Track"])
    state = build_draft_graph(model, glossary_path=bad).invoke({"question": "How many tracks?"})
    assert state["status"] == "context_error"
    assert state["sql"] is None and not model.selection_prompts and not model.generation_prompts


def test_generation_provider_failure_stays_unvalidated_and_sanitized(caplog):
    model = FakeModel(["Track"], RuntimeError("sensitive_generation_payload"))
    state = build_draft_graph(model).invoke({"question": "How many tracks?"})
    assert state["status"] == "generation_error"
    assert state["attempts"] == 1 and state["sql"] is None
    assert "sensitive_generation_payload" not in caplog.text + state["error"]
    assert_unexecuted(state)


def test_parse_diagnostic_handles_unterminated_string():
    assert evaluate_drafts.syntax_diagnostic("SELECT 'unterminated") is False


def test_revenue_metric_survives_artist_question_and_easy_synonyms(terms):
    # The longer artist alias must not consume a separate revenue metric.
    assert [m["id"] for m in match_glossary(
        "Who are the five artists with the highest total revenue?", terms
    )] == ["revenue"]
    assert [m["id"] for m in match_glossary("How many tracks are in the catalog?", terms)] == [
        "catalog_track_count"
    ]
    assert [m["id"] for m in match_glossary("How many total units were purchased?", terms)] == [
        "units_sold"
    ]
