"""Synthetic source-evidence ordering diagnostic; no applicant ranking or hiring validity."""
import argparse
import json
import math
import os
from pathlib import Path

from scipy.stats import spearmanr
from benchmark_run import fixtures, write_json
from batch_pipeline import run_batch, read_local
from batch_run import services
from evaluation import load_json
from privacy import FixtureRegistry

ROOT=Path(__file__).resolve().parent
IDS=("R001","R007","R013","R019","R025","R005","R002","R004","R003","R027")
JD="JD001"
REQUIRED=("Python","SQL","FastAPI")
OPTIONAL=("Docker","Git")

def reference():
    gold=load_json(ROOT/"evals/gold_v1.json")
    records={r["id"]:r for r in gold["records"]}
    jd=FixtureRegistry().records[JD]["known_text"]
    assert "Must have: Python; SQL; FastAPI." in jd and "Nice to have: Docker; Git." in jd
    rows=[]
    for id in IDS:
        source=records[id]
        skills={s["value"]:s["evidence"] for s in source["skills"] or []}
        observed=[s for s in REQUIRED if s in skills]
        optional=[s for s in OPTIONAL if s in skills]
        # One transparent source-only rule, not a human judgment/merit score.
        rows.append({"id":id,"jd":JD,"reference_count":len(observed) if source["skills"] is not None else None,
            "required_evidence":[{"skill":s,**skills[s]} for s in observed],
            "optional_observed":optional,
            "uncertain_reason":"skills not stated / image-only source" if source["skills"] is None else None})
    groups=[]
    for count in sorted({r["reference_count"] for r in rows if r["reference_count"] is not None},reverse=True):
        groups.append({"observed_must_have_count":count,"tied_ids":[r["id"] for r in rows if r["reference_count"]==count]})
    return {"scope":"Ten fictional resume/JD source-evidence examples; transparent assistant-authored reference rule, not human judgments, hiring order, or merit.",
        "jd":JD,"required":list(REQUIRED),"optional":list(OPTIONAL),
        "rule":"Group by count of explicit required source skills; tie equal counts; optional indicators informational, unknown inventory unranked. No inferred experience/proficiency or identity.",
        "rows":rows,"reference_groups":groups,"unranked":[r["id"] for r in rows if r["reference_count"] is None],
        "live_agreement":{"status":"Pending","comparable_pairs":0,"spearman":None,"top_three_overlap":None,
                          "reason":"No authorized live model scorecards; scripted demo scores are not agreement measurements."}}

def agreement(reference_counts,model_scores):
    """Same-ID finite comparable pairs; average ties, exclude unknown rather than zero."""
    ids=sorted(set(reference_counts)&set(model_scores))
    ids=[i for i in ids if all(isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v)
                               for v in (reference_counts[i],model_scores[i]))]
    n=len(ids)
    report={"comparable_pairs":n,"comparable_ids":ids,"excluded_ids":sorted((set(reference_counts)|set(model_scores))-set(ids)),
            "spearman":None,"top_three_overlap":None,"strict_top_three":None}
    if n<3:
        report["reason"]="Fewer than three comparable finite pairs";return report
    x=[reference_counts[i] for i in ids];y=[model_scores[i] for i in ids]
    if len(set(x))>1 and len(set(y))>1:
        val=float(spearmanr(x,y).statistic)
        if math.isfinite(val): report["spearman"]=val
    else: report["reason"]="Constant ordering on at least one side; Spearman undefined"
    def top(values):
        threshold=sorted(values,reverse=True)[2]
        return {i for i,v in zip(ids,values) if v>=threshold}
    a,b=top(x),top(y)
    report["top_three_overlap"]={"method":"include all ties at third threshold; intersection / union",
        "reference_ids":sorted(a),"model_ids":sorted(b),"intersection":len(a&b),"union":len(a|b),
        "fraction":len(a&b)/len(a|b)}
    if len(a)==len(b)==3: report["strict_top_three"]={"count":len(a&b),"fraction":len(a&b)/3}
    return report

def main():
    p=argparse.ArgumentParser();mode=p.add_mutually_exclusive_group();mode.add_argument("--check",action="store_true");mode.add_argument("--live",action="store_true")
    a=p.parse_args();ref=reference();path=ROOT/"evals/batch5_reference_order.json"
    if a.live:
        if not os.environ.get("OPENAI_API_KEY"):
            print("Pending: authorized OPENAI_API_KEY absent; no live ranking-agreement calls.");return 2
        folder=ROOT/"results/batch5-reference-live";folder.mkdir(exist_ok=False)
        gold=load_json(ROOT/"evals/gold_v1.json");reg=FixtureRegistry()
        cases=dict((r["id"],doc) for r,doc in fixtures(gold,reg))
        jd=read_local(ROOT/"fixtures/generated"/reg.entries[JD]["file"])
        ex,rubric,price=services(live=True)
        batch=run_batch(jd,[cases[i] for i in IDS],ex,rubric,price=price)
        rows=[{"id":id,"scorecard":item.scorecard.model_dump(mode="json"),"provider":item.metrics.provider}
              for id,item in zip(IDS,batch.items)]
        write_json(folder/"scorecards.json",rows,exclusive=True)
        saved=load_json(folder/"scorecards.json")
        scores={r["id"]:r["scorecard"]["score"] for r in saved if r["provider"]=="live_openai"
            and r["scorecard"]["rubric_provider"]=="live_openai" and r["scorecard"]["processing"]["status"]=="completed"}
        report=agreement({r["id"]:r["reference_count"] for r in ref["rows"]},scores)
        write_json(folder/"agreement.json",report,exclusive=True)
        print(json.dumps(report));return 0
    if a.check: assert load_json(path)==ref
    else: write_json(path,ref)
    print("Ten source-only reference examples, 4 tied/ordered groups, 1 unranked; live agreement Pending.")
    return 0
if __name__=="__main__": raise SystemExit(main())
