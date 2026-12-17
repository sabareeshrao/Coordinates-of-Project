"""Executed graph, provenance, measurement, guard and live-shaped mock regression."""
from datetime import datetime, timezone, timedelta
import json
from statistics import mean
import pytest
from pydantic import ValidationError
from technical_writer.budget import ModelSpec, RolePlan, ModelRate, EmbeddingRate, PriceBook, ProviderFailure
from technical_writer.contracts import Units, digest
from technical_writer.embeddings import EmbeddingSpec
from technical_writer.experiment import *
from technical_writer.experiment_metrics import *
from technical_writer.experiment_live import *
from technical_writer.graph import run_writer
from technical_writer.fixtures import model_fixture, search_fixture
from technical_writer.judge_fixtures import IndependentOfflineJudge
from technical_writer.memory_store import MemoryConfig
from technical_writer.prompts import RoleRequest, convert_output
from technical_writer.providers import (TransportResponse, LiveApproval, OperationApproval, SearchRequest,
                         convert_sources, model_fingerprint, search_fingerprint)

TASKS=load_pinned_registry()


@pytest.fixture(scope="module")
def actual():
    p=make_offline_plan()
    runs,frozen=run_offline_experiment(p)
    return p,runs,frozen,summarize(p,runs,frozen)


def test_plan_frozen_and_full_scope():
    p=make_offline_plan()
    assert len(p.schedule)==70 and len({s.key for s in p.schedule})==70
    assert p==ExperimentPlan.model_validate_json(p.model_dump_json())
    assert p.fingerprint==make_offline_plan().fingerprint
    with pytest.raises(ValidationError):p.seed=3


@pytest.mark.parametrize("mutation",["schedule","source","rubric","live_mislabeled","round_cap","mode","judge_model"])
def test_invalid_plan(mutation):
    p=make_offline_plan();x=p.model_dump(mode="json")
    if mutation=="schedule":x["schedule"][0],x["schedule"][1]=x["schedule"][1],x["schedule"][0]
    elif mutation=="source":x["source"][0]["sha256"]="0"*64
    elif mutation=="rubric":x["rubric_sha256"]="0"*64
    elif mutation=="round_cap":x["budget"]["max_revisions"]=2
    elif mutation=="mode":x["mode"]="live"
    elif mutation=="judge_model":x["judge_model"]["model"]="gpt-arbitrary"
    else:x["provenance"]="provider_reported_not_human_verified"
    with pytest.raises(ValidationError):ExperimentPlan.model_validate(x)


@pytest.mark.parametrize("task",tuple(TASKS))
def test_actual_normal_forced_shared_prefix(task,actual):
    p,runs,frozen,m=actual
    a=next(r for r in runs if r.manifest.slot.key==f"normal:{task}")
    b=next(r for r in runs if r.manifest.slot.key==f"forced:{task}")
    x,y=a.graph.report,b.graph.report
    assert len(x.drafts)==2 and len(y.drafts)==4 and y.stop_reason=="revision_cap"
    assert x.drafts==y.drafts[:2] and x.critiques==y.critiques[:2]
    assert x.usage.attempts_model==4 and y.usage.attempts_model==8
    assert len(a.judged)==2 and len(b.judged)==4
    assert scores(a,"judge")=={0:scores(b,"judge")[0],1:scores(b,"judge")[1]}
    assert all(r.record.rating.status=="ok" for r in b.judged)


@pytest.mark.parametrize("task",tuple(TASKS)[10:])
def test_actual_memory_pair(task,actual):
    p,runs,frozen,m=actual
    off,on=[next(r for r in runs if r.manifest.slot.key==f"{arm}:{task}") for arm in ("memory_off","memory_on")]
    assert off.graph.report.drafts==on.graph.report.drafts
    assert not off.graph.injected_lessons and on.graph.injected_lessons
    assert off.writer_usage.attempts_embedding==0 and on.writer_usage.attempts_embedding==1
    assert on.memory.snapshot_digest==on.memory.after_digest==frozen.fingerprint
    assert on.memory.extraction is None and not on.memory.updates
    assert all(int(t[1:])<=10 for l in on.graph.injected_lessons for t in l.source_task_ids)
    assert scores(off,"judge")[0]==scores(on,"judge")[0]


def test_actual_complete_metrics(actual):
    p,runs,frozen,m=actual
    assert len(runs)==70 and len(frozen.lessons)==13
    n,f=m["arms"]["normal"],m["arms"]["forced"]
    assert n["observed_draft_counts"]==[20,20,0,0] and f["observed_draft_counts"]==[20]*4
    assert n["critic"]["writer_selected_accepted"]==7 and f["critic"]["writer_selected_accepted"]==14
    assert n["judge"]["writer_selected_accepted"]==f["judge"]["writer_selected_accepted"]==0
    assert n["critic"]["negative_revisions"]==6 and f["critic"]["negative_revisions"]==13
    assert m["normal_vs_forced"]["writer_model_attempts_saved"]==80
    assert m["memory_ablation"]["judge"]["lift"]["mean"]==0
    assert m["memory_ablation"]["judge"]["interval"]["lower_95"]==0
    assert m["live_provider_attempts"]==0 and m["human_calibration"]=="Pending"
    for a in m["arms"].values():
        assert all(x is None for x in a["cost"].values())
        assert a["writer_usage"]["reported_live_units"] is None


def test_raw_roundtrip_and_timing_digest(tmp_path,actual):
    p,records,frozen,m=actual;r=records[0]
    path=tmp_path/"r.gz";write_raw(path,(r,))
    assert read_raw(path)==(r,)
    changed=r.model_copy(update={"writer_wall_ms":r.writer_wall_ms+100})
    assert changed.stable_digest==r.stable_digest
    assert changed.model_dump_json()!=r.model_dump_json()


@pytest.mark.parametrize("bad",["slot","judged","memory","policy","usage"])
def test_raw_contract_rejects_tamper(actual,bad):
    p,runs,_,_=actual
    r=next(r for r in runs if r.manifest.slot.arm=="forced").model_dump(mode="json")
    if bad=="slot":r["manifest"]["slot"]["task_id"]="T20"
    elif bad=="judged":r["judged"].pop()
    elif bad=="policy":r["manifest"]["policy"]="normal"
    elif bad=="memory":r["graph"]["injected_lessons"]=[{"id":"fake"}]
    else:r["writer_usage"]["attempts_model"]=99
    with pytest.raises(ValidationError):RawRun.model_validate(r)


def test_incomplete_or_misordered_experiment(actual):
    p,records,frozen,_=actual
    for rs in (records[:-1],tuple(reversed(records))):
        with pytest.raises(ValueError):summarize(p,rs,frozen)


@pytest.mark.parametrize("values,expected", [([],None),([2],2),([0,2,4],2),([-3,1],-1)])
def test_distribution(values,expected):
    x=distribution(values);assert x["mean"]==expected and x["n"]==len(values)
    if len(values)<2:assert x["sample_sd"] is None


def test_paired_bootstrap_and_no_imputation():
    assert bootstrap([1],123) is None and bootstrap([],123) is None
    a=bootstrap([-2,0,1,3],123);b=bootstrap([-2,0,1,3],123)
    assert a==b and a["lower_95"]<=.5<=a["upper_95"]
    assert a["lower_95"]<a["upper_95"]


def test_forced_no_grounded_issues_is_failure():
    g=ProviderGateway.offline(TASKS["T01"],graph_fixtures=True)
    r=run_writer(g,policy="forced_rounds")
    assert r.stop_detail=="forced_no_grounded_issues" and r.report.stop_reason=="failure"
    assert r.report.selected_round==1 and len(r.report.drafts)==2


@pytest.mark.parametrize("cap",[1,2,3,4,5,6,7])
def test_forced_never_exceeds_budget(cap):
    g=ProviderGateway.offline(TASKS["T01"],RunSettings(budget=BudgetLimits(max_model_attempts=cap)),experiment_fixtures=True)
    r=run_writer(g,policy="forced_rounds")
    assert r.report.usage.attempts_model<=cap and r.report.stop_reason=="budget"


def test_bad_policy_and_ambiguous_fixture():
    g=ProviderGateway.offline(TASKS["T01"])
    with pytest.raises(AdmissionError):run_writer(g,policy="unknown")
    assert not getattr(g,"_writer_started",False)
    with pytest.raises(AdmissionError):ProviderGateway.offline(TASKS["T01"],graph_fixtures=True,experiment_fixtures=True)


def test_judge_failure_is_not_score(monkeypatch):
    p=make_offline_plan();slot=p.schedule[0]
    def fail(*args,**kwargs):raise ProviderFailure("provider_failure")
    monkeypatch.setattr(IndependentOfflineJudge,"complete",fail)
    r=evaluate_run(p,slot,0,ProviderGateway.offline(TASKS[slot.task_id],RunSettings(budget=p.budget),experiment_fixtures=True))
    m=arm_metrics((r,))
    assert r.graph.report.selected_round is not None and m["judge"]["writer_selected_scored"]==0
    assert m["judge"]["acceptance_rate_scored"] is None and m["judge"]["rounds"][0]["mean"] is None


def test_actual_timing_not_live(actual):
    _,runs,_,_=actual
    t=timing_report(runs)
    assert t["not_deterministic"] and t["provenance"]=="observed_local_wall_clock"
    assert t["arms"]["normal"]["writer_wall_ms"]["n"]==20
    assert t["arms"]["normal"]["writer_usage"]["live_attempt_latency_ms"] is None


@pytest.fixture
def live_bundle(monkeypatch):
    import technical_writer.providers as providers
    # Mock transports only; exact real gateway authorization still checks all request digests.
    for key in ("LANGSMITH_API_KEY","LANGCHAIN_API_KEY","OPENAI_BASE_URL","OPENAI_API_BASE","OPENAI_PROXY",
      "TAVILY_PROJECT","TAVILY_ORG_ID","TAVILY_HTTP_PROXY","TAVILY_HTTPS_PROXY","OPENAI_ORG_ID","OPENAI_PROJECT_ID",
      "TAVILY_BASE_URL","LANGSMITH_ENDPOINT","LANGCHAIN_ENDPOINT"):
        monkeypatch.delenv(key,raising=False)
    for key in ("LANGSMITH_TRACING","LANGCHAIN_TRACING","LANGCHAIN_TRACING_V2"):monkeypatch.setenv(key,"false")
    roles=RolePlan(specs=tuple(ModelSpec(role=r,model="gpt-judge-test" if r=="judge" else "gpt-writer-test",
        max_input_tokens=24000,max_output_tokens=3000 if r=="judge" else 1500)
        for r in ("actor","critic","revisor","judge","lesson_extractor")))
    prices=PriceBook(checked_date=datetime.now(timezone.utc).date().isoformat(),openai_source="https://openai.com/api/pricing/",
      tavily_source="https://docs.tavily.com/documentation/api-credits",
      model_rates=tuple(ModelRate(model=m,input_microusd_per_million=2_000_000,output_microusd_per_million=4_000_000)
        for m in ("gpt-writer-test","gpt-judge-test")),embedding_rates=(EmbeddingRate(model="text-embedding-3-small",input_microusd_per_million=20_000),),basic_search_credit_microusd=5000)
    p=make_live_plan(roles=roles,prices=prices,memory_config=MemoryConfig(namespace="live-eval",
        embedding=EmbeddingSpec(model="text-embedding-3-small",dimensions=128)),budget=BudgetLimits(initial_searches=1))
    slot=p.schedule[0];t=TASKS[slot.task_id];search=SearchRequest(task=t,query=t.task,round=0)
    ev=convert_sources(search,search_fixture(t,search.query,search.max_results),"live").records
    actor=RoleRequest(task=t,role="actor",round=0,evidence=ev)
    draft=convert_output(actor,model_fixture(actor))
    critic=RoleRequest(task=t,role="critic",round=0,evidence=ev,draft=draft)
    judge=RoleRequest(task=t,role="judge",round=0,evidence=ev,draft=draft,max_queries=0,judge_protocol="independent_v1")
    def approval(budget,ops):
        return LiveApproval(task_fingerprint=t.fingerprint(),role_plan_digest=digest(roles),price_book_digest=digest(prices),
            budget_digest=digest(budget),approved_cost_cents=20,operations=ops)
    writer=approval(p.budget,(OperationApproval(kind="search",request_digest=search_fingerprint(search)),
      OperationApproval(kind="model",request_digest=model_fingerprint(actor,roles.for_role("actor"))),
      OperationApproval(kind="model",request_digest=model_fingerprint(critic,roles.for_role("critic")))))
    rating=approval(p.judge_budget,(OperationApproval(kind="model",request_digest=model_fingerprint(judge,p.judge_model)),))
    grant=ArmGrant(slot_key=slot.key,writer=writer,judges=(JudgeGrant(round=0,blind_fingerprint=digest(json.loads(judge.messages()[1][1])),approval=rating),))
    auth=ExperimentAuthorization(plan_digest=p.fingerprint,explicitly_authorized=True,max_total_cents=40,grants=(grant,))
    calls=[]
    class MockModels:
        def __init__(self,*args,**kwargs):pass
        def complete(self,req,spec,timeout):
            calls.append(req.role)
            if req.role=="judge":
                value=IndependentOfflineJudge().complete(req,spec,timeout).payload
                value["scores"]=dict.fromkeys(value["scores"],9)
                return TransportResponse(value,Units(input_tokens=110,output_tokens=90))
            value=model_fixture(req)
            if req.role=="critic":value.update(scores=dict.fromkeys(value["scores"],8),issues=[],search_queries=[])
            return TransportResponse(value,Units(input_tokens=100,output_tokens=20))
    class MockSearch:
        def __init__(self,*args,**kwargs):pass
        def search(self,req,timeout):
            calls.append("search");return TransportResponse(search_fixture(t,req.query,req.max_results),Units(search_credits=1))
    monkeypatch.setattr(providers,"_OpenAIModels",MockModels);monkeypatch.setattr(providers,"_TavilySearch",MockSearch)
    return p,auth,{"OPENAI_API_KEY":"dummy-test","TAVILY_API_KEY":"dummy-test"},calls


def test_live_absent_preflight_never_dispatches():
    assert live_preflight()=={"status":"Pending","blockers":["reviewed_live_plan_and_explicit_aggregate_authorization_required"],"provider_calls":0}


@pytest.mark.parametrize("variant",["wrong_plan","stale","missing_keys","wrong_grant","wrong_snapshot","cap"])
def test_live_preflight_rejects_bad_approval(live_bundle,variant):
    p,auth,env,calls=live_bundle
    if variant=="cap":
        with pytest.raises(ValidationError):ExperimentAuthorization.model_validate({**auth.model_dump(),"max_total_cents":39})
        return
    kwargs={}
    if variant=="wrong_plan":auth=auth.model_copy(update={"plan_digest":"0"*64})
    if variant=="stale":kwargs["today"]=datetime.now(timezone.utc).date()+timedelta(days=31)
    if variant=="missing_keys":env={}
    if variant=="wrong_grant":auth=auth.model_copy(update={"grants":(auth.grants[0].model_copy(update={"slot_key":"unknown"}),)})
    if variant=="wrong_snapshot":auth=auth.model_copy(update={"grants":(auth.grants[0].model_copy(update={"expected_snapshot_digest":"0"*64}),)})
    assert live_preflight(p,auth,env,**kwargs)["status"]=="Pending" and not calls


@pytest.mark.parametrize("approve_judge",[True,False])
def test_live_mock_session_exact_grants_and_cost(live_bundle,approve_judge):
    p,auth,env,calls=live_bundle
    if not approve_judge:auth=auth.model_copy(update={"grants":(auth.grants[0].model_copy(update={"judges":()}),)})
    assert live_preflight(p,auth,env)["status"]=="configuration_ready" and not calls
    s=LiveExperimentSession(p,auth,env)
    r=s.execute_next();m=arm_metrics((r,))
    assert r.graph.report.usage.configured_live_cost_microusd==5560
    assert r.manifest.authorization_digest==digest(auth.grants[0])
    assert r.graph.report.stop_reason=="failure" and r.graph.stop_detail=="forced_no_grounded_issues"
    assert m["writer_usage"]["configured_cost_by_operation_microusd"]=={"model":560,"search":5000,"embedding":0}
    assert calls==(["search","actor","critic","judge"] if approve_judge else ["search","actor","critic"])
    if approve_judge:
        assert m["judge"]["writer_selected_accepted"]==1 and m["cost"]["combined_cost_per_judge_accepted_microusd"]==6140
        assert m["judge_usage"]["reported_live_units"]["input_tokens"]==110
    else:
        assert m["cost"]["combined_cost_per_judge_accepted_microusd"] is None and r.judged[0].record.rating.status=="admission_rejected"
    assert s.reserved_cents==(40 if approve_judge else 20)
    with pytest.raises(AdmissionError):s.execute_next()


def test_live_grants_do_not_authorize_offline(live_bundle):
    p,auth,env,calls=live_bundle
    with pytest.raises(AdmissionError):run_offline_experiment(p)
    assert not calls


def test_memory_missing_pair_not_zero(actual,monkeypatch):
    p,runs,frozen,_=actual
    off=next(r for r in runs if r.manifest.slot.key=="memory_off:T11")
    slot=next(s for s in p.schedule if s.key=="memory_on:T11")
    def fail(*args,**kwargs):raise ProviderFailure("provider_failure")
    monkeypatch.setattr(IndependentOfflineJudge,"complete",fail)
    on=evaluate_run(p,slot,p.schedule.index(slot),ProviderGateway.offline(TASKS["T11"],
        RunSettings(budget=p.budget),memory_fixtures=True),frozen=frozen)
    m=memory_ablation((off,),(on,),p.seed)
    assert m["judge"]["missing_pairs"]==1 and m["judge"]["lift"]["mean"] is None
    assert m["judge"]["interval"] is None and m["rows"][0]["judge"]["delta"] is None


def test_live_usage_unknown_never_zero(live_bundle):
    from technical_writer.contracts import UsageEntry
    e=UsageEntry(attempt=1,operation="search",role=None,request_digest="0"*64,mode="live",status="permanent_error",
        reserved=Units(search_credits=1),reported=None,measurement="unavailable",reserved_cost_microusd=5000,
        configured_cost_microusd=None,elapsed_ms=12)
    u=usage((e,),"live",timings=True)
    assert u["unknown_usage_attempts"]==1 and not u["live_usage_complete"]
    assert u["configured_live_cost_microusd"] is None and u["reserved_live_cost_microusd"]==5000
    assert u["live_attempt_latency_ms"]["mean"]==12 and u["actual_billed_cost_microusd"] is None


def test_live_boolean_authorization_strict(live_bundle):
    _,auth,_,_=live_bundle
    with pytest.raises(ValidationError):ExperimentAuthorization.model_validate({**auth.model_dump(),"explicitly_authorized":1})


def test_live_preflight_unsafe_endpoint(live_bundle):
    p,a,env,calls=live_bundle
    result=live_preflight(p,a,{**env,"OPENAI_PROXY":"https://example.com"})
    assert result["status"]=="Pending" and not calls


def test_judge_mismatched_draft_grant_no_dispatch(live_bundle):
    p,auth,env,calls=live_bundle
    g=auth.grants[0];j=g.judges[0].model_copy(update={"blind_fingerprint":"0"*64})
    auth=auth.model_copy(update={"grants":(g.model_copy(update={"judges":(j,)}),)})
    r=LiveExperimentSession(p,auth,env).execute_next()
    assert calls==["search","actor","critic"] and r.judged[0].record.rating.status=="admission_rejected"
