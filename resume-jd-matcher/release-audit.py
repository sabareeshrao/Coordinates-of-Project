"""Independent final arithmetic/provenance audit; no imports from the matcher."""
from collections import Counter
from hashlib import sha256
from math import isclose
from pathlib import Path
from statistics import mean, quantiles
import json
import subprocess

ROOT=Path(__file__).resolve().parent
P=ROOT/"project"
def load(name):return json.loads((P/"evals"/name).read_text())
def git(*args):return subprocess.check_output(["git","-C",str(ROOT.parent),*args]).decode().strip()
pin=json.loads((ROOT/"assets.json").read_text())["revision"]
previous="2e2845e5e8ee7a1501c55d9598a6f1d63e478e0a"
initial="be9030dc0a168f8d70fa2aa4af302f8c5163fc76"
prefix="resume-jd-matcher/project/"
for path in ("baseline","baseline-provenance.json","baseline-resolved.txt","uv.lock","fixtures/corpus.json",
             "evals/fixture_manifest.json","evals/gold_v1.json","evals/batch5_scripted_outputs.json",
             "evals/batch5_scripted_metrics.json","evals/batch5_test_summary.json"):
    assert git("rev-parse",f"{pin}:{prefix}{path}")==git("rev-parse",f"{previous}:{prefix}{path}"),path
for path in ("baseline","baseline-provenance.json","uv.lock","fixtures/corpus.json","evals/fixture_manifest.json"):
    assert git("rev-parse",f"{pin}:{prefix}{path}")==git("rev-parse",f"{initial}:{prefix}{path}"),path
corpus=(P/"fixtures/corpus.json").read_bytes()
docs={d["id"]:d for d in json.loads(corpus)["resumes"]}
gold=load("gold_v1.json");assert sha256(corpus).hexdigest()==gold["corpus_sha256"]
rows={r["id"]:r for r in load("batch5_scripted_outputs.json")}
reported=load("batch5_scripted_metrics.json")["enhanced_regression"]
norm=lambda v:" ".join(v.split()).casefold()
def date_label(d):
    if d is None:return None
    return "-".join([f'{d["year"]:04d}']+[f"{d[k]:02d}" for k in ("month","day") if d[k] is not None])
counts=Counter(); dates=Counter(); statuses=Counter()
for g in gold["records"]:
    id=g["id"];text="\n".join(docs[id]["known_text"])
    assert docs[id]["synthetic"] and sha256(text.encode()).hexdigest()==g["authored_text_sha256"]
    def check(e):assert e["quote"] and text[e["start"]:e["end"]]==e["quote"]
    exp={k:set() for k in ("title","company","start","end","skills")};obs={k:set() for k in exp}
    slots={};p_slots={}
    for v in g["skills"] or []:check(v["evidence"]);exp["skills"].add(norm(v["value"]))
    for r in g["roles"] or []:
        check(r["role_evidence"])
        for k in ("title","company","start","end"):check(r[k]["evidence"])
        t,c=norm(r["title"]["value"]),norm(r["company"]["value"])
        exp["title"].add(t);exp["company"].add(c)
        for k in ("start","end"):
            v=r[k]["value"];assert (t,c,k) not in slots
            slots[t,c,k]=v
            if v is not None:exp[k].add((t,c,v))
    if g["unknown_evidence"]:check(g["unknown_evidence"])
    row=rows[id];statuses[row["status"]]+=1
    assert row["metrics"]["provider"]=="scripted_offline"
    if row["status"]=="validated":
        data=row["data"]
        obs["skills"]={norm(v) for v in data["skills"] or []}
        for r in data["experience"] or []:
            t,c=norm(r["title"]),norm(r["company"])
            obs["title"].add(t);obs["company"].add(c)
            for k,v in (("start",date_label(r["start"])),("end","ongoing" if r["end_status"]=="ongoing" else date_label(r["end"]))):
                p_slots.setdefault((t,c,k),set()).add(v)
                if v is not None:obs[k].add((t,c,v))
    else:assert row["data"] is None
    for f in exp:
        counts[f,"tp"]+=len(exp[f]&obs[f]);counts[f,"fp"]+=len(obs[f]-exp[f]);counts[f,"fn"]+=len(exp[f]-obs[f])
    for key,v in slots.items():
        p=p_slots.get(key,set())
        if v is None:
            dates["unknown_slots"]+=1;dates["unknown_preserved"]+=p=={None}
        elif v=="ongoing":
            dates["ongoing_slots"]+=1;dates["ongoing_exact"]+=p=={v}
        else:
            dates["calendar_slots"]+=1;dates["calendar_exact"]+=p=={v}
            dates["calendar_claimed"]+=bool(p and p!={None})
def verify_metrics(r,tp,fp,fn):
    assert (r["tp"],r["fp"],r["fn"],r["gold"],r["predicted"])==(tp,fp,fn,tp+fn,tp+fp)
    for key,num,den in (("precision",tp,tp+fp),("recall",tp,tp+fn),("f1",2*tp,2*tp+fp+fn)):
        assert isclose(r[key],num/den) if den else r[key] is None
for f in exp:verify_metrics(reported["fields"][f],*(counts[f,k] for k in ("tp","fp","fn")))
verify_metrics(reported["micro"],*(sum(counts[f,k] for f in exp) for k in ("tp","fp","fn")))
assert dict(statuses)==reported["statuses"] and dates==Counter(calendar_slots=23,calendar_exact=22,calendar_claimed=22,ongoing_slots=3,ongoing_exact=2,unknown_slots=4,unknown_preserved=4)
assert isclose(reported["dates"]["exact_calendar_accuracy"],22/23)
assert sum(len(r["attempts"]) for r in rows.values())==13 and sum(max(0,len(r["attempts"])-1) for r in rows.values())==1
print("PASS independent gold spans, exact anchored date slots and saved extraction item sets: 100 TP/0 FP/8 FN; date 22/23; 13 attempts, one retry")
cards=load("batch3_scorecards.json")["cases"]
for case in cards:
    sc=case["scorecard"]; comps=sc["components"]
    if sc["score"] is not None:
        assert isclose(sc["score"],100*sum(c["value"]*c["weight"] for c in comps))
        required=set(sc["scored_requirement_ids"])
        credits=[r["verified_credit"] for r in sc["rubric"] if r["requirement_id"] in required]
        assert len(credits)==3 and all(c is not None for c in credits) and isclose(comps[1]["value"],mean(credits))
        assert comps[0]["value"]==sc["must_have_coverage"]["supported"]/sc["must_have_coverage"]["total"]
        source="\n".join(docs[sc["candidate_document_id"]]["known_text"])
        for r in sc["rubric"]:
            for ev in r["evidence"]:assert source[ev["start_offset"]:ev["end_offset"]]==ev["quote"]
    else:assert any(c["value"] is None for c in comps)
pairs=load("batch5_identity_pairs.json");assert pairs["numeric_pairs"]==len(pairs["pairs"])==5
assert max(abs(p["reference_score"]-p["variant_score"]) for p in pairs["pairs"])==pairs["max_absolute_score_difference"]==0
assert all(p["canonical_text_equal"] and p["shipped_provider_registry_rejects_variant"] for p in pairs["pairs"])
ad=load("batch5_adversarial_report.json");assert len(ad["cases"])==14 and all(c["passed"] for c in ad["cases"])
for c in ad["cases"]:
    if c["id"] in {"fabricated_evidence","irrelevant_evidence"}:assert c["credit"] is None and c["score"] is None
print("PASS verified-required arithmetic, exact sample quote offsets, score withheld, five paired deltas and 14 adversarial controls")
w=load("batch5_workload.json");rs=w["rows"];ms=[r["metrics"] for r in rs];times=sorted(m["elapsed_seconds"] for m in ms)
assert len(rs)==w["documents"]==50
assert Counter(r["extraction_status"] for r in rs)==w["extraction_status_counts"]
assert Counter(r["scorecard_status"] for r in rs)==w["scorecard_status_counts"]
assert Counter(str(m["validation_retries"]) for m in ms)==w["validation_retry_histogram"]
assert sum(m["extraction_attempts"] for m in ms)==w["total_document_extraction_attempts"]==47
assert sum(m["validation_retries"] for m in ms)==w["total_document_retries"]==5
assert sum(len(m["calls"]) for m in ms)==w["total_document_service_calls"]==88
assert len(w["job_metrics"]["calls"])==1 and all(m["estimated_usd"] is None for m in ms)
q=quantiles(times,n=100,method="inclusive")
for key,actual in (("mean",mean(times)),("p50",q[49]),("p95",q[94])):assert isclose(actual,w["worker_latency_seconds"][key])
assert isclose(50/w["wall_seconds"],w["throughput_documents_per_second"])
assert isclose(41/w["wall_seconds"],w["validated_documents_per_second"])
assert w["live_provider_calls"]==0 and w["provider_token_usage"] is None and w["provider_cost_usd"] is None
ref=load("batch5_reference_order.json")
assert len(ref["rows"])==10 and len(ref["reference_groups"])==4 and ref["unranked"]==["R027"]
assert ref["live_agreement"]["comparable_pairs"]==0 and ref["live_agreement"]["spearman"] is None
print("PASS independent workload denominators, retries, timings, unknown cost, and ten-case tied reference provenance")
print("PASS original archive, lock, corpus, fixture manifest, gold and historical result artifacts unchanged; revision "+pin)
