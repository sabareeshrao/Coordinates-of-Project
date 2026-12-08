"""Compare identical questions across Day 02, local corrective RAG and API corrective RAG."""
import argparse
import json
import platform
import subprocess
from dataclasses import replace
from pathlib import Path
from statistics import mean
from math import ceil
from config import Config
from models import Models
from schemas import Accuracy, GradeBatch, RouteQuery
from vectorstore import open_index, retrieve
from run import execute


def read_questions():
    rows=[json.loads(l) for l in Path("evals/qa.jsonl").read_text().splitlines() if l.strip()]
    if len(rows)!=30 or len({q["id"] for q in rows})!=30:
        raise ValueError("Expected the exact 30-question development dataset")
    return rows


def save(path,value):
    temp=path.with_suffix(".tmp")
    temp.write_text(json.dumps(value,ensure_ascii=False,indent=2),encoding="utf-8")
    temp.replace(path)


def baseline(questions,python):
    path=Path(__file__).resolve().parent/"evals"/"baseline_adapter.py"
    proc=subprocess.run([str(Path(python).resolve()),str(path)],input=json.dumps(questions),text=True,
                        capture_output=True,timeout=7200,check=True,encoding="utf-8")
    records={}
    for line in proc.stdout.splitlines():
        try:
            row=json.loads(line)
            if isinstance(row,dict) and row.get("id"):
                records[row["id"]]=row
        except ValueError:
            continue
    return records


def mean_known(values):
    known=[x for x in values if isinstance(x,(int,float)) and not isinstance(x,bool)]
    return mean(known) if known else None


def percentile(values,p):
    values=sorted(values)
    return values[max(0,ceil(len(values)*p)-1)] if values else None


def summarize(rows):
    results=[]
    for name in ("day2","local","api"):
        group=[r for r in rows if r["system"]==name]
        valid=[r for r in group if "error" not in r]
        negatives=[r for r in valid if r["type"]=="unanswerable"]
        positives=[r for r in valid if r["type"]!="unanswerable"]
        ms=[r["metrics"]["latency_ms"] for r in valid]
        calls=[r["metrics"].get("model_calls") for r in valid]
        results.append({"system":name,"runs":len(group),"successful":len(valid),
          "accuracy":mean_known([int(r["correct"]) if isinstance(r.get("correct"),bool) else None for r in valid]),
          "correct_refusals":mean_known([int(r["refused"]) for r in negatives]),
          "wrong_refusals":mean_known([int(r["refused"]) for r in positives]),
          "correction_rate":mean_known([int(r["metrics"]["correction_triggered"]) for r in valid if "correction_triggered" in r["metrics"]]),
          "average_calls":mean_known(calls),"max_calls":max((c for c in calls if c is not None),default=None),
          "p50_ms":percentile(ms,.5),"p95_ms":percentile(ms,.95),
          "api_cost_usd":mean_known([r["metrics"].get("api_cost_usd") for r in valid])})
    return results


def grader_metrics(pairs):
    labeled=[r for r in pairs if isinstance(r.get("human_relevant"),bool) and isinstance(r.get("predicted"),bool)]
    tp=sum(r["human_relevant"] and r["predicted"] for r in labeled)
    tn=sum(not r["human_relevant"] and not r["predicted"] for r in labeled)
    fp=sum(not r["human_relevant"] and r["predicted"] for r in labeled)
    fn=sum(r["human_relevant"] and not r["predicted"] for r in labeled)
    precision=tp/(tp+fp) if tp+fp else None
    recall=tp/(tp+fn) if tp+fn else None
    return {"n":len(labeled),"tp":tp,"tn":tn,"fp":fp,"fn":fn,"precision":precision,"recall":recall,
            "accuracy":(tp+tn)/len(labeled) if labeled else None,
            "f1":2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else None}


def prepare_pairs(config,store,questions):
    pairs=[]
    # Stratified candidate collection: 20 direct, 10 multi, 10 negative.
    selected=[q for q in questions if q["type"]=="answerable"][:10]+[q for q in questions if q["type"]!="answerable"]
    for q in selected:
        evidence=retrieve(store,q["question"])
        for e in evidence[:2]:
            pairs.append({"question":q["question"],"type":q["type"],"evidence":e,"human_relevant":None,"predicted":None})
    if len(pairs)!=40:
        raise ValueError("Not enough evidence pairs")
    return pairs


def evaluate_pairs(config,pairs):
    result=[]
    for pair in pairs:
        models=Models(config)
        grade=models.structured(GradeBatch,"Judge relevance to the question. Return exactly one grade for the evidence ID.",
            {"question":pair["question"],"evidence":[pair["evidence"]]})
        predicted=grade.grades[0].relevant if grade and len(grade.grades)==1 and grade.grades[0].id==pair["evidence"]["id"] else None
        result.append({**pair,"predicted":predicted,"usage":models.metrics()})
    return result


def evaluate_router(config):
    cases=[json.loads(l) for l in Path("evals/router_cases.jsonl").read_text().splitlines() if l.strip()]
    rows=[]
    for case in cases:
        model=Models(config)
        result=model.structured(RouteQuery,"Route NIST AI RMF, RMF and security controls to vectorstore; other factual questions to web; greetings only to direct.",{"question":case["question"]})
        rows.append({**case,"predicted":result.datasource if result else None})
    return rows


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("action",choices=["compare","pairs","graders","router","summary"])
    parser.add_argument("--baseline-python")
    parser.add_argument("--out",default="results")
    parser.add_argument("--pairs-file")
    args=parser.parse_args()
    out=Path(args.out)
    out.mkdir(parents=True,exist_ok=True)
    cfg=replace(Config.load(),allow_web=False)
    if args.action=="summary":
        rows=json.loads((out/"runs.json").read_text())
        table=summarize(rows)
        save(out/"summary.json",table)
        keys=list(table[0])
        def cell(v):
            return "N/A" if v is None else f"{v:.4g}" if isinstance(v,float) else str(v)
        md="| "+" | ".join(keys)+" |\n|"+"|".join(["---"]*len(keys))+"|\n"
        md+="\n".join("| "+" | ".join(cell(r[k]) for k in keys)+" |" for r in table)
        (out/"results.md").write_text("# Measured development comparison\n\n"+md+"\n\nHuman spot-check pending unless separately reviewed.\n")
        return
    if args.action=="graders":
        pairs=json.loads(Path(args.pairs_file).read_text())
        if len(pairs)!=40 or not all(isinstance(p.get("human_relevant"),bool) for p in pairs):
            raise ValueError("Human-label all 40 pairs first")
        rows=evaluate_pairs(cfg,pairs)
        save(out/f"grader-{cfg.backend}.json",{"metrics":grader_metrics(rows),"rows":rows})
        return
    if args.action=="router":
        rows=evaluate_router(cfg)
        save(out/f"router-{cfg.backend}.json",{"accuracy":mean([r["route"]==r["predicted"] for r in rows]),"rows":rows})
        return
    questions=read_questions()
    store=open_index(cfg)
    if args.action=="pairs":
        save(out/"grader_pairs.json",prepare_pairs(cfg,store,questions))
        return
    if not args.baseline_python or (out/"runs.json").exists():
        parser.error("Provide --baseline-python and choose a fresh results directory")
    save(out/"environment.json",{"platform":platform.platform(),"processor":platform.processor(),"local_model":cfg.local_model,"api_model":cfg.api_model,"embedding_model":cfg.embed_model,"web":False})
    old=baseline(questions,args.baseline_python)
    rows=[]
    for system in ("day2","local","api"):
        for q in questions:
            entry={"id":q["id"],"system":system,"type":q["type"],"question":q["question"],"reference":q["answer"]}
            try:
                result=old[q["id"]] if system=="day2" else execute(q["question"],replace(cfg,backend=system),store=store).model_dump()
                if "error" in result:
                    raise RuntimeError(result["error"])
                # Fixed local judge, no extra external transfer. Refusals judged mechanically.
                judge=Models(replace(cfg,backend="local"))
                if result["refused"] or q["type"]=="unanswerable":
                    correct=result["refused"]==(q["type"]=="unanswerable")
                    reason="Refusal comparison"
                else:
                    grade=judge.structured(Accuracy,"Compare answer to reference; judge factual correctness and completeness, ignore style.",
                        {"question":q["question"],"reference":q["answer"],"answer":result["answer"]})
                    correct=grade.correct if grade else None
                    reason=grade.reason if grade else "judge unavailable"
                entry.update(result,correct=correct,judge_reason=reason,judge_usage=judge.metrics())
            except Exception as exc:
                entry["error"]=type(exc).__name__
            rows.append(entry)
            save(out/"runs.json",rows)
    # Explicitly mark labels unreviewed; stable ten cases, no implied human review.
    reviewed_candidates=[r for r in rows if isinstance(r.get("correct"),bool)]
    sample=reviewed_candidates[::max(1,len(reviewed_candidates)//10)][:10]
    save(out/"human_review.json",[{**r,"human_correct":None} for r in sample])
    save(out/"summary.json",summarize(rows))


if __name__=="__main__":
    main()
