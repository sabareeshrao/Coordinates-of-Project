"""Reproduce local fixture outcomes and scripted extraction audit, never a provider call."""
from dataclasses import asdict
import argparse
import json
from pathlib import Path

from extraction import ProviderFault, ProviderResponse, FaultCode, run_extraction
from privacy import FixtureRegistry, prepare_document

ROOT=Path(__file__).resolve().parent

class ScriptedProvider:
    label="scripted_offline"
    def __init__(self,responses):
        self.responses=list(responses)
        self.calls=0
    def extract_once(self,view,response_model,feedback):
        self.calls+=1
        value=self.responses.pop(0)
        if isinstance(value,Exception):
            raise value
        return ProviderResponse(value)  # No token measurements for a scripted response.

def main():
    args=argparse.ArgumentParser()
    args.add_argument("--check",action="store_true")
    opt=args.parse_args()
    registry=FixtureRegistry()
    def get(id):
        p=ROOT/"fixtures/generated"/registry.entries[id]["file"]
        return p.name,p.read_bytes()
    local=[]
    for id in registry.entries:
        result=prepare_document(*get(id),registry)
        local.append({"id":id,"status":result.status,"flags":list(result.flags),
                      "approved":result.approved is not None})
    candidate=json.loads((ROOT/"fixtures/sample_candidate.json").read_text())
    job=json.loads((ROOT/"fixtures/sample_job_specs.json").read_text())[0]
    cases=[("retry_then_success","R001",[dict(candidate,skills=[42]),candidate]),
           ("typed_job","JD001",[job]),
           ("validation_exhaustion","R001",[{}]*4),
           ("terminal_rate_limit","R001",[ProviderFault(FaultCode.RATE_LIMIT)]),
           ("layout_review_no_provider","R009",[])]
    reports=[]
    for case,id,responses in cases:
        scripted=ScriptedProvider(responses)
        r=run_extraction(*get(id),scripted,registry=registry)
        reports.append({"case":case,"id":id,"status":r.status,"flags":list(r.flags),
                        "calls":scripted.calls,"retry_count":r.retry_count,
                        "attempts":[asdict(a) for a in r.attempts]})
    result={"scope":"synthetic fixtures; real local parsing; scripted provider; no live model",
            "fixture_count":len(local),"approved":sum(x["approved"] for x in local),"local":local,
            "scripted_cases":reports,"live_provider_calls":0,"provider_token_usage":"unavailable"}
    path=ROOT/"evals/batch2_validation_report.json"
    serialized=json.dumps(result,indent=2)+"\n"
    if opt.check:
        assert path.read_text()==serialized
    else:
        path.write_text(serialized)
    print(f"{len(local)} local fixtures; {result['approved']} approved; {len(local)-result['approved']} flagged; {len(reports)} scripted scenarios")

if __name__=="__main__":
    main()
