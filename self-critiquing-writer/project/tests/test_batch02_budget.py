from datetime import datetime,timezone,timedelta
import pytest
from technical_writer.budget import *
from technical_writer.contracts import digest
from technical_writer.providers import *
from technical_writer.providers import _usage,_credits
from technical_writer.registry import load_pinned_registry
from technical_writer.settings import RunSettings, BudgetLimits
from technical_writer.prompts import RoleRequest

@pytest.fixture
def task(): return load_pinned_registry()["T01"]

class Clock:
    t=0.0
    def __call__(self): return self.t

def model_roles():
    return RolePlan(specs=tuple(ModelSpec(role=r,model="gpt-fixture-2026-01-01",max_input_tokens=24000,max_output_tokens=1500)
        for r in ("actor","critic","revisor","judge","lesson_extractor")))

def book(checked=None, rate=2_000_000, credit=5000):
    return PriceBook(checked_date=checked or datetime.now(timezone.utc).date().isoformat(),
        openai_source="https://openai.com/api/pricing/", tavily_source="https://docs.tavily.com/documentation/api-credits",
        model_rates=(ModelRate(model="gpt-fixture-2026-01-01",input_microusd_per_million=rate,output_microusd_per_million=rate*2),),
        basic_search_credit_microusd=credit)

def live_settings(task):
    return RunSettings(mode="live",authorize_live=True,task_id=task.id,task_fingerprint=task.fingerprint(),approved_cost_cents=20)

def approval(task,settings,roles,pricing,operation):
    return LiveApproval(task_fingerprint=task.fingerprint(),role_plan_digest=digest(roles),price_book_digest=digest(pricing),
        budget_digest=digest(settings.budget),approved_cost_cents=settings.approved_cost_cents,
        operations=(OperationApproval(kind="search",request_digest=search_fingerprint(operation)),))

def test_live_gate_before_credentials(task):
    settings=live_settings(task);roles=model_roles();pricing=book();req=SearchRequest(task=task,query="vector indexes",round=0)
    appr=approval(task,settings,roles,pricing,req)
    with pytest.raises(AdmissionError):ProviderGateway.live(task,settings,roles,pricing,appr,{})
    with pytest.raises(AdmissionError):ProviderGateway.live(task,settings.model_copy(update={"authorize_live":False}),roles,pricing,appr,{})
    with pytest.raises(AdmissionError):ProviderGateway.live(task,settings,roles,pricing,appr.model_copy(update={"price_book_digest":"0"*64}),{})
    old=book((datetime.now(timezone.utc).date()-timedelta(days=31)).isoformat())
    with pytest.raises(BudgetError):ProviderGateway.live(task,settings,roles,old,approval(task,settings,roles,old,req),{})

def test_live_exact_operation_rejects_changed_query_no_provider_attempt(task,monkeypatch):
    settings=live_settings(task);roles=model_roles();pricing=book();req=SearchRequest(task=task,query="vector indexes",round=0)
    # test controlled constructor only; no real requests (autouse network block).
    for name in ("LANGSMITH_API_KEY","LANGCHAIN_API_KEY","OPENAI_BASE_URL","OPENAI_API_BASE","OPENAI_PROXY","TAVILY_PROJECT","TAVILY_ORG_ID","TAVILY_HTTP_PROXY","TAVILY_HTTPS_PROXY","OPENAI_ORG_ID","OPENAI_PROJECT_ID","TAVILY_BASE_URL","LANGSMITH_ENDPOINT","LANGCHAIN_ENDPOINT"):
        monkeypatch.delenv(name,raising=False)
    for name in ("LANGSMITH_TRACING","LANGCHAIN_TRACING","LANGCHAIN_TRACING_V2"):
        monkeypatch.setenv(name,"false")
    gateway=ProviderGateway.live(task,settings,roles,pricing,approval(task,settings,roles,pricing,req),{"OPENAI_API_KEY":"dummy-openai","TAVILY_API_KEY":"dummy-tavily"})
    with pytest.raises(AdmissionError,match="exact_request_not_reviewed"):
        gateway.search(req.model_copy(update={"query":"a changed public topic"}))
    assert gateway.ledger.summary().provider_attempts==0

def test_price_math_and_no_hidden_discount():
    pricing=book(rate=2_000_000,credit=5000)
    assert pricing.cost("model","gpt-fixture-2026-01-01",Units(input_tokens=100,output_tokens=50))==400
    assert pricing.cost("search",None,Units(search_credits=1))==5000
    with pytest.raises(BudgetError):pricing.cost("model","unpriced",Units(input_tokens=1))

def test_cost_cap_before_request(task):
    ledger=UsageLedger("live",BudgetLimits(),cap_cents=1,pricing=book(credit=11000))
    with pytest.raises(BudgetError,match="cost_budget"):ledger.reserve("search",None,None,"0"*64,Units(search_credits=1),0)
    assert not ledger.entries

def test_token_caps_before_request():
    ledger=UsageLedger("offline",BudgetLimits(max_input_tokens=100))
    with pytest.raises(BudgetError,match="token_or_credit_budget"):ledger.reserve("model","actor","scripted-actor","0"*64,Units(input_tokens=101,output_tokens=10))

def test_search_phase_attempt_limit(task):
    g=ProviderGateway.offline(task,RunSettings(budget=BudgetLimits(initial_searches=1)))
    req=SearchRequest(task=task,query="vector index",round=0)
    g.search(req)
    with pytest.raises(BudgetError,match="search_phase"):g.search(req)
    assert g.ledger.summary().attempts_search==1

def test_request_retries_count_and_unknown_usage_reservation(task):
    class Flaky:
        def __init__(self):self.calls=0
        def search(self,request,timeout):
            self.calls+=1
            if self.calls==1:raise ProviderFailure("provider_transient",transient=True)
            return OfflineSearch().search(request,timeout)
    g=ProviderGateway.offline(task);g._search=Flaky()
    out=g.search(SearchRequest(task=task,query="vector indexes",round=0))
    assert not out.empty
    summary=g.ledger.summary()
    assert g._search.calls==2 and summary.attempts_search==2
    assert summary.unknown_attempts==1 and summary.accounted.search_credits==2 and summary.scripted.search_credits==1
    assert summary.provider_attempts==0 and summary.configured_live_cost_microusd is None

def test_permanent_error_no_retry_and_no_exception_leak(task):
    class Broken:
        def search(self,request,timeout):raise RuntimeError("private-secret-value")
    g=ProviderGateway.offline(task);g._search=Broken()
    with pytest.raises(ProviderFailure,match="provider_failure") as err:g.search(SearchRequest(task=task,query="vector indexes",round=0))
    assert "private-secret-value" not in str(err.value)
    assert g.ledger.summary().attempts_search==1 and g.ledger.summary().unknown_attempts==1
    assert "private-secret-value" not in g.ledger.summary().model_dump_json()

def test_retry_budget_consumed_before_second_attempt(task):
    class Flaky:
        def search(self,request,timeout):raise ProviderFailure("provider_transient",transient=True)
    g=ProviderGateway.offline(task,RunSettings(budget=BudgetLimits(initial_searches=1)));g._search=Flaky()
    with pytest.raises(BudgetError):g.search(SearchRequest(task=task,query="vector indexes",round=0))
    assert g.ledger.summary().attempts_search==1

def test_missing_usage_halts(task):
    class Unknown:
        def search(self,request,timeout):return TransportResponse({"results":[]},None)
    g=ProviderGateway.offline(task);g._search=Unknown();req=SearchRequest(task=task,query="vector indexes",round=0)
    with pytest.raises(ProviderFailure,match="usage_missing"):g.search(req)
    assert g.ledger.summary().blocked
    with pytest.raises(BudgetError):g.search(req)
    assert g.ledger.summary().attempts_search==1

def test_malformed_output_with_known_usage_retained(task):
    class Malformed:
        def search(self,request,timeout):return TransportResponse({"results":"bad"},Units(search_credits=1))
    g=ProviderGateway.offline(task);g._search=Malformed()
    with pytest.raises(ProviderFailure,match="invalid_structured"):g.search(SearchRequest(task=task,query="vector indexes",round=0))
    summary=g.ledger.summary()
    assert summary.entries[0].status=="invalid_output" and summary.scripted.search_credits==1

def test_overrun_reported_halts_and_counts_actual():
    l=UsageLedger("live",BudgetLimits(),cap_cents=20,pricing=book())
    r=l.reserve("search",None,None,"0"*64,Units(search_credits=1),0)
    e=l.finish(r,"ok",Units(search_credits=2))
    assert e.status=="budget_overrun" and l.summary().blocked and l.summary().accounted.search_credits==2
    assert l.summary().configured_live_cost_microusd==10000
    with pytest.raises(BudgetError):l.reserve("search",None,None,"0"*64,Units(search_credits=1),0)

def test_request_deadline_and_total_deadline():
    clock=Clock(); l=UsageLedger("offline",BudgetLimits(request_timeout_seconds=3,task_timeout_seconds=5),clock=clock)
    r=l.reserve("search",None,None,"0"*64,Units(search_credits=1),0)
    assert r.timeout==3
    clock.t=4
    assert l.finish(r,"ok",Units(search_credits=1)).status=="deadline"
    with pytest.raises(BudgetError):l.reserve("search",None,None,"0"*64,Units(search_credits=1),0)
    clock=Clock();l=UsageLedger("offline",BudgetLimits(request_timeout_seconds=3,task_timeout_seconds=5),clock=clock)
    clock.t=5
    with pytest.raises(BudgetError,match="task_deadline"):l.reserve("search",None,None,"0"*64,Units(search_credits=1),0)

@pytest.mark.parametrize("raw",[None,{},{"input_tokens":True,"output_tokens":1,"total_tokens":2},{"input_tokens":1,"output_tokens":1,"total_tokens":9}, {"input_tokens":-1,"output_tokens":1,"total_tokens":0}])
def test_malformed_usage(raw):assert _usage(raw) is None

@pytest.mark.parametrize("raw",[None,{},{"credits":True},{"credits":0},{"credits":"1"}])
def test_malformed_credits(raw):assert _credits(raw) is None

def test_valid_usage():assert _usage({"input_tokens":123,"output_tokens":4,"total_tokens":127})==Units(input_tokens=123,output_tokens=4)

def test_inflight_prevents_double_reservation():
    l=UsageLedger("offline",BudgetLimits());r=l.reserve("search",None,None,"0"*64,Units(search_credits=1),0)
    with pytest.raises(BudgetError):l.reserve("search",None,None,"0"*64,Units(search_credits=1),0)
    l.finish(r,"ok",Units(search_credits=1))
    with pytest.raises(BudgetError):l.finish(r,"ok",Units(search_credits=1))

def test_mocked_live_gateway_exact_approval_and_metering(task,monkeypatch):
    """Exercise the admitted live-shaped path using dummy/mock transports only."""
    from technical_writer.fixtures import search_fixture, model_fixture
    from technical_writer.evidence import make_evidence
    from technical_writer.providers import convert_sources, model_fingerprint
    settings=live_settings(task);roles=model_roles();pricing=book()
    req=SearchRequest(task=task,query="vector indexes",round=0)
    fake_payload=search_fixture(task,req.query,req.max_results)
    candidate=convert_sources(req,fake_payload,"live")
    model_request=RoleRequest(task=task,role="actor",round=0,evidence=candidate.records)
    appr=LiveApproval(task_fingerprint=task.fingerprint(),role_plan_digest=digest(roles),
        price_book_digest=digest(pricing),budget_digest=digest(settings.budget),approved_cost_cents=settings.approved_cost_cents,
        operations=(OperationApproval(kind="search",request_digest=search_fingerprint(req)),
                   OperationApproval(kind="model",request_digest=model_fingerprint(model_request,roles.for_role("actor")))))
    for name in ("LANGSMITH_API_KEY","LANGCHAIN_API_KEY","OPENAI_BASE_URL","OPENAI_API_BASE","OPENAI_PROXY","TAVILY_PROJECT","TAVILY_ORG_ID","TAVILY_HTTP_PROXY","TAVILY_HTTPS_PROXY","OPENAI_ORG_ID","OPENAI_PROJECT_ID","TAVILY_BASE_URL","LANGSMITH_ENDPOINT","LANGCHAIN_ENDPOINT"):
        monkeypatch.delenv(name,raising=False)
    for name in ("LANGSMITH_TRACING","LANGCHAIN_TRACING","LANGCHAIN_TRACING_V2"):
        monkeypatch.setenv(name,"false")
    gateway=ProviderGateway.live(task,settings,roles,pricing,appr,{"OPENAI_API_KEY":"dummy-test","TAVILY_API_KEY":"dummy-test"})
    class MockSearch:
        def search(self,request,timeout):return TransportResponse(fake_payload,Units(search_credits=1))
    class MockModel:
        def complete(self,request,spec,timeout):return TransportResponse(model_fixture(request),Units(input_tokens=120,output_tokens=30))
    gateway._search=MockSearch();gateway._models=MockModel()
    with pytest.raises(AdmissionError,match="evidence_not_retrieved"):
        gateway.model(model_request)
    retrieved=gateway.search(req)
    assert retrieved.records==candidate.records
    draft=gateway.model(model_request)
    assert draft.task_id==task.id
    summary=gateway.ledger.summary()
    # These are MOCKED meter values; not a real API invocation or invoice.
    assert summary.provider_attempts==2 and summary.reported_live==Units(input_tokens=120,output_tokens=30,search_credits=1)
    assert summary.configured_live_cost_microusd==5360 and summary.accounted_cost_microusd==5360
    with pytest.raises(AdmissionError,match="exact_request_not_reviewed"):
        gateway.model(model_request.model_copy(update={"max_words":600}))
