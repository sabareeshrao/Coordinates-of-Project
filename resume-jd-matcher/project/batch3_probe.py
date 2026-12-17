"""Produce deterministic synthetic scorecards or explicitly opt into a live synthetic-only probe."""
import argparse
import json
from pathlib import Path

from batch2_probe import ScriptedProvider
from extraction import InstructorProvider, ProviderFault, ProviderResponse, run_extraction
from privacy import FixtureRegistry, prepare_document
from rubric import InstructorRubricProvider
from scorecard import assemble_scorecard

ROOT=Path(__file__).resolve().parent

class ScriptedRubric:
    label="scripted_offline"
    def __init__(self):
        self.calls=0
    def propose(self,view,job_view,job,matches):
        self.calls+=1
        line=next(l for l in view.text.splitlines() if l.startswith("SKILLS:"))
        return ProviderResponse({"items":[{"requirement_id":m.requirement_id,"criterion":m.criterion,
            "status":"partial" if m.criterion=="FastAPI" and m.supported else "met" if m.supported else "unknown",
            "evidence":{"document_id":view.document_id,"view_id":view.view_id,"quote":line} if m.supported else None}
            for m in matches]})

def get(id,registry):
    path=ROOT/"fixtures/generated"/registry.entries[id]["file"]
    return path.name,path.read_bytes()

def main():
    parser=argparse.ArgumentParser()
    opts=parser.add_mutually_exclusive_group()
    opts.add_argument("--check",action="store_true",help="Recreate the scripted audit and compare tracked JSON.")
    opts.add_argument("--live",action="store_true",help="Opt into live extraction and rubric of shipped R001/JD001 only; no tracked outputs.")
    args=parser.parse_args()
    registry=FixtureRegistry()
    candidate=json.loads((ROOT/"fixtures/sample_candidate.json").read_text())
    jobs=json.loads((ROOT/"fixtures/sample_job_specs.json").read_text())
    if args.live:
        try:
            provider=InstructorProvider.from_environment(authorized=True)
        except ProviderFault as exc:
            print(json.dumps({"status":"pending","flags":[exc.code.value],"provider_calls":0}))
            return 2
        rubric=InstructorRubricProvider(provider)
        c=run_extraction(*get("R001",registry),provider)
        j=run_extraction(*get("JD001",registry),provider)
        card=assemble_scorecard(c,j,prepare_document(*get("R001",registry),registry).approved,
                               prepare_document(*get("JD001",registry),registry).approved,rubric)
        # No raw response, evidence or personal data is printed, and no tracked file is changed.
        print(json.dumps({"status":card.processing.status,"attempts":card.processing.attempts,
            "warnings":card.processing.warnings,"rubric_provider":card.rubric_provider,
            "rubric_input_tokens":card.rubric_input_tokens,"rubric_output_tokens":card.rubric_output_tokens}))
        return 0 if card.processing.status=="completed" else 2
    reports=[]
    for job,case in zip(jobs,("required_verified_partial","unknown_required_withheld")):
        c=run_extraction(*get("R001",registry),ScriptedProvider([candidate]))
        j=run_extraction(*get(job["document_id"],registry),ScriptedProvider([job]))
        mock=ScriptedRubric()
        card=assemble_scorecard(c,j,prepare_document(*get("R001",registry),registry).approved,
                                prepare_document(*get(job["document_id"],registry),registry).approved,mock)
        reports.append({"case":case,"rubric_calls":mock.calls,"scorecard":card.model_dump(mode="json")})
    report={"scope":"Shipped synthetic records; real local extraction; scripted extraction and rubric. Not model performance or hiring suitability.",
            "live_provider_calls":0,"provider_token_usage":"unavailable","cases":reports}
    serialized=json.dumps(report,indent=2)+"\n"
    path=ROOT/"evals/batch3_scorecards.json"
    if args.check:
        assert path.read_text()==serialized
    else:
        path.write_text(serialized)
    print("2 scripted scorecards: "+", ".join(f"{r['case']}={r['scorecard']['score']}" for r in reports)+"; 0 live calls")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
