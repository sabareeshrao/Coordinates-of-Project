"""Execute the pinned offline experiment or locally preflight reviewed live grants."""
from __future__ import annotations
import argparse
import gzip
import json
import os
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from technical_writer.experiment import ExperimentPlan,RawRun,make_offline_plan,run_offline_experiment,write_raw
from technical_writer.experiment_metrics import summarize,timing_report
from technical_writer.experiment_live import ExperimentAuthorization,live_preflight
from technical_writer.experiment_charts import write_charts


def write_json(path,value):
    path.write_text(json.dumps(value,indent=2,ensure_ascii=False,allow_nan=False)+"\n")


def render_report(m):
    lines=["# Day 06 Batch 06 — Experiment results","",
      "**OFFLINE SCRIPTED REGRESSION — not measured model quality.**",
      "Actual LangGraph runs and independent judge calls use deterministic test doubles. No live API expenditure; "
      "human calibration, provider token counts and actual billed costs remain Pending.",
      "",f"Plan digest: `{m['plan_digest']}`","",
      "## Experiment 1 — normal vs forced revision policy","",
      "| Arm | Tasks | Drafts | Critic-selected accepted / attempted | Judge accepted on writer-selected / attempted |",
      "|---|---:|---:|---:|---:|"]
    for arm in ("normal","forced"):
        a=m["arms"][arm];n=a["attempted_tasks"]
        lines.append(f"| {arm} | {n} | {a['drafts']} | {a['critic']['writer_selected_accepted']}/{n} | {a['judge']['writer_selected_accepted']}/{n} |")
    lines+=["","| Arm / scorer | Round 0 mean (n) | Round 1 mean (n) | Round 2 mean (n) | Round 3 mean (n) | Negative / observed adjacent revisions |",
       "|---|---:|---:|---:|---:|---:|"]
    for arm in ("normal","forced"):
        for kind in ("critic","judge"):
            item=m["arms"][arm][kind];cells=["— (0)" if x["mean"] is None else f"{x['mean']:.2f} ({x['n']})" for x in item["rounds"]]
            lines.append(f"| {arm} / {kind} | "+" | ".join(cells)+f" | {item['negative_revisions']}/{item['paired_revision_count']} |")
    lines+=["","Observed counts only; missing rounds are not imputed. Standard deviations, paired round gains, "
        "first-to-last and first-to-selected lift, and separate acceptance/discrepancy metrics are in "
        "[machine-readable results](batch06-results.json).","",
        f"Normal stopping saved **{m['normal_vs_forced']['writer_model_attempts_saved']} scripted writer model attempts** versus forced; all actual monetary comparisons are null.",
        "", "![Score and resource profile](batch06-score-cost.png)","",
        "## Experiment 2 — frozen memory OFF/ON","",
        f"Acquired rules on T01–T10 only; froze {m['frozen']['lessons']} rules. Held-out T11–T20 were run in counterbalanced OFF/ON order with the same fixture and budget. No test-time writes.",
        "", "| Task | OFF judge | ON judge | Paired delta | Retrieved lessons |","|---|---:|---:|---:|---:|"]
    for r in m["memory_ablation"]["rows"]:
        j=r["judge"];lines.append(f"| {r['task_id']} | {j['off']} | {j['on']} | {j['delta']} | {r['retrieved_lessons']} |")
    md=m["memory_ablation"]["judge"];ci=md["interval"]
    lines+=["",f"Mean first-draft judge lift: **{md['lift']['mean']:+.2f}**; paired descriptive percentile bootstrap interval "
        f"[{ci['lower_95']:+.2f}, {ci['upper_95']:+.2f}] ({ci['replicates']} resamples, seed {ci['seed']}).",
        "The deterministic actor fixture does not change its content based on retrieved lessons, so zero lift is expected; no efficacy claim. "
        "The actual actor prompt includes validated rules in ON; the independent judge cannot see memory condition.",
        "","![Memory ablation](batch06-memory-ablation.png)","",
        "## Usage and latency","",
        "| Arm | Writer model attempts | Search attempts | Embedding attempts | Independent judge attempts |",
        "|---|---:|---:|---:|---:|"]
    for a,v in m["arms"].items():
        w=v["writer_usage"];j=v["judge_usage"]
        lines.append(f"| {a} | {w['model_attempts']} | {w['search_attempts']} | {w['embedding_attempts']} | {j['model_attempts']} |")
    lines+=["","Scripted token and search units are distinct from provider-reported usage. "
        "Configured and billed cost, live latency and real calibration remain Pending; there is no price assumption in the offline run. "
        "Observed local client/attempt timings are recorded separately in [timings](batch06-timings.json) and raw captures; they are not model service latency.",
        "", "## Evidence","", "- [Immutable experiment manifest](batch06-manifest.json)",
        "- [Raw graph, memory, independent judge and usage records (gzip JSONL)](batch06-raw.jsonl.gz)",
        "- [Per-run / per-round machine-readable index (gzip JSONL)](batch06-run-index.jsonl.gz)",
        "- [Frozen lesson snapshot](batch06-frozen.json)","- [Live preflight](batch06-live-preflight.json)",
        "- [JSON schemas](batch06-schemas.json)","- [Independent audit](batch06-audit.json)"]
    return "\n".join(lines)+"\n"


def deny_network(event,args):
    if event in {"socket.connect","socket.connect_ex","socket.getaddrinfo","socket.gethostbyname","socket.gethostbyname_ex"}:
        raise RuntimeError("Batch 06 offline/preflight forbids network")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results-dir",type=Path,default=ROOT/"results")
    parser.add_argument("--seed",type=int,default=20261217)
    parser.add_argument("--live-preflight",action="store_true")
    parser.add_argument("--plan",type=Path)
    parser.add_argument("--authorization",type=Path)
    args=parser.parse_args()
    sys.addaudithook(deny_network)
    if args.live_preflight:
        plan=ExperimentPlan.model_validate_json(args.plan.read_bytes()) if args.plan else None
        auth=ExperimentAuthorization.model_validate_json(args.authorization.read_bytes()) if args.authorization else None
        value=live_preflight(plan,auth,os.environ)
        print(json.dumps(value,indent=2));return 0 if value["status"]=="configuration_ready" else 2
    if args.plan or args.authorization:parser.error("live grant files allowed only in local preflight")
    out=args.results_dir;out.mkdir(parents=True,exist_ok=True)
    plan=make_offline_plan(args.seed)
    records,frozen=run_offline_experiment(plan)
    summary=summarize(plan,records,frozen)
    index=summary.pop("runs_index")
    write_json(out/"batch06-manifest.json",{"plan":plan.model_dump(mode="json"),"sha256":plan.fingerprint})
    write_json(out/"batch06-frozen.json",{"snapshot":frozen.model_dump(mode="json"),"sha256":frozen.fingerprint})
    write_raw(out/"batch06-raw.jsonl.gz",records)
    with (out/"batch06-run-index.jsonl.gz").open("wb") as f,gzip.GzipFile(fileobj=f,mode="wb",filename="",mtime=0) as z:
        for row in index:z.write((json.dumps(row,sort_keys=False,separators=(",",":"),allow_nan=False)+"\n").encode())
    write_json(out/"batch06-results.json",summary)
    write_json(out/"batch06-timings.json",timing_report(records))
    write_json(out/"batch06-live-preflight.json",live_preflight())
    write_json(out/"batch06-schemas.json",{"plan":ExperimentPlan.model_json_schema(),"raw_run":RawRun.model_json_schema(),
                                         "authorization":ExperimentAuthorization.model_json_schema()})
    write_charts(summary,out)
    (out/"batch06-results.md").write_text(render_report(summary))
    return 0


if __name__=="__main__":
    raise SystemExit(main())
