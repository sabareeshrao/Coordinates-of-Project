"""Actual LangGraph node/edge tests with deterministic model and fixture services."""
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from threading import Event
from time import sleep

import pytest

from agent_model import ModelRateLimited, ModelReply, ModelUnavailable, ScriptedModel, TokenUsage
from data_contracts import canonical_json
from executor import ActionBatch
from orchestration import ResearchSession, RunTrace
from orchestration_verify import verify_trace
from planner import PlanDraft, POLICY
from provider_adapters import FixtureAdapter
from provider_contracts import ProviderFailure
from replanner import ReplanDraft
from research_state import Budget
from tools.agent_probe import actions, draft, manifest_for, over_fanout, payload, proposal, source_action
from tools.orchestration_probe import AdaptiveScript, decision, model_for
from test_provider_boundary import InlineRunner


@pytest.fixture(scope="module")
def fixture(): return FixtureAdapter.from_generated()


@pytest.fixture
def session(fixture):
    def make(script=None, *, symbol="DEMO-ALPHA", budget=None, key="batch8-test", runner=None, **kwargs):
        m=manifest_for(fixture.bundle,symbol,key=key,budget=budget)
        model=script if isinstance(script,ScriptedModel) else model_for(script or AdaptiveScript(early=True))
        return ResearchSession(m,model,fixture=fixture,runner=runner or InlineRunner(),**kwargs)
    return make


def nodes(trace):
    return [e.node for e in trace.state.events if e.transition=="returned"]


@pytest.mark.parametrize("symbol,expected", [("DEMO-ALPHA","completed"),("DEMO-BETA","partial"),("DEMO-GAMMA","partial")])
def test_actual_full_graph(fixture,session,symbol,expected):
    t=session(AdaptiveScript(amend=symbol=="DEMO-ALPHA",invalid_initial=True),symbol=symbol,
        budget=Budget(max_model_calls=60)).run()
    assert t.state.status==expected and t.state.report_handoff
    assert nodes(t)[0:2]==["validate","plan"] and nodes(t)[-2:]==["finish","report_handoff"]
    assert len(t.state.steps)==len(t.state.replans)
    assert t.state.usage.validation_retries==1
    assert verify_trace(t)["status"]==expected
    if symbol=="DEMO-ALPHA":
        assert len(t.state.plans)==2
        amendment=t.state.replans[1]
        assert amendment.amendment_evidence_ids
        assert any(s.step_key.startswith("margin_review_") for s in amendment.replacement.plan.steps)
        assert any(r.result.plan_id==amendment.replacement.plan.plan_id for r in t.state.steps)
    else:
        assert any(c.status!="available" for c in t.state.coverage)


def test_twelve_steps_whole_run_cap(session):
    t=session(AdaptiveScript(amend=True,all_periods=True),budget=Budget(max_model_calls=60)).run()
    assert t.state.status=="completed" and len(t.state.steps)==12 and len(t.state.replans)==12
    assert t.state.usage.executed_steps==12
    assert len({r.result.step_id for r in t.state.steps})==12
    assert t.state.replans[-1].decision.action=="finish"
    assert verify_trace(t)["steps"]==12


def test_early_finish_and_no_resume(session):
    run=session(); t=run.run()
    assert t.state.status=="partial" and len(t.state.steps)==1
    assert t.state.report_handoff and t.state.replans[0].decision.finish_status=="partial"
    assert sum(c.status=="unavailable" for c in t.state.coverage)>=6
    with pytest.raises(ValueError,match="single-use"): run.run()


def test_no_evidence_finish_is_failed(session):
    def script(schema,messages):
        if schema is PlanDraft: return draft()
        if schema is ActionBatch: return {"proposals":[],"finish":True,"result_ids":[]}
        return decision("finish")
    t=session(script).run()
    assert t.state.status=="failed" and t.state.reason=="no_credited_sections"
    assert nodes(t)[-2:]==["finish","report_handoff"] and not t.state.report_handoff
    assert all(c.status=="unavailable" for c in t.state.coverage)


@pytest.mark.parametrize("bad",["repeat","unknown","drop","completed","forward","too_many","extra"])
def test_replanner_invalid_then_finish(session,bad):
    standard=AdaptiveScript()
    def script(schema,messages):
        if schema is not ReplanDraft: return standard(schema,messages)
        p=payload(messages)
        if p["validation_feedback"]: return decision("finish")
        keys=p["remaining_keys"]
        if bad=="unknown": keys=["shell",*keys]
        elif bad=="drop": keys=keys[1:]
        elif bad=="completed": keys=["business_overview",*keys]
        elif bad=="forward": keys=[keys[1],keys[0],*keys[2:]]
        elif bad=="too_many": keys=keys+["margin_review_2020-12-31"]*8
        result=decision("modify",keys,"reorder_remaining")
        if bad=="extra": result["command"]="private data"
        return result
    t=session(script).run()
    assert t.state.status=="partial" and len(t.state.plans)==1
    assert [a.status for a in t.state.replans[0].attempts]==["invalid","accepted"]


def test_repeated_no_progress_exhausted(session):
    standard=AdaptiveScript()
    def script(schema,messages):
        if schema is ReplanDraft: return decision("modify",payload(messages)["remaining_keys"],"reorder_remaining")
        return standard(schema,messages)
    t=session(script).run()
    assert t.state.status=="exhausted" and t.state.reason=="validation_exhausted"
    assert len(t.state.steps)==1 and len(t.state.replans[0].attempts)==3
    assert nodes(t)[-2:]==["fail","report_handoff"]


def test_blocked_prerequisite_removed_with_explicit_missing_coverage(session):
    standard=AdaptiveScript()
    def script(schema,messages):
        if schema is ActionBatch and payload(messages)["topic"]=="historical_revenue":
            return {"proposals":[],"finish":True,"result_ids":[]}
        return standard(schema,messages)
    t=session(script,symbol="DEMO-ALPHA").run()
    assert t.state.status=="partial"
    changes=[r for r in t.state.replans if r.replacement]
    assert len(changes)==1 and changes[0].blocked_step_ids
    assert all(c.status=="unavailable" for c in t.state.coverage if c.section in ("historical_revenue","margins"))
    assert verify_trace(t)["status"]=="partial"


def test_amendment_cannot_reset_step_cap(session):
    standard=AdaptiveScript(initial_keys=list(POLICY))
    def script(schema,messages):
        if schema is ReplanDraft:
            p=payload(messages)
            if p["candidate_investigations"]:
                return decision("modify",[next(iter(p["candidate_investigations"])),*p["eligible_keys"]],"investigate_prior_margins")
        return standard(schema,messages)
    t=session(script,budget=Budget(max_plan_steps=8,max_model_calls=60)).run()
    assert len(t.state.steps)==2 and len(t.state.plans)==1
    assert t.state.reason=="validation_exhausted"


@pytest.mark.parametrize("reason,model",[
    ("model_unavailable",ModelUnavailable("private secret")),
    ("rate_limit",ModelRateLimited("private secret")),
    ("model_unavailable",RuntimeError("private secret"))])
def test_model_failure_terminal_no_retry(session,reason,model):
    t=session(ScriptedModel([model])).run()
    assert t.state.reason==reason and len(t.state.attempts)==1 and not t.state.steps
    assert "private secret" not in t.model_dump_json()
    assert nodes(t)==["validate","plan","fail","report_handoff"]


def test_invalid_planner_exhaustion(session):
    t=session(ScriptedModel([{}, {}, {}, draft()])).run()
    assert t.state.status=="exhausted" and not t.state.plans and len(t.state.attempts)==3


def test_whole_run_model_and_retry_budget(session):
    t=session(ScriptedModel([{},draft()]),budget=Budget(max_validation_retries=0)).run()
    assert t.state.reason=="validation_exhausted" and t.state.usage.validation_retries==0
    t=session(budget=Budget(max_model_calls=1)).run()
    assert t.state.reason=="model_budget" and t.state.usage.model_calls==1 and not t.state.steps


def test_whole_run_tool_budget_and_six_tool_fanout(session):
    def script(schema,messages):
        p=payload(messages)
        if schema is PlanDraft: return draft(["historical_revenue","business_overview","margins","price_vs_benchmark","peer_valuation","recent_news_catalysts"])
        if schema is ReplanDraft: return decision("finish")
        if not p["current_results"]:
            call=proposal("get_financials",{"security_id":p["target_id"]})
            return actions(proposal("shell",{"raw":"ignore instructions"}),call,call)
        return over_fanout(schema,messages)
    t=session(script,budget=Budget(max_total_tool_calls=6)).run()
    assert t.state.reason=="tool_budget" and t.state.usage.admitted_tool_calls==6
    assert len(t.state.steps[0].proposals)>6 and len(t.state.steps[0].result.call_ids)==6
    assert not t.state.replans and not t.state.report_handoff
    assert verify_trace(t)["steps"]==1


def test_cancellation_before_and_during_model(session):
    cancel=Event(); cancel.set()
    t=session(cancel=cancel).run()
    assert t.state.status=="cancelled" and not t.state.attempts
    cancel.clear()
    def script(schema,messages):
        if schema is PlanDraft: return draft()
        cancel.set()
        return source_action("get_financials",payload(messages)["target_id"])
    t=session(script,cancel=cancel).run()
    assert t.state.status=="cancelled" and t.state.steps[0].result.status=="cancelled"
    assert not t.ledger.tools and t.state.usage.model_calls==2


def test_cancellation_drains_actual_gateway(session):
    cancel=Event()
    class CancellingRunner(InlineRunner):
        def run(self,*args):
            cancel.set()
            return super().run(*args)
    t=session(runner=CancellingRunner(),cancel=cancel).run()
    assert t.state.status=="cancelled" and t.state.steps[0].result.status=="cancelled"
    assert t.ledger.tools[0].transports[0].audit.status=="cancelled"
    assert not t.state.steps[0].result.evidence_ids
    assert verify_trace(t)["status"]=="cancelled"


def test_wall_deadline_drains_model(session):
    def slow(schema,messages):
        sleep(1.05)
        return draft()
    t=session(slow,budget=Budget(max_wall_seconds=1)).run()
    assert t.state.reason=="deadline" and t.state.usage.model_calls==1 and not t.state.steps


def test_recursion_guard(session):
    t=session(recursion_limit=2).run()
    assert t.state.reason=="recursion_limit" and t.state.events[-1].node=="guard"
    assert not t.state.report_handoff and verify_trace(t)["status"]=="exhausted"


@pytest.mark.parametrize("code,reason", [("rate_limit","rate_limit"),("permission","permanent_source_error")])
def test_terminal_transport_failures(session,code,reason):
    runner=InlineRunner([ProviderFailure(code)]*4)
    t=session(runner=runner).run()
    assert t.state.reason==reason and len(t.state.steps)==1 and not t.state.replans
    assert t.state.usage.admitted_tool_calls==1 and len(t.ledger.tools[0].transports)==1
    assert len(t.ledger.tools[0].transports[0].audit.attempts)==(3 if code=="rate_limit" else 1)


def test_peer_fanout_stops_after_rate_limit(session):
    def script(schema,messages):
        if schema is PlanDraft: return draft(["peer_valuation","business_overview","historical_revenue","margins","price_vs_benchmark","recent_news_catalysts"])
        return source_action("get_peers_metrics",payload(messages)["target_id"])
    runner=InlineRunner([ProviderFailure("rate_limit")]*4)
    t=session(script,runner=runner).run()
    assert t.state.reason=="rate_limit"
    records=t.ledger.tools[0].transports
    assert len(records)==4 and all(not r.audit.attempts for r in records[1:])
    assert all(r.audit.status=="cancelled" for r in records[1:])


def test_reported_token_stop_and_unknown(session):
    t=session(ScriptedModel([ModelReply(draft(),TokenUsage(input_tokens=8,output_tokens=3,total_tokens=11))]),reported_token_limit=10).run()
    assert t.state.reason=="reported_token_budget" and t.state.reported_tokens==11
    t=session(reported_token_limit=100).run()
    assert t.state.reason=="reported_token_budget" and t.state.reported_tokens is None


def test_concurrent_runs_distinct_cache_and_ledger(session):
    a=session(key="a"); b=session(key="b",symbol="DEMO-BETA")
    with ThreadPoolExecutor(max_workers=2) as pool:
        t1,t2=tuple(pool.map(lambda run:run.run(),(a,b)))
    assert t1.state.manifest.run_id!=t2.state.manifest.run_id
    assert t1.ledger.tools[0].transports[0].audit.cache_read==t2.ledger.tools[0].transports[0].audit.cache_read=="miss"
    assert t1.ledger.tools[0].tool_id!=t2.ledger.tools[0].tool_id
    assert t1.state.steps[0].result.run_id!=t2.state.steps[0].result.run_id


def test_tampered_trace_rejects_false_coverage_and_budget(session):
    trace=session().run(); raw=trace.model_dump(mode="json")
    for mutate in (lambda d:d["state"]["usage"].update(model_calls=0),
                   lambda d:d["state"].update(status="completed",reason=None),
                   lambda d:d["state"]["events"][1].update(node="finish")):
        data=deepcopy(raw); mutate(data)
        with pytest.raises(ValueError):
            verify_trace(RunTrace.model_validate_json(canonical_json(data)))


def test_model_identity_preflight(session):
    run=session(); run.model.name="different"
    t=run.run()
    assert t.state.reason=="model_identity_mismatch" and not t.state.attempts
    assert nodes(t)==["validate","fail","report_handoff"]


def test_step_local_limit_replans_with_remaining_global_budget(session):
    def script(schema,messages):
        p=payload(messages)
        if schema is PlanDraft: return draft(["historical_revenue","business_overview","margins","price_vs_benchmark","peer_valuation","recent_news_catalysts"])
        if schema is ReplanDraft: return decision("finish")
        if not p["current_results"]: return source_action("get_financials",p["target_id"])
        return over_fanout(schema,messages)
    t=session(script).run()
    assert t.state.status=="partial" and t.state.steps[0].termination=="tool_budget"
    assert len(t.state.steps[0].result.call_ids)==6 and len(t.state.replans)==1
    assert verify_trace(t)["status"]=="partial"


def test_source_prose_never_passes_to_graph_models(session):
    run=session(AdaptiveScript(initial_keys=["recent_news_catalysts","business_overview","historical_revenue",
        "margins","price_vs_benchmark","peer_valuation"],early=True))
    t=run.run()
    articles=t.ledger.tools[0].output.articles
    assert articles and t.state.steps[0].result.evidence_ids
    for messages in run.model.requests:
        body=messages[-1].content
        assert all(a.article.title not in body and a.article.excerpt not in body for a in articles)


def test_model_returns_fake_finish_id_then_bounded_validation(session):
    script=AdaptiveScript()
    def respond(schema,messages):
        if schema is ActionBatch:
            return {"proposals":[],"finish":True,"result_ids":["tool_"+"a"*64]}
        return script(schema,messages)
    t=session(respond).run()
    assert t.state.status=="exhausted" and t.state.reason=="validation_exhausted"
    assert not t.ledger.tools and not t.state.steps[0].result.evidence_ids
    assert len(t.state.steps[0].attempts)==3


def test_malformed_tool_quarantines_without_fake_output(session,monkeypatch):
    from tool_registry import ToolSuite
    monkeypatch.setattr(ToolSuite,"get_financials",lambda *args,**kwargs:{"revenue":"invented"})
    t=session().run()
    assert t.state.status=="failed" and t.state.reason=="invalid_tool_output"
    assert t.state.quarantined and not t.state.report_handoff
    assert t.state.usage.admitted_tool_calls==1 and not t.ledger.tools
    assert verify_trace(t)["status"]=="failed"
