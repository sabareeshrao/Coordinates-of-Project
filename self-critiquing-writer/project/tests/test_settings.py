import pytest
from pydantic import ValidationError

from technical_writer.registry import load_pinned_registry
from technical_writer.settings import BudgetLimits, RunSettings, preflight


class NoRead(dict):
    def get(self, *args, **kwargs):
        raise AssertionError("preflight checked secret/setting before authorization")


def exact_settings(**changes):
    values = dict(
        mode="live", authorize_live=True, task_id="T01",
        task_fingerprint=load_pinned_registry()["T01"].fingerprint(), approved_cost_cents=40,
    )
    values.update(changes)
    return RunSettings(**values)


def test_offline_default_does_not_read_environment():
    result = preflight(RunSettings(), NoRead(OPENAI_API_KEY="fake", MODE="live"))
    assert result.status == "offline_ready" and result.provider_calls == 0
    assert result.network_enabled is False


def test_offline_keys_cannot_enable_live():
    assert preflight(RunSettings(authorize_live=True), NoRead()).mode == "offline"


@pytest.mark.parametrize("changes, blocker", [
    ({"authorize_live": False}, "explicit_live_authorization_required"),
    ({"approved_cost_cents": None}, "explicit_cost_cap_required"),
    ({"budget": BudgetLimits(max_cost_cents=20)}, "explicit_cost_cap_required"),
    ({"task_id": "T20"}, "exact_pinned_public_task_required"),
    ({"task_id": "arbitrary"}, "exact_pinned_public_task_required"),
    ({"task_fingerprint": "0"*64}, "exact_pinned_public_task_required"),
])
def test_invalid_live_requires_nonsecret_checks_first(changes, blocker):
    result = preflight(exact_settings(**changes), NoRead())
    assert result.status == "pending" and blocker in result.blockers
    assert result.provider_calls == 0 and not result.network_enabled


def test_no_keys_reports_pending_after_valid_admission():
    result = preflight(exact_settings(), {})
    assert result.status == "pending"
    assert result.blockers == ("missing_OPENAI_API_KEY", "missing_TAVILY_API_KEY")


@pytest.mark.parametrize("name", ["LANGSMITH_TRACING", "LANGCHAIN_TRACING_V2", "LANGCHAIN_TRACING"])
def test_tracing_opt_in_blocks(name):
    result = preflight(exact_settings(), {"OPENAI_API_KEY":"dummy-one", "TAVILY_API_KEY":"dummy-two", name:"1"})
    assert "external_tracing_must_be_disabled" in result.blockers


@pytest.mark.parametrize("name", ["OPENAI_BASE_URL", "OPENAI_API_BASE", "TAVILY_BASE_URL", "LANGSMITH_ENDPOINT", "LANGCHAIN_ENDPOINT"])
def test_endpoint_override_blocks(name):
    result = preflight(exact_settings(), {"OPENAI_API_KEY":"dummy-one", "TAVILY_API_KEY":"dummy-two", name:"https://example.test"})
    assert "provider_endpoint_override_not_allowed" in result.blockers


def test_config_ready_is_not_network_permission_and_does_not_leak_tokens():
    result = preflight(exact_settings(), {"OPENAI_API_KEY":"dummy-one", "TAVILY_API_KEY":"dummy-two"})
    assert result.status == "configuration_ready"
    assert result.provider_calls == 0 and result.network_enabled is False
    assert "dummy" not in result.model_dump_json()


@pytest.mark.parametrize("changes", [
    {"max_revisions":4}, {"initial_searches":4}, {"searches_per_revision":4},
    {"max_search_calls":10}, {"max_results_per_search":0}, {"max_embedding_attempts":13},
    {"max_model_attempts":25}, {"max_retries_per_operation":2}, {"max_input_tokens":True},
    {"max_output_tokens":20001}, {"max_draft_words":701}, {"request_timeout_seconds":31},
    {"request_timeout_seconds":30,"task_timeout_seconds":20},
    {"max_cost_cents":201}, {"max_cost_cents":0}, {"unexpected_limit":100},
])
def test_budget_bounds(changes):
    with pytest.raises(ValidationError):
        BudgetLimits(**changes)


def test_can_select_lower_budget():
    limits = BudgetLimits(max_revisions=1, initial_searches=2, searches_per_revision=1,
                          max_search_calls=3, max_cost_cents=20)
    assert limits.max_search_calls == 3
