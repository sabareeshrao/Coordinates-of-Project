"""Independent stdlib reconciliation of raw experiment data, manifest, metrics and charts."""
from __future__ import annotations
import argparse
import gzip
import hashlib
import json
import math
import statistics
import struct
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter
from random import Random
ROOT=Path(__file__).resolve().parents[1]

def load(p):return json.loads(p.read_text())
def lines(p):
    with gzip.open(p,"rt",encoding="utf-8") as f:return [json.loads(x) for x in f]
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode()).hexdigest()
def stable(x):
    if isinstance(x,dict):return {k:stable(v) for k,v in x.items() if k not in ("elapsed_ms","writer_wall_ms","judge_wall_ms")}
    if isinstance(x,list):return [stable(v) for v in x]
    return x
def score(s):return sum(s.values())/5
def isclose(a,b):return a is None and b is None or a is not None and b is not None and math.isclose(a,b,rel_tol=1e-7,abs_tol=1e-7)
def dist(actual,values):
    values=list(values)
    assert actual["n"]==len(values)
    for key,expected in (("mean",statistics.mean(values) if values else None),
      ("sample_sd",statistics.stdev(values) if len(values)>1 else None),("min",min(values) if values else None),("max",max(values) if values else None)):
        assert isclose(actual[key],expected),(key,actual[key],expected)
def ledger(entries,summary):
    assert [e["attempt"] for e in entries]==list(range(1,len(entries)+1))
    assert all(e["mode"]=="offline" and e["measurement"] in ("scripted","unavailable") and
      e["configured_cost_microusd"] is None and e["reserved_cost_microusd"]==0 and e["elapsed_ms"]>=0 for e in entries)
    assert summary["provider_attempts"]==0 and summary["configured_live_cost_microusd"] is None
    for op in ("model","search","embedding"):assert summary["attempts_"+op]==sum(e["operation"]==op for e in entries)
    for key in ("input_tokens","output_tokens","search_credits","embedding_tokens"):
        assert summary["scripted"][key]==sum(e["reported"][key] for e in entries if e["reported"] is not None)
def usage(entries,m):
    assert m["attempts"]==len(entries) and m["provider_attempts"]==0
    for k in ("model","search","embedding"):assert m[k+"_attempts"]==sum(e["operation"]==k for e in entries)
    assert m["reported_live_units"] is None and m["configured_live_cost_microusd"] is None
    assert all(v is None for v in m["configured_cost_by_operation_microusd"].values())
    for k in ("input_tokens","output_tokens","search_credits","embedding_tokens"):
        assert m["scripted_units"][k]==sum(e["reported"][k] for e in entries if e["reported"] is not None)
def scores(r,kind):
    if kind=="critic":return {x["round"]:score(x["scores"]) for x in r["graph"]["report"]["critiques"]}
    return {x["mapping"]["source_round"]:score(x["record"]["rating"]["assessment"]["scores"]) for x in r["judged"]
            if x["record"]["rating"]["status"]=="ok"}
def judge_entries(r):return [e for x in r["judged"] if x["record"]["usage"] for e in x["record"]["usage"]["entries"]]

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--results-dir",type=Path,default=ROOT/"results")
    out=p.parse_args().results_dir
    manifest=load(out/"batch06-manifest.json");plan=manifest["plan"]
    assert digest(plan)==manifest["sha256"] and plan["mode"]=="offline" and plan["price_basis"] is None
    assert plan["rubric_sha256"]==hashlib.sha256((ROOT/"rubric.md").read_bytes()).hexdigest()
    for s in plan["source"]:assert hashlib.sha256((ROOT/s["path"]).read_bytes()).hexdigest()==s["sha256"],s["path"]
    raw=lines(out/"batch06-raw.jsonl.gz");index=lines(out/"batch06-run-index.jsonl.gz")
    result=load(out/"batch06-results.json");timing=load(out/"batch06-timings.json")
    assert result["plan_digest"]==manifest["sha256"] and result["live_provider_attempts"]==0 and result["human_calibration"]=="Pending"
    assert result["price_basis"] is None and result["provenance"]=="scripted_not_measured"
    assert len(raw)==len(index)==len(plan["schedule"])==70
    by_arm={a:{} for a in ("normal","forced","acquisition","memory_off","memory_on")}
    tasks={x["id"]:x for x in map(json.loads,(ROOT/"evals/tasks.jsonl").read_text().splitlines())}
    snapshot=load(out/"batch06-frozen.json")
    assert digest(snapshot["snapshot"])==snapshot["sha256"]==result["frozen"]["digest"]
    assert len(snapshot["snapshot"]["lessons"])==13
    for l in snapshot["snapshot"]["lessons"]:
        for c in l["contributions"]:
            assert all(int(s["task_id"][1:])<=10 for s in c["sources"])
    for ordinal,(r,row,slot) in enumerate(zip(raw,index,plan["schedule"],strict=True)):
        m=r["manifest"];g=r["graph"];rep=g["report"];arm=slot["arm"];tid=slot["task_id"]
        assert m["slot"]==slot and m["ordinal"]==ordinal and m["plan_digest"]==manifest["sha256"]
        assert r["manifest"]["authorization_digest"] is None and row["stable_raw_digest"]==digest(stable(r))
        assert row["manifest_digest"]==digest(m) and row["slot"]==f"{arm}:{tid}"
        assert rep["task_id"]==tid and rep["task_fingerprint"]==digest(tasks[tid])==slot["task_fingerprint"]
        assert tid not in by_arm[arm];by_arm[arm][tid]=r
        ledger(r["writer_usage"]["entries"],r["writer_usage"]);ledger(rep["usage"]["entries"],rep["usage"])
        assert g["nodes"][-1]["stage"]=="finalize"
        assert len(rep["drafts"])==len(g["rounds"]) and [d["round"] for d in rep["drafts"]]==list(range(len(rep["drafts"])))
        assert len(rep["revisions"])==max(0,len(rep["drafts"])-1)
        crit=scores(r,"critic");judge=scores(r,"judge")
        assert row["critic"]=={str(k):v for k,v in crit.items()} and row["judge"]=={str(k):v for k,v in judge.items()}
        assert rep["selected_round"]==(max(crit,key=crit.get) if crit else None)
        evidence={e["evidence_id"]:e for e in g["evidence"]}
        for i,d in enumerate(rep["drafts"]):
            assert d==g["rounds"][i]["draft"]
            available={eid for x in g["searches"] if x["round"]<=i for eid in x["evidence_ids"]}
            for claim in d["claims"]:
                for c in claim["citations"]:
                    assert c["evidence_id"] in available and c["quote"] in evidence[c["evidence_id"]]["excerpt"]
        assert len(r["judged"])==(0 if arm=="acquisition" else len(rep["drafts"]))
        for x in r["judged"]:
            b=x["public"];case=json.loads(b["payload_json"]);mapping=x["mapping"];rating=x["record"]["rating"];i=mapping["source_round"]
            assert digest(case)==b["draft_fingerprint"]==rating["draft_fingerprint"]
            assert b["case_id"]==rating["case_id"]==mapping["case_id"]
            assert set(case)=={"task","audience","must_cover","word_budget","evidence","draft"}
            d=rep["drafts"][i]
            assert case["task"]==tasks[tid]["task"] and case["audience"]==tasks[tid]["audience"]
            assert case["draft"]=={"title":d["title"],"claims":d["claims"]}
            assert mapping["source_draft_fingerprint"]==digest(d)
            cited={c["evidence_id"] for claim in d["claims"] for c in claim["citations"]}
            assert {e["id"] for e in case["evidence"]}==cited
            for e in case["evidence"]:assert e["excerpt"]==evidence[e["id"]]["excerpt"]
            assert rating["status"]=="ok" and rating["provenance"]=="scripted_not_measured"
            assert len(rating["assessment"]["notes"])==5
            for n in rating["assessment"]["notes"]:
                assert not n["quote"] or any(n["quote"] in c["text"] for c in d["claims"])
                assert set(n["evidence_ids"])<=cited
            ledger(x["record"]["usage"]["entries"],x["record"]["usage"])
            assert all(e["role"]=="judge" for e in x["record"]["usage"]["entries"])
        assert not any(e["role"]=="judge" for e in r["writer_usage"]["entries"])
        usage(r["writer_usage"]["entries"],row["writer_usage"]);usage(judge_entries(r),row["judge_usage"])
        assigned=set()
        for nr,round_u in row["round_usage"].items():
            ids={a for n in g["nodes"] if n["round"]==int(nr) for a in n["attempts"]}
            assert not assigned&ids;assigned|=ids
            usage([e for e in rep["usage"]["entries"] if e["attempt"] in ids],round_u["writer"])
            usage([e for x in r["judged"] if x["mapping"]["source_round"]==int(nr) for e in x["record"]["usage"]["entries"]],round_u["judge"])
        usage([e for e in r["writer_usage"]["entries"] if e["attempt"] not in assigned],row["nonround_usage"])
        if arm=="forced":assert len(rep["drafts"])==4 and rep["stop_reason"]=="revision_cap"
        if arm=="memory_off":
            assert not g["injected_lessons"] and r["memory"]["snapshot_digest"] is None and r["writer_usage"]["attempts_embedding"]==0
        if arm=="memory_on":
            mm=r["memory"];assert mm["snapshot_digest"]==mm["after_digest"]==snapshot["sha256"]
            assert mm["extraction"] is None and mm["updates"]==[] and 1<=len(mm["retrieved"])<=5
            assert all(int(t[1:])<=10 for l in g["injected_lessons"] for t in l["source_task_ids"])
            assert r["writer_usage"]["attempts_embedding"]==1
        if arm=="acquisition":assert int(tid[1:])<=10 and r["memory"]["extraction"] is not None
    assert {a:len(rs) for a,rs in by_arm.items()}=={"normal":20,"forced":20,"acquisition":10,"memory_off":10,"memory_on":10}
    assert set(by_arm["memory_on"])==set(by_arm["memory_off"])=={f"T{i:02d}" for i in range(11,21)}
    for tid,a in by_arm["normal"].items():
        b=by_arm["forced"][tid]
        x,y=a["graph"]["report"],b["graph"]["report"]
        assert x["drafts"]==y["drafts"][:len(x["drafts"])] and x["critiques"]==y["critiques"][:len(x["critiques"])]
        assert [e["request_digest"] for e in x["usage"]["entries"]]==[e["request_digest"] for e in y["usage"]["entries"][:len(x["usage"]["entries"])]]
    acq=list(by_arm["acquisition"].values())
    assert all(a["memory"]["after_digest"]==b["memory"]["snapshot_digest"] for a,b in zip(acq,acq[1:]))
    assert acq[-1]["memory"]["after_digest"]==snapshot["sha256"]
    for arm,rs in by_arm.items():
        records=list(rs.values());a=result["arms"][arm]
        assert a["attempted_tasks"]==len(records) and a["stops"]==dict(Counter(r["graph"]["report"]["stop_reason"] for r in records))
        assert a["observed_draft_counts"]==[sum(i<len(r["graph"]["report"]["drafts"]) for r in records) for i in range(4)]
        for kind in ("critic","judge"):
            series=[scores(r,kind) for r in records];v=a[kind]
            for i in range(4):dist(v["rounds"][i],[p[i] for p in series if i in p])
            adjacent=[[p[i]-p[i-1] for p in series if i in p and i-1 in p] for i in range(1,4)]
            for actual,values in zip(v["paired_adjacent_gains"],adjacent,strict=True):dist(actual,values)
            gains=[g for seq in adjacent for g in seq];assert v["negative_revisions"]==sum(g<0 for g in gains) and v["paired_revision_count"]==len(gains)
            selected=[p[r["graph"]["report"]["selected_round"]] for r,p in zip(records,series,strict=True) if r["graph"]["report"]["selected_round"] in p]
            assert v["writer_selected_accepted"]==sum(s>=8 for s in selected)
            assert v["writer_selected_scored"]==len(selected)
            assert isclose(v["acceptance_rate_scored"],sum(s>=8 for s in selected)/len(selected) if selected else None)
            assert v["any_scored_round_accepted"]==sum(any(x>=8 for x in p.values()) for p in series)
            assert isclose(v["negative_revision_rate"],sum(g<0 for g in gains)/len(gains) if gains else None)
            assert isclose(v["acceptance_rate_all_attempted"],sum(s>=8 for s in selected)/len(records))
            dist(v["first_to_last_scored_lift"],[p[max(p)]-p[0] for p in series if 0 in p])
            dist(v["first_to_writer_selected_lift"],[p[r["graph"]["report"]["selected_round"]]-p[0] for r,p in zip(records,series,strict=True) if 0 in p and r["graph"]["report"]["selected_round"] in p])
        paired=[(x["mapping"]["critic_scores"],x["record"]["rating"]["assessment"]["scores"])
            for r in records for x in r["judged"] if x["mapping"]["critic_scores"] is not None]
        ag=a["critic_judge_agreement"]
        if paired:
            errors=[abs(l[k]-r[k]) for l,r in paired for k in l]
            assert ag["pairs"]==len(paired) and ag["criterion_denominator"]==len(errors)
            assert isclose(ag["criterion_mae"],statistics.mean(errors))
            assert ag["exact_count"]==sum(x==0 for x in errors) and ag["within_one_count"]==sum(x<=1 for x in errors)
            assert isclose(ag["overall_mae"],statistics.mean(abs(score(l)-score(r)) for l,r in paired))
        else:assert ag is None
        for i,rr in enumerate(a["round_resources"]):
            cohort=[r for r in records if len(r["graph"]["report"]["drafts"])>i]
            assert rr["n"]==len(cohort) and rr["mean_configured_live_writer_cost_microusd"] is None
            totals=[]
            for r in cohort:
                assignments={a for n in r["graph"]["nodes"] if n["round"]<=i for a in n["attempts"]}
                totals.append(sum(e["reported"]["input_tokens"]+e["reported"]["output_tokens"]
                    for e in r["graph"]["report"]["usage"]["entries"] if e["attempt"] in assignments and e["reported"]))
            assert isclose(rr["mean_scripted_writer_tokens"],statistics.mean(totals) if totals else None)
        usage([e for r in records for e in r["writer_usage"]["entries"]],a["writer_usage"])
        usage([e for r in records for e in judge_entries(r)],a["judge_usage"])
        assert all(v is None for v in a["cost"].values())
        dist(timing["arms"][arm]["writer_wall_ms"],[r["writer_wall_ms"] for r in records])
        dist(timing["arms"][arm]["judge_wall_ms"],[r["judge_wall_ms"] for r in records])
        assert timing["arms"][arm]["writer_usage"]["live_attempt_latency_ms"] is None
    assert result["normal_vs_forced"]["writer_model_attempts_saved"]==result["arms"]["forced"]["writer_usage"]["model_attempts"]-result["arms"]["normal"]["writer_usage"]["model_attempts"]
    assert result["normal_vs_forced"]["combined_cost_per_judge_accepted_difference_microusd"] is None
    ab=result["memory_ablation"]
    for kind in ("critic","judge"):
        deltas=[]
        for row in ab["rows"]:
            t=row["task_id"];a=by_arm["memory_off"][t];b=by_arm["memory_on"][t]
            x,y=scores(a,kind)[0],scores(b,kind)[0];d=y-x
            assert row[kind]["off"]==x and row[kind]["on"]==y and isclose(row[kind]["delta"],d)
            assert a["graph"]["report"]["drafts"][0]==b["graph"]["report"]["drafts"][0]
            # Same actor body, different request due solely to actual lesson injection.
            actor=lambda r:next(e["request_digest"] for e in r["writer_usage"]["entries"] if e["role"]=="actor")
            assert actor(a)!=actor(b)
            deltas.append(d)
        dist(ab[kind]["lift"],deltas)
        rng=Random(plan["seed"]);boot=sorted(statistics.mean(rng.choices(deltas,k=len(deltas))) for _ in range(4000))
        assert isclose(ab[kind]["interval"]["lower_95"],boot[int(.025*3999)]) and isclose(ab[kind]["interval"]["upper_95"],boot[int(.975*3999)])
    for name in ("batch06-score-cost.png","batch06-memory-ablation.png"):
        b=(out/name).read_bytes();assert b[:8]==b"\x89PNG\r\n\x1a\n" and struct.unpack(">II",b[16:24])[0]>=1000
    tests=ET.parse(out/"batch06-pytest.xml").getroot()
    suite=tests if tests.tag=="testsuite" else tests.find("testsuite")
    total=int(suite.attrib["tests"])
    assert total>414 and all(int(suite.attrib[k])==0 for k in ("failures","errors","skipped"))
    assert load(out/"batch06-live-preflight.json")["status"]=="Pending"
    print(json.dumps({"status":"pass","runs":len(raw),"normal_tasks":20,"forced_tasks":20,"forced_drafts":80,
        "acquisition_tasks":10,"paired_held_out_tasks":10,"frozen_lessons":13,
        "judged_drafts":sum(len(r["judged"]) for r in raw),"actual_provider_calls":0,"human_calibration":"Pending",
        "pytest_passed":total,"new_batch06_tests":total-414},indent=2))


if __name__=="__main__":main()
