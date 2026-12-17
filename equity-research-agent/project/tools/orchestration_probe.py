"""Run actual StateGraph with scripted model responses and real fixture tools."""
from __future__ import annotations
import argparse
import gzip
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

from agent_model import ScriptedModel
from data_contracts import canonical_json, parse_canonical_json
from executor import ActionBatch
from orchestration import ResearchSession, RunTrace
from planner import PlanDraft, POLICY, review_date
from provider_adapters import FixtureAdapter
from replanner import ReplanDraft
from research_state import Budget
from tools.agent_probe import (actions, calculate, cagr, draft, finish, manifest_for,
    margins, payload, proposal, relative, returns, source_action)


def decision(action="continue", keys=(), reason=None):
    return {"action":action,"remaining_keys":list(keys),"reason":reason or
        ("continue_remaining" if action=="continue" else "finish_coverage_review")}


class AdaptiveScript:
    """Deterministic reference service; decisions are scripted, not LLM reasoning."""
    def __init__(self, *, amend=False, all_periods=False, early=False, invalid_initial=False, initial_keys=None):
        self.amend=amend; self.all_periods=all_periods; self.early=early
        self.invalid_initial=invalid_initial; self.initial_keys=initial_keys
        self.amended=False; self.planned=False

    def __call__(self,schema,messages):
        p=payload(messages)
        if schema is PlanDraft:
            if self.invalid_initial and not self.planned:
                self.planned=True; return {}
            return draft(self.initial_keys or list(POLICY))
        if schema is ReplanDraft:
            if self.early: return decision("finish")
            remaining=p["remaining_keys"]; viable=p["eligible_keys"]
            if self.amend and not self.amended and p["candidate_investigations"]:
                candidates=sorted(p["candidate_investigations"])
                # Real observed fiscal data supplies date and margin ingredients.
                # Pick older operating-income/revenue ratio for investigating
                # differences from the most recent period, not invented trends.
                from decimal import Decimal
                values={}
                for item in p["fiscal_observations"]:
                    values.setdefault(item["period"],{})[item["metric"]]=Decimal(item["quantity"]["amount"])
                if not self.all_periods:
                    latest=max(values)
                    def contrast(key):
                        v=values[review_date(key).isoformat()]; last=values[latest]
                        return abs(v["operating_income"]/v["revenue"]-last["operating_income"]/last["revenue"])
                    candidates=[max(candidates,key=contrast)]
                # Append new work after actual available revenue prerequisite;
                # keep all eligible original work.
                keys=candidates+viable
                if len(keys)<=p["remaining_step_budget"]:
                    self.amended=True
                    return decision("modify",keys,"investigate_prior_margins")
            if not viable: return decision("finish")
            if viable!=remaining: return decision("modify",viable,"remove_blocked_dependencies")
            return decision()
        assert schema is ActionBatch
        topic=p["topic"]; current=p["current_results"]
        if topic=="historical_revenue":
            if not current: return source_action("get_financials",p["target_id"])
            if not any(r["tool"]=="python_calc" for r in current): return cagr(schema,messages)
        elif topic=="margins" or review_date(topic):
            if not current: return margins(schema,messages)
        elif topic=="price_vs_benchmark":
            if not current: return actions(proposal("get_price_history",{"security_id":p["target_id"]}),
                                           proposal("get_price_history",{"security_id":p["benchmark_id"]}))
            if not any(r["tool"]=="python_calc" for r in current):
                obs=p["evidence"]["observations"]
                if not {p["target_id"],p["benchmark_id"]}<={o["security_id"] for o in obs if o.get("metric")=="adjusted_close"}:
                    return finish(schema,messages)
                return returns(schema,messages)
            if sum(r["tool"]=="python_calc" for r in current)==2: return relative(schema,messages)
        elif not current:
            return source_action({"peer_valuation":"get_peers_metrics","recent_news_catalysts":"search_news"}.get(topic,"get_financials"),p["target_id"])
        return finish(schema,messages)


def model_for(script):
    return ScriptedModel([script]*100)


def run(symbol, *, amend=False, all_periods=False, early=False, invalid_initial=False, runner=None, budget=None):
    fixture=FixtureAdapter.from_generated()
    manifest=manifest_for(fixture.bundle,symbol,key="batch8-graph",budget=budget)
    return ResearchSession(manifest,model_for(AdaptiveScript(amend=amend,all_periods=all_periods,
        early=early,invalid_initial=invalid_initial)),fixture=fixture,runner=runner).run()


def stats(trace):
    s=trace.state
    return {"run":s.manifest.run_key,"status":s.status,"reason":s.reason,
        "plan_revisions":len(s.plans),"steps":len(s.steps),"step_statuses":[r.result.status for r in s.steps],
        "tool_calls":s.usage.admitted_tool_calls,"max_tools_per_step":max((len(r.result.call_ids) for r in s.steps),default=0),
        "model_calls":s.usage.model_calls,"validation_retries":s.usage.validation_retries,
        "fixture_transports":sum(len(t.transports) for t in trace.ledger.tools),
        "fixture_attempts":sum(len(a.audit.attempts) for t in trace.ledger.tools for a in t.transports),
        "cache_hits":sum(a.audit.cache_read=="hit" for t in trace.ledger.tools for a in t.transports),
        "events":len(s.events),"coverage":{c.section:c.status for c in s.coverage},
        "amendments":[[st.step_key for st in r.replacement.plan.steps] for r in s.replans if r.replacement],
        "reported_tokens":s.reported_tokens,"elapsed_ms":s.usage.elapsed_ms}


if __name__=="__main__":
    parser=argparse.ArgumentParser(); group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--output",type=Path); group.add_argument("--verify",type=Path)
    parser.add_argument("--symbol",default="DEMO-ALPHA",choices=["DEMO-ALPHA","DEMO-BETA","DEMO-GAMMA"])
    parser.add_argument("--amend",action="store_true"); parser.add_argument("--all-periods",action="store_true")
    parser.add_argument("--invalid-initial",action="store_true")
    parser.add_argument("--max-model-calls",type=int,default=40)
    args=parser.parse_args()
    if args.verify:
        from orchestration_verify import verify_trace
        raw=(gzip.decompress(args.verify.read_bytes()).decode("utf-8") if args.verify.suffix==".gz" else args.verify.read_text(encoding="utf-8"))
        obj=parse_canonical_json(raw[:-1])
        trace=RunTrace.model_validate_json(canonical_json(obj))
        if raw!=canonical_json(trace.model_dump(mode="json"))+"\n": raise ValueError("Noncanonical trace")
        print(canonical_json(verify_trace(trace)))
    else:
        trace=run(args.symbol,amend=args.amend,all_periods=args.all_periods,invalid_initial=args.invalid_initial,budget=Budget(max_model_calls=args.max_model_calls))
        from orchestration_verify import verify_trace
        verify_trace(trace)
        raw=(canonical_json(trace.model_dump(mode="json"))+"\n").encode()
        args.output.write_bytes(gzip.compress(raw,mtime=0) if args.output.suffix==".gz" else raw)
        print(canonical_json(stats(trace)))
