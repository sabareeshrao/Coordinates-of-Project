"""Capture a transparent one-run synthetic demo report and sanitized example exports."""
import argparse
from dataclasses import asdict
import json
from pathlib import Path

from batch_pipeline import run_batch
from batch_run import demo_inputs, services
from exports import comparison_csv, scorecard_markdown

ROOT=Path(__file__).resolve().parent

def stable(m):
    return {k:v for k,v in m.items() if k!="elapsed_seconds" and k!="calls"} | {
        "calls":[{k:v for k,v in c.items() if k!="seconds"} for c in m["calls"]]}

def signature(report):
    return {"job":stable(report["job_metrics"]),"items":[
        {k:v for k,v in item.items() if k!="metrics"} | {"metrics":stable(item["metrics"])}
        for item in report["items"]]}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--check",action="store_true");a=p.parse_args()
    jd,docs=demo_inputs()
    ex,rubric,price=services(exercise_retry=True)
    batch=run_batch(jd,docs,ex,rubric,price=price)
    # Canonical JSON conversion also normalizes tuple/list representation.
    report=json.loads(json.dumps({"scope":"One local scripted synthetic demo run; observed wall times, not provider latency or benchmark.",
        "live_provider_calls":0,"batch_elapsed_seconds":batch.elapsed_seconds,"job_status":batch.job_status,
        "job_metrics":asdict(batch.job_metrics),
        "items":[{"review_id":i.review_id,"status":i.scorecard.processing.status,
                  "evidence_score":i.scorecard.score,"warnings":i.scorecard.processing.warnings,
                  "metrics":asdict(i.metrics)} for i in batch.items]}))
    target=ROOT/"evals/batch4_demo_report.json"
    if a.check:
        assert signature(json.loads(target.read_text()))==signature(report)
    else:
        target.write_text(json.dumps(report,indent=2)+"\n")
        (ROOT/"evals/batch4_demo_comparison.csv").write_bytes(comparison_csv(batch))
        folder=ROOT/"evals/batch4_demo_scorecards";folder.mkdir(exist_ok=True)
        for item in batch.items:
            (folder/(item.review_id+".md")).write_text(scorecard_markdown(item,batch))
    print(f"5 synthetic reviews: {[i.scorecard.processing.status for i in batch.items]}; {sum(len(i.metrics.calls) for i in batch.items)} document service calls + {len(batch.job_metrics.calls)} shared JD call; 0 live calls.")
    print(f"Observed local demo elapsed {batch.elapsed_seconds:.4f}s; not a live-provider measurement.")
if __name__=="__main__": main()
