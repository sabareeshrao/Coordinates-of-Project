"""Reproducible 50-document workload: real local parsing + scripted simulated service."""
import argparse
from collections import Counter
from dataclasses import asdict
import hashlib
from pathlib import Path
import statistics
import threading
import time

from batch_pipeline import InputDocument, read_local, run_batch
from benchmark_run import write_json
from demo_services import SyntheticService
from evaluation import load_json
from extraction import ProviderResponse
from privacy import FixtureRegistry

ROOT=Path(__file__).resolve().parent
REPEATS=("R001","R002","R003","R004","R006","R007","R008","R010","R011","R012","R013","R014","R016","R017","R018","R019","R020","R022")
SIMULATED_DELAY_SECONDS=.015

class WorkloadService(SyntheticService):
    """Inject one exhaustion and deterministic retry, and measure actual admitted call overlap."""
    def __init__(self):
        super().__init__(exercise_retry=True)
        self.lock=threading.Lock();self.active=0;self.peak=0
    def measured(self,function,*args):
        with self.lock:
            self.active+=1;self.peak=max(self.peak,self.active)
        try:
            time.sleep(SIMULATED_DELAY_SECONDS)
            return function(*args)
        finally:
            with self.lock:self.active-=1
    def extract_once(self,view,response_model,feedback):
        def call():
            if view.document_id=="R005": return ProviderResponse({})
            return super(WorkloadService,self).extract_once(view,response_model,feedback)
        return self.measured(call)
    def propose(self,*args):
        return self.measured(super().propose,*args)

def workload_inputs():
    registry=FixtureRegistry()
    def doc(id):
        entry=registry.entries[id];d=read_local(ROOT/"fixtures/generated"/entry["file"])
        if d.input_flag or registry.lookup(d.filename,d.data)!=entry: raise ValueError("fixture_integrity")
        return d
    ids=sorted(id for id in registry.entries if id.startswith("R"))+list(REPEATS)
    docs=[doc(i) for i in ids]+[InputDocument("malformed.pdf",b"synthetic invalid PDF"),InputDocument("malformed.docx",b"synthetic invalid DOCX")]
    ids+=["MALFORMED-PDF","MALFORMED-DOCX"]
    assert len(ids)==len(docs)==50
    return doc("JD001"),docs,ids

def percentile(values,p):
    values=sorted(values)
    if not values: return None
    index=(len(values)-1)*p
    lower=int(index);upper=min(lower+1,len(values)-1)
    return values[lower]+(values[upper]-values[lower])*(index-lower)

def capture():
    jd,docs,ids=workload_inputs()
    svc=WorkloadService()
    batch=run_batch(jd,docs,svc,svc)
    rows=[]
    for item,id,doc in zip(batch.items,ids,docs):
        m=item.metrics
        rows.append({"review_id":item.review_id,"input_fixture_id":id,"input_sha256":hashlib.sha256(doc.data).hexdigest(),
                     "extraction_status":item.extraction_status,"scorecard_status":item.scorecard.processing.status,
                     "warnings":item.scorecard.processing.warnings,"metrics":asdict(m)})
    times=[r["metrics"]["elapsed_seconds"] for r in rows]
    validated=sum(i.extraction_status=="validated" for i in batch.items)
    return {"scope":"50 local synthetic input documents, real parsers and scripted service with fixed simulated delay; NOT real-provider throughput or benchmark accuracy.",
            "fixture_plan":"30 original shipped resumes once, 18 explicit repeat instances, 2 intentionally malformed synthetic inputs; one shared JD; R005 forced validation exhaustion; R001 first-response retry on both instances.",
            "service":"scripted_offline","simulated_delay_seconds_per_admitted_call":SIMULATED_DELAY_SECONDS,"documents":50,
            "extraction_status_counts":dict(Counter(i.extraction_status for i in batch.items)),
            "scorecard_status_counts":dict(Counter(i.scorecard.processing.status for i in batch.items)),
            "validation_retry_histogram":dict(Counter(str(i.metrics.validation_retries) for i in batch.items)),
            "total_document_extraction_attempts":sum(i.metrics.extraction_attempts for i in batch.items),
            "total_document_retries":sum(i.metrics.validation_retries for i in batch.items),
            "total_document_service_calls":sum(len(i.metrics.calls) for i in batch.items),
            "peak_document_workers":batch.peak_document_workers,"peak_simulated_service_calls":svc.peak,
            "wall_seconds":batch.elapsed_seconds,"throughput_documents_per_second":50/batch.elapsed_seconds,
            "validated_documents_per_second":validated/batch.elapsed_seconds,
            "worker_latency_seconds":{"denominator":len(times),"mean":statistics.mean(times),"p50":percentile(times,.5),"p95":percentile(times,.95),
                "policy":"worker elapsed including parse/extraction/rubric, excludes queue wait; all 50 including failed/flagged; linear interpolation on sorted (n−1)p"},
            "provider_token_usage":None,"provider_cost_usd":None,"live_provider_calls":0,
            "job_metrics":asdict(batch.job_metrics),"rows":rows}

def stable(report):
    def metric(m):
        return {k:v for k,v in m.items() if k not in {"elapsed_seconds","calls"}} | {"calls":[{k:v for k,v in c.items() if k!="seconds"} for c in m["calls"]]}
    return {k:v for k,v in report.items() if k not in {"wall_seconds","throughput_documents_per_second","validated_documents_per_second",
        "worker_latency_seconds","peak_document_workers","peak_simulated_service_calls","job_metrics","rows"}} | {
        "job_metrics":metric(report["job_metrics"]),"rows":[{k:v for k,v in r.items() if k!="metrics"} | {"metrics":metric(r["metrics"])} for r in report["rows"]]}

def main():
    p=argparse.ArgumentParser();p.add_argument("--check",action="store_true");a=p.parse_args()
    import json
    report=json.loads(json.dumps(capture()))
    assert 1<=report["peak_document_workers"]<=5 and 1<=report["peak_simulated_service_calls"]<=5
    assert [r["review_id"] for r in report["rows"]]==[f"DOC-{i:03d}" for i in range(1,51)]
    path=ROOT/"evals/batch5_workload.json"
    if a.check: assert stable(load_json(path))==stable(report)
    else: write_json(path,report)
    print(json.dumps({k:report[k] for k in ("documents","extraction_status_counts","scorecard_status_counts","validation_retry_histogram","peak_document_workers",
        "peak_simulated_service_calls","wall_seconds","throughput_documents_per_second","worker_latency_seconds","live_provider_calls")},indent=2))
if __name__=="__main__": main()
