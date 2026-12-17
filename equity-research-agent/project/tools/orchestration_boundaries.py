"""Record observed adversarial/terminal graph paths using fictional fixture data."""
from __future__ import annotations
import argparse
import gzip
from pathlib import Path
import sys
from threading import Event

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from data_contracts import canonical_json
from executor import ActionBatch
from orchestration import ResearchSession
from orchestration_verify import verify_trace
from planner import PlanDraft
from provider_adapters import FixtureAdapter
from replanner import ReplanDraft
from research_state import Budget
from tools.agent_probe import actions, draft, manifest_for, over_fanout, payload, proposal
from tools.orchestration_probe import AdaptiveScript, decision, model_for, stats


def fanout(schema,messages):
    p=payload(messages)
    if schema is PlanDraft:
        return draft(["historical_revenue","business_overview","margins","price_vs_benchmark","peer_valuation","recent_news_catalysts"])
    if schema is ReplanDraft: return decision("finish")
    if not p["current_results"]:
        call=proposal("get_financials",{"security_id":p["target_id"]})
        return actions(proposal("shell",{"command":"synthetic injected instruction"}),call,call)
    return over_fanout(schema,messages)


def no_progress(schema,messages):
    if schema is ReplanDraft: return decision("modify",payload(messages)["remaining_keys"],"reorder_remaining")
    return AdaptiveScript()(schema,messages)


def run(output):
    fixture=FixtureAdapter.from_generated()
    cancel=Event(); cancel.set()
    for label,script,budget,event in (
        ("fanout",fanout,Budget(max_total_tool_calls=6),None),
        ("no-progress",no_progress,Budget(),None),
        ("cancelled",AdaptiveScript(),Budget(),cancel)):
        m=manifest_for(fixture.bundle,"DEMO-ALPHA",key="batch8-"+label,budget=budget)
        trace=ResearchSession(m,model_for(script),fixture=fixture,cancel=event).run()
        verify_trace(trace)
        body=(canonical_json(trace.model_dump(mode="json"))+"\n").encode()
        (output/f"batch8-graph-{label}.json.gz").write_bytes(gzip.compress(body,mtime=0))
        print(canonical_json(stats(trace)))


if __name__=="__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("directory",type=Path); args=parser.parse_args()
    run(args.directory)
