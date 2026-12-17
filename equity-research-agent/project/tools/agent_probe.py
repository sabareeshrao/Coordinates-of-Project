"""Explicit independent scripted component exercises, not a plan runner."""
from __future__ import annotations
import argparse
from datetime import datetime,timezone
import json
from itertools import combinations
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

from agent_model import ModelBudget, ScriptedModel
from data_contracts import canonical_json, stable_id, parse_canonical_json, CalculatedMetric, ApprovedEvidence, Observation
from evidence_registry import EvidenceRegistry
from executor import execute_step, StepReceipt, assess
from planner import POLICY, DEPENDENCIES, plan_research, PlannerOutcome, validate_manifest
from provider_adapters import FixtureAdapter
from provider_cache import DiskCache
from provider_contracts import RuntimePolicy
from provider_gateway import ProviderGateway
from research_state import Budget, RunManifest
from tool_registry import ToolSuite, bundle_hash, RegistrySnapshot, values_from
from numeric_verify import verify


def manifest_for(bundle,symbol,*,key="batch7-demo",budget=None):
    securities={s.symbol:s for s in bundle.securities}
    target=securities[symbol]; peers=("DEMO-EUONE","DEMO-EUTWO","DEMO-EUTHREE") if target.trading_currency=="EUR" else ("DEMO-USONE","DEMO-USTWO","DEMO-USTHREE")
    benchmark="DEMO-EUINDEX" if target.trading_currency=="EUR" else "DEMO-USINDEX"
    run_key=key+"-"+symbol
    return RunManifest(run_id=stable_id("run",run_key,"plan_and_execute","fictional",target.security_id,bundle.as_of.isoformat()),
        run_key=run_key,mode="fictional",architecture="plan_and_execute",target_id=target.security_id,
        peer_ids=tuple(securities[p].security_id for p in peers),benchmark_id=securities[benchmark].security_id,
        as_of=bundle.as_of,created_at=datetime.now(timezone.utc),dataset_sha256=bundle_hash(bundle),
        model="scripted-fixture",budget=budget or Budget())


def draft(keys=None):
    keys=keys or ["business_overview","historical_revenue","margins","price_vs_benchmark",
         "peer_valuation","recent_news_catalysts"]
    steps=[]
    for key in keys:
        sections=[key]
        if key=="business_overview" and "data_provenance" not in keys: sections.append("data_provenance")
        if key=="recent_news_catalysts" and "risks_limitations" not in keys: sections.append("risks_limitations")
        steps.append(dict(key=key,sections=sections,expected_output=POLICY[key][0],
            tool_hints=list(POLICY[key][1]),prerequisite_keys=list(DEPENDENCIES.get(key,()))))
    return {"steps":steps}


def payload(messages):
    return json.loads(messages[-1].content)


def proposal(tool,args):
    return {"tool":tool,"arguments_json":canonical_json(args)}


def actions(*proposals):
    return {"proposals":list(proposals),"finish":False,"result_ids":[]}


def finish(schema,messages):
    return {"proposals":[],"finish":True,"result_ids":[r["tool_id"] for r in payload(messages)["current_results"] if r["tool_id"]]}


def source_action(tool,security):
    return actions(proposal(tool,{"security_id":security}))


def calculate(metric,a,b):
    return proposal("python_calc",{"metric":metric,"operands":[{"producer_id":o["producer_id"],"record_id":o["record_id"]} for o in (a,b)]})


def cagr(schema,messages):
    rev=sorted([o for o in payload(messages)["evidence"]["observations"] if o.get("metric")=="revenue"],key=lambda o:o["basis"]["end"])
    return actions(calculate("revenue_cagr",rev[0],rev[-1])) if len(rev)>1 else finish(schema,messages)


def margins(schema,messages):
    obs=payload(messages)["evidence"]["observations"]
    rev=max((o for o in obs if o.get("metric")=="revenue"),key=lambda o:o["basis"]["end"])
    matches={o["metric"]:o for o in obs if o.get("basis")==rev["basis"] and "metric" in o}
    return actions(*(calculate(metric,matches[n],rev) for metric,n in
        (("gross_margin","gross_profit"),("operating_margin","operating_income"),("net_margin","net_income")) if n in matches))


def returns(schema,messages):
    p=payload(messages); obs=p["evidence"]["observations"]; groups=[]
    for sid in (p["target_id"],p["benchmark_id"]):
        groups.append({o["basis"]["on"]:o for o in obs if o.get("metric")=="adjusted_close" and o["security_id"]==sid})
    common=sorted(groups[0].keys()&groups[1].keys())
    return actions(*(calculate(metric,g[common[0]],g[common[-1]]) for metric,g in
        zip(("price_return","benchmark_return"),groups,strict=True)))


def relative(schema,messages):
    obs={o.get("metric"):o for o in payload(messages)["evidence"]["observations"]}
    return actions(calculate("relative_return",obs["price_return"],obs["benchmark_return"])) if {"price_return","benchmark_return"}<=obs.keys() else finish(schema,messages)


def over_fanout(schema,messages):
    rev=sorted([o for o in payload(messages)["evidence"]["observations"] if o.get("metric")=="revenue"],key=lambda o:o["basis"]["end"])
    return actions(*(calculate("revenue_cagr",a,b) for a,b in combinations(rev,2)))


def step(planned,key):
    return next(s.step_id for s in planned.plan.steps if s.step_key==key)


def run():
    fixture=FixtureAdapter.from_generated()
    traces=[]
    with tempfile.TemporaryDirectory() as root:
        for symbol,boundary in (("DEMO-ALPHA",False),("DEMO-BETA",False),("DEMO-GAMMA",False),("DEMO-ALPHA",True)):
            m=manifest_for(fixture.bundle,symbol,key="batch7-boundary" if boundary else "batch7-demo")
            budget=ModelBudget(m.budget)
            keys=list(POLICY) if symbol=="DEMO-GAMMA" else list(POLICY)[:7] if symbol=="DEMO-BETA" else None
            outcome=plan_research(m,fixture.bundle,ScriptedModel([draft(keys)]),budget)
            assert outcome.status=="completed"
            planned=outcome.planned
            policy=RuntimePolicy(backoff_seconds=0)
            suite=ToolSuite(ProviderGateway(policy=policy,cache=DiskCache(policy,Path(root)/m.run_key),fixture=fixture))
            registry=EvidenceRegistry(m,suite)
            # Explicit independent calls; deliberately not executing the ordered plan.
            receipts=[]
            if boundary:
                valid=proposal("get_financials",{"security_id":m.target_id})
                receipts.append(execute_step(planned,step(planned,"historical_revenue"),registry,
                    ScriptedModel([actions(proposal("shell",{"command":"synthetic injected action"}),
                        proposal("get_financials",{"security_id":m.peer_ids[0]}),
                        proposal("get_financials",{"ticker":"invalid"}),valid,valid),over_fanout]),budget))
            elif symbol=="DEMO-ALPHA":
                receipts.append(execute_step(planned,step(planned,"historical_revenue"),registry,
                    ScriptedModel([source_action("get_financials",m.target_id),cagr,finish]),budget))
                receipts.append(execute_step(planned,step(planned,"margins"),registry,ScriptedModel([margins,finish]),budget))
                receipts.append(execute_step(planned,step(planned,"price_vs_benchmark"),registry,
                    ScriptedModel([actions(proposal("get_price_history",{"security_id":m.target_id}),
                        proposal("get_price_history",{"security_id":m.benchmark_id})),returns,relative,finish]),budget))
            elif symbol=="DEMO-BETA":
                receipts.append(execute_step(planned,step(planned,"recent_news_catalysts"),registry,
                    ScriptedModel([source_action("search_news",m.target_id),finish]),budget))
            else:
                receipts.append(execute_step(planned,step(planned,"peer_valuation"),registry,
                    ScriptedModel([source_action("get_peers_metrics",m.target_id),finish]),budget))
                receipts.append(execute_step(planned,step(planned,"business_overview"),registry,
                    ScriptedModel([source_action("get_financials",m.target_id),finish]),budget))
            snap=suite.snapshot(); checks=verify(snap)
            traces.append({"manifest":m.model_dump(mode="json"),"planner":outcome.model_dump(mode="json"),
                "steps":[r.model_dump(mode="json") for r in receipts],"ledger":snap.model_dump(mode="json"),"verified":checks})
    return {"scope":"Scripted model decisions; actual local fictional fixture tools. Independent step exercises, not full plan/orchestration.",
        "runs":traces}


def replay(path):
    raw=path.read_text(encoding="utf-8")
    if not raw.endswith("\n"): raise ValueError("Noncanonical probe")
    artifact=parse_canonical_json(raw[:-1])
    fixture=FixtureAdapter.from_generated()
    approved={e.record_id:e for e in fixture.bundle.evidence}
    summary=[]
    for run in artifact["runs"]:
        manifest=validate_manifest(RunManifest.model_validate_json(canonical_json(run["manifest"])),fixture.bundle)
        outcome=PlannerOutcome.model_validate_json(canonical_json(run["planner"]))
        if outcome.planned.plan.run_id!=manifest.run_id: raise ValueError("Wrong plan run")
        snap=RegistrySnapshot.model_validate_json(canonical_json(run["ledger"]))
        checks=verify(snap)
        if checks!=run["verified"]: raise ValueError("Ledger verification count mismatch")
        records={t.tool_id:t for t in snap.tools}
        uses={}
        allowed_security={manifest.target_id,*manifest.peer_ids,manifest.benchmark_id}
        for tid,record in records.items():
            uses[tid]={}
            for rid,obj in values_from(record.output).items():
                if isinstance(obj,ApprovedEvidence): continue
                ctx=getattr(obj,"context",None)
                sid=ctx.security_id if ctx else obj.security_id
                if sid not in allowed_security: raise ValueError("Out-of-run source identity")
                if isinstance(obj,(Observation,CalculatedMetric)) and obj.status!="available": continue
                ev=approved.get(rid)
                if isinstance(obj,CalculatedMetric):
                    ev=ApprovedEvidence(evidence_id=stable_id("ev","calculation",rid,None),
                        kind="calculation",record_id=rid)
                if ev: uses[tid][rid]=(obj,ev)
        proxy=SimpleNamespace(records=records,uses=uses)
        seen=[]; calls=[]; completed={}; attempts=list(outcome.attempts)
        for item in run["steps"]:
            receipt=StepReceipt.model_validate_json(canonical_json(item))
            result=receipt.result
            step=next(s for s in outcome.planned.plan.steps if s.step_id==result.step_id)
            if result.run_id!=manifest.run_id or result.plan_id!=outcome.planned.plan.plan_id or not set(step.prerequisite_result_ids)<=completed.keys():
                raise ValueError("Wrong run, plan or completed prerequisite")
            for event in receipt.proposals:
                if event.request:
                    if event.request.run_id!=manifest.run_id or event.request.step_id!=step.step_id or event.request.tool not in step.tool_hints:
                        raise ValueError("Wrong dispatched request scope")
                    calls.append(event.request.ordinal)
                if event.verified_tool_id:
                    record=records[event.verified_tool_id]
                    if record.tool!=event.tool: raise ValueError("Wrong actual tool kind")
                    allowed={e.evidence_id for _,e in uses[record.tool_id].values()}
                    if set(event.evidence_ids)!=allowed: raise ValueError("Invented or missing evidence")
                    seen.append(record.tool_id)
            prior=tuple(t for r in step.prerequisite_result_ids for t in completed[r].verified_tool_ids)
            if assess(step,proxy,receipt.verified_tool_ids,prior)!=(result.status,result.evidence_ids):
                raise ValueError("Saved step completion differs from typed evidence")
            if result.status=="completed": completed[result.result_id]=receipt
            attempts.extend(receipt.attempts)
        if seen!=list(records) or calls!=list(range(1,len(calls)+1)) or len(calls)>manifest.budget.max_total_tool_calls:
            raise ValueError("Unaccounted tool invocation")
        if [a.ordinal for a in attempts]!=list(range(1,len(attempts)+1)) or len(attempts)>manifest.budget.max_model_calls:
            raise ValueError("Model attempt inventory mismatch")
        summary.append({"run":manifest.run_key,"steps":len(run["steps"]),"tools":len(calls),
            "scripted_model_calls":len(attempts),"verified":checks})
    return summary


if __name__=="__main__":
    parser=argparse.ArgumentParser();group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--output",type=Path); group.add_argument("--verify",type=Path)
    args=parser.parse_args()
    if args.verify:
        print(canonical_json(replay(args.verify))); sys.exit(0)
    result=run()
    args.output.write_text(canonical_json(result)+"\n",encoding="utf-8")
    for run in result["runs"]:
        print(run["manifest"]["run_key"],[(r["result"]["status"],len(r["result"]["call_ids"]),r["termination"]) for r in run["steps"]],run["verified"])
