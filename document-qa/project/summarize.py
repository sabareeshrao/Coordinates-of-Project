"""Aggregate observed metrics; produce a manual failure review queue."""
import argparse
import json
import math
from pathlib import Path
from statistics import mean
from store import write_json


def avg(values):
    valid=[v for v in values if isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v)]
    return mean(valid) if valid else None


def percentile(values,p):
    values=sorted(values)
    return values[max(0,math.ceil(p*len(values))-1)] if values else None


def summarize(rows):
    output=[]
    failures=[]
    for mode in ("vector","hybrid","hybrid_rerank"):
        group=[r for r in rows if r["mode"]==mode]
        valid=[r for r in group if "error" not in r]
        latency=[r["latency_ms"] for r in valid]
        costs=avg([r["metrics"].get("cost_usd") for r in valid])
        metrics={key:avg([r.get("ragas",{}).get(key) for r in valid]) for key in ("faithfulness","answer_relevancy","llm_context_precision_with_reference","context_recall")}
        direct=[r.get("coverage_at_5") for r in valid if r["type"]=="answerable"]
        multi=[r.get("coverage_at_5") for r in valid if r["type"]=="multi"]
        negative=[r for r in valid if r["type"]=="unanswerable"]
        output.append({"mode":mode,"runs":len(group),"successful":len(valid),"hit_rate_at_5":avg(direct),"multi_page_coverage_at_5":avg(multi),"correct_negative_refusal_rate":avg([int(r["refused"]) for r in negative]),"retrieval_ms":avg([r["metrics"].get("retrieval_ms") for r in valid]),"rerank_ms":avg([r["metrics"].get("rerank_ms") for r in valid]),"input_tokens":avg([r["metrics"].get("input_tokens") for r in valid]),"output_tokens":avg([r["metrics"].get("output_tokens") for r in valid]),"refusal_accuracy":avg([int(r["refusal_correct"]) for r in valid]),"wrong_refusals":sum(r["refused"] and r["type"]!="unanswerable" for r in valid),"p50_ms":percentile(latency,.5),"p95_ms":percentile(latency,.95),"cost_per_1000_usd":costs*1000 if costs is not None else None,**metrics})
        for r in group:
            if "error" in r or not r.get("refusal_correct",False) or (r.get("coverage_at_5") is not None and r["coverage_at_5"]<1) or any(v<.7 for v in r.get("ragas",{}).values() if isinstance(v,(int,float))):
                failures.append({"id":r["id"],"mode":mode,"run":r["run"],"question":r["question"],"answer":r.get("answer"),"suggested_tag":"execution error" if "error" in r else "retrieval miss" if r.get("coverage_at_5") is not None and r["coverage_at_5"]<1 else "wrong refusal" if not r.get("refusal_correct") else "manual review","reviewed_tag":None,"notes":""})
    return output,failures


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",default="results")
    out=Path(parser.parse_args().out)
    summary,failures=summarize(json.loads((out/"runs.json").read_text()))
    write_json(out/"summary.json",summary)
    write_json(out/"failure_review.json",failures)
    cols=list(summary[0])
    def cell(v):
        return "N/A" if v is None else f"{v:.4g}" if isinstance(v,float) else str(v)
    table="| "+" | ".join(cols)+" |\n|"+"|".join(["---"]*len(cols))+"|\n"
    table+="\n".join("| "+" | ".join(cell(r[k]) for k in cols)+" |" for r in summary)
    (out/"results.md").write_text("# Measured development evaluation\n\n"+table+"\n\nHuman review pending; calibration uses development questions. Local compute is not free; judge costs excluded.\n")


if __name__=="__main__":
    main()
