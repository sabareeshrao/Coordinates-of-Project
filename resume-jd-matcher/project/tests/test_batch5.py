"""Gold provenance, metric mathematics, captured evaluation and robustness regressions."""
from copy import deepcopy
import asyncio
import json
from pathlib import Path
import threading
import time

import pytest

from adversarial_eval import capture as adversarial_capture
from batch_pipeline import process_batch
from batch_run import demo_inputs
from benchmark_run import baseline_python, fixtures, load_json, pending, preflight_baseline, sanitize_baseline, stripped_times, capture_enhanced
from demo_services import SyntheticService
from evaluation import metric, evaluate, split_duration, date_value, subset, INVALID, baseline_projection
from gold_build import build
from identity_eval import pair_report
from privacy import FixtureRegistry
from reference_eval import reference, agreement
from workload_eval import capture as workload_capture, stable, percentile

ROOT=Path(__file__).resolve().parents[1]

@pytest.fixture(scope="module")
def gold(): return load_json(ROOT/"evals/gold_v1.json")

@pytest.fixture(scope="module")
def saved(): return load_json(ROOT/"evals/batch5_scripted_outputs.json")

def test_gold_version_provenance_and_all_spans(gold):
    assert gold==build() and len(gold["records"])==15
    registry=FixtureRegistry();cases=fixtures(gold,registry)
    assert len(cases)==15 and {r["format"] for r,_ in cases}=={"pdf","docx"}
    assert {r["layout"] for r,_ in cases}=={"plain","table","two-column","image-only","sparse"}
    assert sum(r["format"]=="pdf" for r,_ in cases)==9
    for r,_ in cases:
        text="\n".join(registry.records[r["id"]]["known_text"])
        proofs=[s["evidence"] for s in r["skills"] or []]
        for role in r["roles"] or []:
            proofs.extend([role[k]["evidence"] for k in ("title","company","start","end")]);proofs.append(role["role_evidence"])
        if r["unknown_evidence"]: proofs.append(r["unknown_evidence"])
        for p in proofs:
            assert text[p["start"]:p["end"]]==p["quote"] and p["quote"]

def test_actual_saved_outputs_metrics_and_reproduction(gold,saved):
    result=evaluate(gold,saved,"enhanced")
    recorded=load_json(ROOT/"evals/batch5_scripted_metrics.json")
    assert result==recorded["enhanced_regression"]
    assert result["statuses"]=={"validated":12,"flagged":3}
    assert result["micro"]==metric(100,0,8)
    assert result["dates"]["known_calendar_slots"]==23
    assert result["dates"]["exact_calendar"]==22
    assert result["dates"]["unknown_preserved"]==4
    assert result["unknown_inventory"]["roles"]=={"unobserved":2}
    assert result["failure_examples"]==["R009","R027","R030"]
    assert recorded["baseline_model_metrics"] is None and recorded["live_enhanced_model_metrics"] is None
    reg=FixtureRegistry();output=capture_enhanced(fixtures(gold,reg),SyntheticService(exercise_retry=True),reg)
    assert stripped_times(output)==stripped_times(saved)

@pytest.mark.parametrize("tp,fp,fn,precision,recall,f1",[(2,1,1,2/3,2/3,2/3),(0,0,3,None,0,0),
    (0,3,0,0,None,0),(0,0,0,None,None,None),(1,0,0,1,1,1)])
def test_denominators(tp,fp,fn,precision,recall,f1):
    m=metric(tp,fp,fn)
    assert (m["precision"],m["recall"],m["f1"])==(precision,recall,f1)

def single(gold,saved,id="R001"):
    return subset(gold,[id]),deepcopy(next(r for r in saved if r["id"]==id))

def test_skill_duplicates_invention_and_invalid(gold,saved):
    g,row=single(gold,saved)
    row["data"]["skills"]=["Python"," python ","SQL","Git","Kotlin",{"invalid":True}]
    result=evaluate(g,[row],"enhanced")
    m=result["fields"]["skills"]
    assert (m["tp"],m["fp"],m["fn"],m["invalid_predictions"])==(3,2,1,1)

def test_precision_overclaim_and_wrong_role(gold,saved):
    g,row=single(gold,saved)
    r=row["data"]["experience"][0]
    r["start"].update(day=1,precision="day")
    result=evaluate(g,[row],"enhanced")
    assert result["fields"]["start"]["fp"]==result["fields"]["start"]["fn"]==1
    assert result["dates"]["exact_calendar"]==1 and result["dates"]["incorrect_calendar"]==1
    r["company"]="Other Fictional Studio"
    result=evaluate(g,[row],"enhanced")
    assert result["fields"]["end"]["tp"]==0 and result["fields"]["end"]["fp"]==1 and result["fields"]["end"]["fn"]==1

def test_unknown_end_not_guessed_and_missing_not_success(gold,saved):
    g,row=single(gold,saved,"R005")
    assert evaluate(g,[row],"enhanced")["dates"]["unknown_preserved"]==1
    r=row["data"]["experience"][0];r["end_status"]="ended";r["end"]={"year":2024,"month":None,"day":None,"precision":"year"}
    result=evaluate(g,[row],"enhanced")
    assert result["dates"]["unknown_guessed"]==1 and result["fields"]["end"]["fp"]==1
    row["status"]="failed";row["data"]=None
    result=evaluate(g,[row],"enhanced")
    assert result["dates"]["unknown_unobserved"]==1 and result["fields"]["skills"]["fn"]==4
    assert evaluate(g,[],"enhanced")["statuses"]=={"missing_output":1}

def test_ongoing_is_not_calendar_date(gold,saved):
    g,row=single(gold,saved,"R004")
    result=evaluate(g,[row],"enhanced")
    assert result["dates"]["ongoing_exact"]==1 and result["dates"]["known_calendar_slots"]==1
    r=row["data"]["experience"][0];r["end_status"]="ended";r["end"]={"year":2026,"month":12,"day":16,"precision":"day"}
    result=evaluate(g,[row],"enhanced")
    assert result["dates"]["ongoing_exact"]==0 and result["fields"]["end"]["fp"]==1

def test_conflicting_duplicate_dates_no_exact_slot_credit(gold,saved):
    g,row=single(gold,saved)
    extra=deepcopy(row["data"]["experience"][0]);extra["start"]={"year":2021,"month":None,"day":None,"precision":"year"}
    row["data"]["experience"].append(extra)
    result=evaluate(g,[row],"enhanced")
    assert result["fields"]["title"]["tp"]==1 and result["fields"]["start"]["tp"]==1 and result["fields"]["start"]["fp"]==1
    assert result["dates"]["incorrect_calendar"]==1 and result["dates"]["exact_calendar"]==1

def test_reject_duplicate_and_extra_output_ids(gold,saved):
    g,row=single(gold,saved)
    with pytest.raises(ValueError): evaluate(g,[row,row],"enhanced")
    with pytest.raises(ValueError): evaluate(g,[dict(row,id="R999")],"enhanced")

@pytest.mark.parametrize("duration,expected",[
    ("2020-2022",("2020","2022")),("Sep 2019 - current",("2019-09","ongoing")),
    ("2022-04-15 – 2024-10-03",("2022-04-15","2024-10-03")),
    ("2023 - not stated",("2023",None)),("02/03/2022 - 2024",(INVALID,"2024")),
    ("four years",(INVALID,INVALID)),("2022-04-15-2024-10-03",(INVALID,INVALID)),
])
def test_native_duration_policy(duration,expected):
    assert split_duration(duration)==expected

def test_baseline_schema_projection_and_sanitization(gold):
    raw={"name":"Fictional Test Person","email":"private@example.invalid","skills":{"languages":["Python","SQL","SQL"],
            "frameworks":["FastAPI"],"tools":["Git"],"soft_skills":["private@example.invalid"]},
          "experience":[{"title":"Backend Developer","company":"Fictional Studio 01","duration":"03/2021 - 11/2025",
             "highlights":["private@example.invalid"]}],"recommendation":"Hire"}
    clean=sanitize_baseline(raw)
    assert "private@example.invalid" not in json.dumps(clean) and "name" not in clean and "recommendation" not in clean
    g=subset(gold,["R001"])
    m=evaluate(g,[{"id":"R001","status":"parsed","data":clean}],"baseline")
    assert m["fields"]["skills"]["tp"]==4 and m["fields"]["skills"]["fp"]==1
    assert m["dates"]["exact_calendar"]==2
    bad=evaluate(g,[{"id":"R001","status":"parsed","data":{"experience":[{"invalid":True}]}}],"baseline")
    assert bad["fields"]["title"]["invalid_predictions"]==1 and bad["fields"]["end"]["invalid_predictions"]==1

def test_pending_no_manufactured_model_metrics():
    report=pending(False,{"pypdf":"4.3.1"})
    assert report["status"]=="Pending" and report["baseline_live_worker_attempts"]==report["enhanced_live_calls"]==0
    assert report["baseline_metrics"] is report["enhanced_metrics"] is None
    assert len(report["prerequisites"])==1

def test_reference_groups_and_correlation_tie_handling():
    r=reference();assert len(r["rows"])==10 and r["unranked"]==["R027"]
    assert len(r["reference_groups"][0]["tied_ids"])==5 and r["live_agreement"]["spearman"] is None
    assert agreement({"A":3,"B":2,"C":1},{"A":3,"B":2,"C":1})["spearman"]==1
    assert agreement({"A":3,"B":2,"C":1},{"A":1,"B":2,"C":3})["spearman"]==-1
    tied=agreement({"A":3,"B":3,"C":3,"D":3,"E":1},{"A":3,"B":2,"C":1,"D":0,"E":None})
    assert tied["comparable_pairs"]==4 and tied["spearman"] is None and tied["strict_top_three"] is None
    assert tied["top_three_overlap"]["intersection"]==3 and tied["top_three_overlap"]["union"]==4
    assert agreement({"A":1},{"A":1})["spearman"] is None

def test_identity_pair_report():
    data=pair_report();assert data==load_json(ROOT/"evals/batch5_identity_pairs.json")
    assert data["numeric_pairs"]==data["pairs_attempted"]==5 and data["max_absolute_score_difference"]==0
    assert all(p["canonical_text_equal"] and p["shipped_provider_registry_rejects_variant"] for p in data["pairs"])
    assert data["live"]["numeric_pairs"]==0 and data["live"]["max_absolute_score_difference"] is None

def test_actual_14_adversarial_regression_cases():
    result=adversarial_capture()
    assert result==load_json(ROOT/"evals/batch5_adversarial_report.json")
    assert result["passed"]==14 and result["failed"]==result["live_provider_calls"]==0

def test_actual_workload_50_and_metrics():
    report=json.loads(json.dumps(workload_capture()))
    assert stable(report)==stable(load_json(ROOT/"evals/batch5_workload.json"))
    assert report["documents"]==50 and report["peak_document_workers"]==5
    assert 1<=report["peak_simulated_service_calls"]<=5
    assert report["extraction_status_counts"]=={"validated":41,"failed":3,"flagged":6}
    assert report["total_document_extraction_attempts"]==47 and report["total_document_retries"]==5
    assert report["total_document_service_calls"]==88 and len(report["job_metrics"]["calls"])==1
    assert report["worker_latency_seconds"]["denominator"]==50 and report["wall_seconds"]>0
    assert report["provider_token_usage"] is report["provider_cost_usd"] is None
    assert percentile([1,2,3,4,5],.5)==3 and percentile([1,2,3,4,5],.95)==pytest.approx(4.8)

def test_repeated_cancellation_drains_inflight_workers():
    jd,docs=demo_inputs(single=True)
    started=threading.Event();done=threading.Event()
    class Slow(SyntheticService):
        def extract_once(self,view,response_model,feedback):
            if view.kind=="candidate":
                started.set();time.sleep(.2);done.set()
            return super().extract_once(view,response_model,feedback)
    service=Slow()
    async def scenario():
        task=asyncio.create_task(process_batch(jd,docs*8,service,service))
        assert await asyncio.to_thread(started.wait,5)
        task.cancel()
        await asyncio.sleep(.02)
        task.cancel()
        with pytest.raises(asyncio.CancelledError): await task
        assert done.is_set()
    asyncio.run(scenario())
