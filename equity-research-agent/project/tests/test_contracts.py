"""Positive and adversarial schema fixtures; no provider access."""
from copy import deepcopy
from datetime import datetime
from decimal import Decimal
import json
from pathlib import Path
import sys

import pytest
from pydantic import ValidationError

from data_contracts import (
    ApprovedEvidence, BusinessEvidence, CalculatedMetric, CorporateAction, DataBundle, DateWindow, FiscalPeriod,
    InputReference, MetricContext, NewsEvidence, Observation, PointInTime, ProvenanceRecord,
    Quantity, RawPayload, SecurityIdentity, SourceRef, canonical_json, digest_text, stable_id,
)
from research_state import (
    Budget, BudgetUsage, FigureReference, ModelClaim, Plan, ReplanDecision, ReportSection,
    ReportSpec, ResearchState, RunManifest, Step, StepResult, ToolRequest, ToolResult, REQUIRED_SECTIONS,
)

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixtures"))
from generate_fixtures import build
from check_expected import check

T="2026-12-01T12:00:00Z"
ISO=datetime.fromisoformat(T).isoformat()
FAKE=stable_id("missing","reference")


def parse(cls,value):
    return cls.model_validate_json(canonical_json(value))


def rejects(cls, value, **changes):
    bad=deepcopy(value)
    bad.update(changes)
    with pytest.raises(ValidationError):
        parse(cls,bad)


@pytest.fixture(scope="module")
def generated(tmp_path_factory):
    dest=tmp_path_factory.mktemp("fictional")
    manifest=build(dest)
    return json.loads((dest/"bundle.json").read_text()),manifest,dest


@pytest.fixture
def bundle(generated):
    return deepcopy(generated[0])


def ref(bundle, symbol, metric, end):
    sid=next(s["security_id"] for s in bundle["securities"] if s["symbol"]=="DEMO-"+symbol)
    return next(o for o in bundle["observations"] if o["context"]["security_id"]==sid and o["context"]["metric"]==metric
        and o["context"]["basis"].get("on",o["context"]["basis"].get("end"))==end)


def rehash(record,kind):
    if kind=="obs":
        omit={"observation_id","content_sha256","provenance_id"}
        idfield="observation_id"
    else:
        omit={"calculation_id","content_sha256"}
        idfield="calculation_id"
    record["content_sha256"]=digest_text(canonical_json({k:v for k,v in record.items() if k not in omit}))
    record[idfield]=stable_id(kind,record["content_sha256"])
    return record


def replace_observation(bundle, old, **changes):
    new=rehash(dict(old,**changes),"obs")
    bundle["observations"][bundle["observations"].index(old)]=new
    bundle["evidence"]=[e for e in bundle["evidence"] if e["record_id"]!=old["observation_id"]]
    return new


@pytest.mark.parametrize("value",["0","-0","-23.125","1.2300","999999999999999999999999.999999999999"])
def test_quantity_roundtrip(value):
    q=parse(Quantity,dict(amount=value,unit="money",currency="USD",scale="million"))
    assert q.amount==Decimal(value)
    assert Quantity.model_validate_json(q.model_dump_json())==q


@pytest.mark.parametrize("value",[0,1.1,True,"1e3","NaN","Infinity","-Infinity","+1","01","1.1234567890123","1234567890123456789012345",None])
def test_invalid_quantity(value):
    rejects(Quantity,dict(amount="1",unit="ratio"),amount=value)


@pytest.mark.parametrize("value",[Decimal("NaN"),Decimal("Infinity"),Decimal("1E100000000"),Decimal("1E-100000000")])
def test_invalid_python_decimal(value):
    with pytest.raises(ValidationError):
        Quantity(amount=value,unit="ratio")


@pytest.mark.parametrize("changes",[{"currency":"EUR"},{"scale":"million"},{"unit":"money"},{"unit":"money","currency":"ZZZ"}])
def test_quantity_metadata(changes):
    rejects(Quantity,dict(amount="1",unit="ratio"),**changes)


def test_corpus_and_roundtrips(generated):
    b,m,dest=generated
    snapshot=parse(DataBundle,b)
    assert DataBundle.model_validate_json(snapshot.model_dump_json())==snapshot
    assert len(check(dest))==20
    assert m["counts"]["primary_issuers"]==5 and m["counts"]["peer_issuers"]==6
    assert {o.status for o in snapshot.observations}=={"available","missing","unsupported","stale","unverified","failed"}
    assert all(o.quantity is None for o in snapshot.observations if o.status!="available")
    assert any(o.quantity.amount==0 for o in snapshot.observations if o.quantity is not None)
    for cls,key in ((SecurityIdentity,"securities"),(SourceRef,"sources"),(RawPayload,"payloads"),(ProvenanceRecord,"provenance"),
        (Observation,"observations"),(CorporateAction,"actions"),(NewsEvidence,"news"),(BusinessEvidence,"businesses"),(ApprovedEvidence,"evidence")):
        assert parse(cls,b[key][0]).model_dump(mode="json")==b[key][0]


def test_fiscal_periods():
    p=dict(kind="fiscal",frequency="annual",fiscal_year=2025,start="2024-07-01",end="2025-06-30")
    assert parse(FiscalPeriod,p).fiscal_year==2025
    for changes in (dict(start="2025-07-01"),dict(fiscal_year=2024),dict(frequency="quarter"),dict(start="2025-06-29")):
        rejects(FiscalPeriod,p,**changes)
    point=dict(kind="point",on="2025-01-01")
    assert parse(PointInTime,point)
    rejects(PointInTime,point,on="2025-02-30")
    window=dict(kind="window",start="2025-01-01",end="2025-02-01")
    assert parse(DateWindow,window)
    rejects(DateWindow,window,end=window["start"])


def test_id_and_timestamp_failures(bundle):
    for cls,key,field in ((SecurityIdentity,"securities","security_id"),(SourceRef,"sources","source_id"),(RawPayload,"payloads","payload_id"),
        (ProvenanceRecord,"provenance","provenance_id"),(Observation,"observations","observation_id"),(CorporateAction,"actions","action_id"),
        (NewsEvidence,"news","news_id"),(BusinessEvidence,"businesses","business_id"),(ApprovedEvidence,"evidence","evidence_id")):
        rejects(cls,bundle[key][0],**{field:FAKE})
    rejects(SecurityIdentity,bundle["securities"][0],symbol="AAPL")
    rejects(SourceRef,bundle["sources"][0],rights="unknown")
    rejects(RawPayload,bundle["payloads"][0],retrieved_at="2026-12-01T12:00:00")
    rejects(RawPayload,bundle["payloads"][0],content_sha256="0"*64)
    rejects(ProvenanceRecord,bundle["provenance"][0],origin="provider_call")
    rejects(CorporateAction,bundle["actions"][0],quantity=dict(amount="-1",unit="ratio"))
    rejects(NewsEvidence,bundle["news"][0],excerpt="Invented quote")
    rejects(ApprovedEvidence,bundle["evidence"][0],excerpt="fake")
    rejects(MetricContext,bundle["observations"][0]["context"],metric="close")


@pytest.mark.parametrize("field,value",[("body",'{"x":1,"x":2}'),("body",'{"x":NaN}'),("body",'{"x": 1}')])
def test_raw_noncanonical_rejected(bundle,field,value):
    r=dict(bundle["payloads"][0],**{field:value},content_sha256=digest_text(value))
    r["payload_id"]=stable_id("raw",r["source_id"],r["status"],r["body_format"],r["content_sha256"],r["reason"],None)
    rejects(RawPayload,r)


@pytest.mark.parametrize("changes",[{"status":"missing"},{"quantity":None},{"reason":"contradiction"},{"available_at":None},
                               {"source_pointer":None},{"quantity":{"amount":"3","unit":"ratio","currency":None,"scale":"one"}}])
def test_observation_status(bundle,changes):
    r=rehash(dict(bundle["observations"][0],**changes),"obs")
    rejects(Observation,r)


@pytest.mark.parametrize("changes",[
    {"source_id":FAKE},{"payload_id":FAKE},{"provenance_id":FAKE},
    {"source_pointer":"/periods/999/values/revenue"},
    {"quantity":{"amount":"999","unit":"money","currency":"USD","scale":"million"}},
    {"quantity":{"amount":"100","unit":"money","currency":"EUR","scale":"million"}},
    {"available_at":"2026-12-01T08:00:00Z"},
])
def test_observation_cross_reference(bundle,changes):
    replace_observation(bundle,bundle["observations"][0],**changes)
    rejects(DataBundle,bundle)


@pytest.mark.parametrize("key",["securities","sources","payloads","provenance","observations","news","actions","businesses","evidence"])
def test_inventory_duplicates(bundle,key):
    bundle[key].append(bundle[key][0])
    rejects(DataBundle,bundle)


def test_unavailable_not_evidence(bundle):
    missing=next(o for o in bundle["observations"] if o["status"]=="missing")
    rid=missing["observation_id"]
    bundle["evidence"].append(dict(evidence_id=stable_id("ev","observation",rid,None),kind="observation",record_id=rid,excerpt=None))
    rejects(DataBundle,bundle)


def test_news_unrelated_and_future(bundle):
    news=bundle["news"][0]
    evidence=dict(evidence_id=stable_id("ev","news",news["news_id"],"invented"),kind="news",record_id=news["news_id"],excerpt="invented")
    bundle["evidence"].append(evidence)
    rejects(DataBundle,bundle)
    bundle["evidence"].pop()
    news["published_at"]="2026-12-01T08:00:00Z"
    news["news_id"]=stable_id("news",news["security_id"],news["publisher"],news["locator"],datetime.fromisoformat(news["published_at"]).isoformat(),news["title"],news["excerpt"])
    rejects(DataBundle,bundle)


def margin(bundle):
    revenue=ref(bundle,"ALPHA","revenue","2025-12-31")
    profit=ref(bundle,"ALPHA","gross_profit","2025-12-31")
    c=dict(context=dict(revenue["context"],metric="gross_margin"),operation="margin",
        inputs=[dict(role="numerator",record_id=profit["observation_id"],kind="observation"),
                dict(role="denominator",record_id=revenue["observation_id"],kind="observation")],
        method_version="1.0",status="available",quantity=dict(amount="0.6",unit="ratio",currency=None,scale="one"),reason=None)
    return rehash(c,"calc")


def test_calculation_lineage(bundle):
    c=margin(bundle)
    assert parse(CalculatedMetric,c).model_dump(mode="json")==c
    assert parse(InputReference,c["inputs"][0])
    rejects(InputReference,c["inputs"][0],role="guess")
    bundle["calculations"]=[c]
    assert parse(DataBundle,bundle).calculations[0].quantity.amount==Decimal(".6")
    for bad in (FAKE,ref(bundle,"BETA","gross_profit","2025-12-31")["observation_id"],
                ref(bundle,"ALPHA","gross_profit","2024-12-31")["observation_id"]):
        candidate=deepcopy(c)
        candidate["inputs"][0]["record_id"]=bad
        bundle["calculations"]=[rehash(candidate,"calc")]
        rejects(DataBundle,bundle)
    invalid=deepcopy(c)
    invalid["inputs"][0]["role"]="start"
    rejects(CalculatedMetric,rehash(invalid,"calc"))
    rejects(CalculatedMetric,rehash(dict(c,quantity=None),"calc"))
    missing=ref(bundle,"BETA","net_income","2023-12-31")
    rev=ref(bundle,"BETA","revenue","2023-12-31")
    unavailable=rehash(dict(c,context=dict(rev["context"],metric="net_margin"),inputs=[
        dict(role="numerator",record_id=missing["observation_id"],kind="observation"),
        dict(role="denominator",record_id=rev["observation_id"],kind="observation")]),"calc")
    bundle["calculations"]=[unavailable]
    rejects(DataBundle,bundle)
    bundle["calculations"]=[rehash(dict(unavailable,status="missing",quantity=None,reason="Missing earnings"),"calc")]
    assert parse(DataBundle,bundle).calculations[0].status=="missing"


def test_budget():
    assert Budget().max_plan_steps==12
    rejects(Budget,{},max_total_tool_calls=2)
    rejects(Budget,{},max_plan_steps=13)
    assert BudgetUsage()
    rejects(BudgetUsage,{},executed_steps=-1)


def run_manifest(bundle, architecture="plan_and_execute"):
    target=bundle["securities"][0]["security_id"]
    asof=bundle["as_of"]
    return dict(schema_version="1.0",run_id=stable_id("run","test",architecture,"fictional",target,datetime.fromisoformat(asof).isoformat()),
        run_key="test",architecture=architecture,mode="fictional",target_id=target,peer_ids=[],benchmark_id=None,
        as_of=asof,created_at=T,dataset_sha256="a"*64,model=None,budget=Budget().model_dump(mode="json"))


def initial_plan(run):
    rid=run["run_id"]
    steps=[]
    for i in range(6):
        sid=stable_id("step",rid,f"step-{i}")
        steps.append(dict(step_id=sid,run_id=rid,step_key=f"step-{i}",goal="Fixture structural check",tool_hints=["get_financials"],
                          expected_output="financials",prerequisite_result_ids=[stable_id("stepresult",rid,steps[-1]["step_id"])] if i else []))
    return dict(plan_id=stable_id("plan",rid,0),run_id=rid,revision=0,steps=steps,prior_result_ids=[])


def state_fixture(bundle):
    run=run_manifest(bundle); rid=run["run_id"]; plan=initial_plan(run)
    step=plan["steps"][0]
    args=canonical_json({"symbol":"DEMO-ALPHA"})
    req=dict(call_id=stable_id("call",rid,1),run_id=rid,ordinal=1,step_id=step["step_id"],tool="get_financials",
             arguments_json=args,arguments_sha256=digest_text(args),requested_at=T)
    record=bundle["observations"][0]; source=record["source_id"]; payload=record["payload_id"]
    provenance=dict(provenance_id=stable_id("prov",source,payload,"cache_hit",req["call_id"],ISO),source_id=source,payload_id=payload,
        origin="cache_hit",call_id=req["call_id"],recorded_at=T,source_retrieved_at=T)
    bundle["provenance"].append(provenance)
    evidence=next(e for e in bundle["evidence"] if e["record_id"]==record["observation_id"])
    tool=dict(call_id=req["call_id"],status="completed",ended_at=T,provenance_ids=[provenance["provenance_id"]],
        record_ids=[record["observation_id"]],reason=None,cache_hit=True)
    result_id=stable_id("stepresult",rid,step["step_id"])
    result=dict(result_id=result_id,run_id=rid,step_id=step["step_id"],plan_id=plan["plan_id"],status="completed",
        output_kind=step["expected_output"],call_ids=[req["call_id"]],evidence_ids=[evidence["evidence_id"]],reason=None,started_at=T,ended_at=T)
    decision=dict(decision_id=stable_id("decision",rid,result_id),run_id=rid,after_result_id=result_id,current_plan_id=plan["plan_id"],
        action="finish",replacement_plan_id=None,reason="Structural partial-report test only",finish_status="partial")
    claim=dict(claim_id=stable_id("claim",rid,"Evidence exists",[evidence["evidence_id"]]),run_id=rid,text="Evidence exists",
        evidence_ids=[evidence["evidence_id"]],review="accepted_qualitative",reason=None)
    fig=dict(figure_id=stable_id("fig",record["observation_id"],evidence["evidence_id"],record["context"],2),record_id=record["observation_id"],
        evidence_id=evidence["evidence_id"],context=record["context"],quantity=record["quantity"],decimal_places=2)
    sections=[dict(name=name,status="unavailable",reason="Not evaluated in contract test.",claim_ids=[],figure_ids=[],evidence_ids=[]) for name in REQUIRED_SECTIONS]
    sections[1]=dict(name="historical_revenue",status="partial",reason="One historical observation in structural test.",
        claim_ids=[claim["claim_id"]],figure_ids=[fig["figure_id"]],evidence_ids=[evidence["evidence_id"]])
    report=dict(run_id=rid,status="partial",sections=sections,figures=[fig],disclaimer="Educational research only; not investment advice.")
    return dict(manifest=run,data=bundle,status="partial",usage=dict(executed_steps=1,admitted_tool_calls=1,model_calls=0,validation_retries=0,elapsed_ms=0),
        plans=[plan],requests=[req],tool_results=[tool],step_results=[result],decisions=[decision],claims=[claim],report=report,reason="Contract test only")


def test_plan_and_state_roundtrip(bundle):
    s=state_fixture(bundle)
    assert ResearchState.model_validate_json(parse(ResearchState,s).model_dump_json())==parse(ResearchState,s)
    for cls,val,change in [
        (RunManifest,s["manifest"],{"dataset_sha256":None}),
        (ToolRequest,s["requests"][0],{"arguments_sha256":"0"*64}),
        (ToolResult,s["tool_results"][0],{"status":"blocked"}),
        (Step,s["plans"][0]["steps"][0],{"tool_hints":[]}),
        (Plan,s["plans"][0],{"steps":s["plans"][0]["steps"][:3]}),
        (StepResult,s["step_results"][0],{"ended_at":"2026-11-01T00:00:00Z"}),
        (ReplanDecision,s["decisions"][0],{"finish_status":None}),
        (ModelClaim,s["claims"][0],{"evidence_ids":[]}),
        (FigureReference,s["report"]["figures"][0],{"decimal_places":13}),
        (ReportSection,s["report"]["sections"][0],{"reason":None}),
        (ReportSpec,s["report"],{"sections":s["report"]["sections"][:-1]}),
    ]:
        assert parse(cls,val)
        rejects(cls,val,**change)


@pytest.mark.parametrize("mutation",["budget","calls","figure","claim","wrong_evidence","prerequisite","step_order","decision","partial_empty","bad_provenance","as_of","duplicate_peer"])
def test_state_cross_reference_rejects(bundle,mutation):
    s=state_fixture(bundle)
    if mutation=="budget": s["usage"]["admitted_tool_calls"]=0
    elif mutation=="calls": s["tool_results"]=[]
    elif mutation=="figure": s["report"]["figures"][0]["quantity"]["amount"]="999"
    elif mutation=="claim": s["claims"][0]["review"]="proposed"
    elif mutation=="wrong_evidence": s["report"]["sections"][1]["evidence_ids"]=[FAKE]
    elif mutation=="prerequisite": s["plans"][0]["steps"][0]["prerequisite_result_ids"]=[FAKE]
    elif mutation=="step_order": s["plans"][0]["steps"].reverse()
    elif mutation=="decision": s["decisions"]=[]
    elif mutation=="partial_empty": s["report"]["sections"][1].update(evidence_ids=[],figure_ids=[],claim_ids=[]);s["report"]["figures"]=[]
    elif mutation=="bad_provenance": s["tool_results"][0]["provenance_ids"]=[FAKE]
    elif mutation=="as_of": s["data"]["as_of"]="2026-11-29T00:00:00Z"
    elif mutation=="duplicate_peer": s["manifest"]["peer_ids"]=[FAKE,FAKE]
    rejects(ResearchState,s)


def test_pending_and_failed_state(bundle):
    s=dict(manifest=run_manifest(bundle,"react"),data=bundle,status="pending",usage=BudgetUsage().model_dump(mode="json"))
    assert parse(ResearchState,s).status=="pending"
    rejects(ResearchState,s,status="completed")
    rejects(ResearchState,s,status="failed")
    assert parse(ResearchState,dict(s,status="failed",reason="No provider")).status=="failed"
    rejects(ResearchState,s,usage=dict(BudgetUsage().model_dump(mode="json"),model_calls=1))

def test_business_evidence_source_binding(bundle):
    business=bundle["businesses"][0]
    business["description"]="Invented business description"
    business["business_id"]=stable_id("business",business["security_id"],business["description"],datetime.fromisoformat(business["available_at"]).isoformat())
    bundle["evidence"]=[e for e in bundle["evidence"] if e["kind"]!="business"]
    rejects(DataBundle,bundle)


def calculation(operation, metric, context, a, b, amount, status="available", reason=None):
    roles={"cagr":("start","end"),"return":("start","end"),"relative":("target","benchmark"),"valuation":("numerator","denominator")}[operation]
    return rehash(dict(context=dict(context,metric=metric),operation=operation,
        inputs=[dict(role=role,record_id=r.get("observation_id",r.get("calculation_id")),kind="observation" if "observation_id" in r else "calculation")
                for role,r in zip(roles,(a,b),strict=True)],method_version="1.0",status=status,reason=reason,
        quantity=dict(amount=amount,unit="multiple" if operation=="valuation" else "ratio",currency=None,scale="one") if amount is not None else None),"calc")


def test_calculation_contexts_all_operations(bundle):
    alpha_start=ref(bundle,"ALPHA","revenue","2021-12-31")
    alpha_end=ref(bundle,"ALPHA","revenue","2025-12-31")
    window=dict(kind="window",start="2021-12-31",end="2025-12-31")
    cagr=calculation("cagr","revenue_cagr",dict(alpha_start["context"],basis=window),alpha_start,alpha_end,"0.2")
    returns=[]
    for symbol,metric,amount in (("ALPHA","price_return","0.4"),("USINDEX","benchmark_return","0.2"),("EUINDEX","benchmark_return","0.2")):
        start=ref(bundle,symbol,"adjusted_close","2025-12-31")
        end=ref(bundle,symbol,"adjusted_close","2026-11-30")
        ctx=dict(start["context"],basis=dict(kind="window",start="2025-12-31",end="2026-11-30"))
        returns.append(calculation("return",metric,ctx,start,end,amount))
    relative=calculation("relative","relative_return",returns[0]["context"],returns[0],returns[1],"0.2")
    market=ref(bundle,"ALPHA","market_cap","2026-11-30")
    net=ref(bundle,"ALPHA","net_income","2025-12-31")
    pe=calculation("valuation","pe",market["context"],market,net,"10")
    good=[cagr,*returns,relative,pe]
    assert len(parse(DataBundle,dict(bundle,calculations=good)).calculations)==6
    bad_relative=calculation("relative","relative_return",returns[0]["context"],returns[0],returns[2],"0.2")
    rejects(DataBundle,dict(bundle,calculations=[*good,bad_relative]))
    gamma_market=ref(bundle,"GAMMA","market_cap","2026-11-30")
    gamma_net=ref(bundle,"GAMMA","net_income","2025-12-31")
    bad_pe=calculation("valuation","pe",gamma_market["context"],gamma_market,gamma_net,"10")
    rejects(DataBundle,dict(bundle,calculations=[bad_pe]))
    unavailable=calculation("valuation","pe",gamma_market["context"],gamma_market,gamma_net,None,"unsupported","Nonpositive earnings")
    assert parse(DataBundle,dict(bundle,calculations=[unavailable])).calculations[0].quantity is None
    wrong_period=calculation("cagr","revenue_cagr",dict(alpha_start["context"],basis=dict(window,end="2024-12-31")),alpha_start,alpha_end,"0.2")
    rejects(DataBundle,dict(bundle,calculations=[wrong_period]))
    wrong_convention=calculation("return","price_return",returns[0]["context"],ref(bundle,"ALPHA","close","2025-12-31"),ref(bundle,"ALPHA","adjusted_close","2026-11-30"),"0.4")
    rejects(DataBundle,dict(bundle,calculations=[wrong_convention]))


def test_replacement_plan_state(bundle):
    s=state_fixture(bundle)
    # This is an in-progress state after one step and a modification decision.
    s.update(status="running",reason=None,report=None,claims=[])
    finished=s["step_results"][0]["result_id"]
    plan=s["plans"][0]
    next_step=plan["steps"][1]
    replacement=dict(plan_id=stable_id("plan",s["manifest"]["run_id"],1),run_id=s["manifest"]["run_id"],
        revision=1,steps=[next_step],prior_result_ids=[finished])
    s["plans"].append(replacement)
    s["decisions"][0].update(action="modify",replacement_plan_id=replacement["plan_id"],finish_status=None)
    assert parse(ResearchState,s).plans[-1].revision==1
    s["decisions"][0]["replacement_plan_id"]=FAKE
    rejects(ResearchState,s)


def test_status_without_report(bundle):
    s=state_fixture(bundle)
    s["report"]=None
    rejects(ResearchState,s)


def test_cache_hit_without_provenance(bundle):
    s=state_fixture(bundle)
    rejects(ToolResult,s["tool_results"][0],provenance_ids=[])
