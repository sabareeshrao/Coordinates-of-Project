"""Produce and verify a readable index of actual compressed trace artifacts."""
from __future__ import annotations
import argparse
import gzip
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from data_contracts import canonical_json, digest_text
from hashlib import sha256
from orchestration import RunTrace
from orchestration_verify import verify_trace
from tools.orchestration_probe import stats


def index(paths):
    runs=[]
    for path in sorted(paths):
        packed=path.read_bytes()
        raw=gzip.decompress(packed).decode("utf-8")
        trace=RunTrace.model_validate_json(raw)
        if raw!=canonical_json(trace.model_dump(mode="json"))+"\n": raise ValueError("Noncanonical artifact")
        verification=verify_trace(trace)
        s=trace.state
        runs.append({"file":path.name,"compressed_sha256":sha256(packed).hexdigest(),
            "canonical_json_sha256":digest_text(raw),"summary":stats(trace),"verification":verification,
            "events":[e.model_dump(mode="json") for e in s.events],
            "model_attempts":[{"ordinal":a.ordinal,"phase":a.phase,"status":a.status,"validation_retry":a.validation_retry,
                "usage":a.usage.model_dump(mode="json") if a.usage else None} for a in s.attempts],
            "steps":[{"step_id":r.result.step_id,"result_id":r.result.result_id,"plan_id":r.result.plan_id,
                "status":r.result.status,"termination":r.termination,"call_ids":r.result.call_ids,
                "verified_tool_ids":r.verified_tool_ids,"evidence_count":len(r.result.evidence_ids),
                "proposed":len(r.proposals),"admitted":len(r.result.call_ids),
                "rejected":len(r.proposals)-len(r.result.call_ids)} for r in s.steps],
            "replans":[{"after_result_id":r.after_result_id,
                "decision":r.decision.model_dump(mode="json") if r.decision else None,
                "amendment_evidence_ids":r.amendment_evidence_ids,"blocked_step_ids":r.blocked_step_ids} for r in s.replans]})
    return {"scope":"Actual LangGraph events with scripted model responses and fictional fixture data; no real model or market trials.","runs":runs}


if __name__=="__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("directory",type=Path)
    parser.add_argument("--check",action="store_true"); args=parser.parse_args()
    paths=list(args.directory.glob("batch8-graph-*.json.gz"))
    if not paths: raise ValueError("No traces")
    target=args.directory/"batch8-event-index.json"
    body=canonical_json(index(paths))+"\n"
    if args.check:
        if target.read_text(encoding="utf-8")!=body: raise ValueError("Index does not match actual verified traces")
        print(f"Verified {len(paths)} traces and readable event index")
    else:
        target.write_text(body,encoding="utf-8")
        print(f"Indexed {len(paths)} actual traces")
