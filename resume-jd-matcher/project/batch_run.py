"""Run the same local batch pipeline as Streamlit; explicit synthetic-only live option."""
import argparse
from pathlib import Path
import os
import json
from batch_pipeline import read_local, folder_inputs, run_batch, InputDocument
from demo_services import SyntheticService
from batch_metrics import load_price
from extraction import InstructorProvider, ProviderFault
from rubric import InstructorRubricProvider
from exports import comparison_csv, scorecards_zip

ROOT=Path(__file__).resolve().parent
def demo_inputs(single=False):
    folder=ROOT/"fixtures/generated"
    def find(id): return read_local(next(folder.glob(id+".*")))
    docs=[find("R001")] if single else [find("R001"),find("R002"),InputDocument("broken.pdf",b"not a pdf"),find("R007"),find("R027")]
    return find("JD001"),docs

def services(live=False,*,exercise_retry=False):
    if not live:
        local=SyntheticService(exercise_retry=exercise_retry)
        return local,local,None
    adapter=InstructorProvider.from_environment(authorized=True)
    return adapter,InstructorRubricProvider(adapter),load_price(os.environ.get("MATCHER_PRICING_FILE"),adapter.model)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--demo",action="store_true")
    p.add_argument("--jd",type=Path)
    p.add_argument("--folder",type=Path)
    p.add_argument("--live",action="store_true")
    p.add_argument("--output",type=Path,default=ROOT/"results")
    a=p.parse_args()
    try:
        if a.demo:
            if a.jd or a.folder or a.live: raise ValueError("demo_offline_only")
            jd,docs=demo_inputs()
        elif a.jd and a.folder: jd,docs=read_local(a.jd),folder_inputs(a.folder)
        else: raise ValueError("provide_demo_or_jd_and_folder")
        ex,rubric,price=services(a.live,exercise_retry=a.demo)
        batch=run_batch(jd,docs,ex,rubric,price=price)
        # Explicit local destination only. Exclusive writes prevent replacing prior results.
        a.output.mkdir(parents=True,exist_ok=True)
        for name,data in (("comparison.csv",comparison_csv(batch)),("scorecards.zip",scorecards_zip(batch))):
            with (a.output/name).open("xb") as stream: stream.write(data)
        print(json.dumps({"job_status":batch.job_status,"documents":len(batch.items),"statuses":[i.scorecard.processing.status for i in batch.items],
                          "live":a.live,"rate_limit_observed":batch.rate_limit_observed}))
        return 0 if batch.job_status=="validated" else 2
    except (ValueError,OSError,StopIteration,ProviderFault):
        print(json.dumps({"status":"blocked","reason":"invalid_input_output_or_missing_authorized_provider"}))
        return 2

if __name__=="__main__":
    raise SystemExit(main())
