"""Independent standard-library reconciliation of Batch 04 evidence."""
import argparse
from collections import Counter
from decimal import Decimal
import hashlib
import json
import math
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]


def require(condition,message):
    if not condition:raise ValueError(message)


def digest(value):
    return hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--results-dir",type=Path,default=ROOT/"results")
    out=p.parse_args().results_dir
    probe=json.loads((out/"batch04-probe.json").read_bytes())
    envelope=json.loads((out/"batch04-frozen.json").read_bytes())
    snap=envelope["snapshot"];frozen=digest(snap)
    require(frozen==envelope["sha256"]==probe["frozen_digest"],"snapshot digest")
    require(snap["schema_version"]==1 and snap["config"]["embedding"]=={"model":"scripted-hash-v1","dimensions":128},"embedding contract")
    require(probe["provenance"]=="scripted_not_measured" and probe["actual_provider_cost"] is None,"provenance")
    require(probe["review_policy"]=="authored_fixture_policy_not_human_evaluation" and probe["human_calibration"]=="Pending","review provenance")
    tasks={t["id"]:t for t in map(json.loads,(ROOT/"evals/tasks.jsonl").read_text().splitlines())}
    acquisition=probe["acquisition"];held=probe["held_out"]
    require([r["task_id"] for r in acquisition]==list(tasks)[:10] and [r["task_id"] for r in held]==list(tasks)[10:],"task split")
    traces=list(map(json.loads,(out/"batch04-learning.jsonl").read_text().splitlines()))
    require([t["task_id"] for t in traces]==list(tasks)[:10],"trace task alignment")
    contributions={};counts=Counter();prior=None
    for trace,row in zip(traces,acquisition,strict=True):
        task=tasks[row["task_id"]];tid=task["id"]
        if prior is not None:require(row["before"]==prior,"persisted acquisition chaining")
        prior=row["after"]
        require(row["status"]=="stored_or_review_pending" and row["extracted_candidates"]==2 and row["rejected_candidates"]==0,"acquisition results")
        drafts=trace["drafts"];critiques=trace["critiques"]
        require([digest(d) for d in drafts]==row["draft_fingerprints"] and len(drafts)==len(critiques)==2,"draft trace")
        for d,c in zip(drafts,critiques,strict=True):
            require(d["task_id"]==c["task_id"]==tid and c["draft_fingerprint"]==digest(d),"draft/critic linkage")
            body="\n\n".join(x["text"] for x in d["claims"])
            require(all(i["quote"] in body for i in c["issues"]),"issue grounding")
        require([str(Decimal(sum(c["scores"].values()))/5) for c in critiques]==row["critic_scores_scripted"],"scripted score arithmetic")
        for candidate in trace["extraction"]["candidates"]:
            key=digest(candidate);require(key not in contributions,"distinct candidates")
            contributions[key]=candidate
            require(candidate["family"]==task["family"] and candidate["origin"]=="scripted_fixture","candidate scope")
            require({s["round"] for s in candidate["sources"]}=={0,1},"recurrence")
            for source in candidate["sources"]:
                c=critiques[source["round"]];d=drafts[source["round"]]
                issue=next(i for i in c["issues"] if i["id"]==source["issue_id"])
                require(source["task_id"]==tid and source["task_fingerprint"]==digest(task),"source task")
                require(source["critique_digest"]==digest(c) and source["draft_fingerprint"]==digest(d)
                        and source["issue_digest"]==digest(issue) and source["criterion"]==issue["criterion"],"source issue")
        require(trace["updates"]==row["updates"] and trace["injected_lesson_ids"]==row["injected_lesson_ids"],"trace updates and injection")
        require([h["lesson_id"] for h in row["retrieved"]]==row["injected_lesson_ids"],"actor injection")
        require([e["attempt"] for e in trace["usage"]]==list(range(1,len(trace["usage"])+1)),"usage attempt linkage")
        count=Counter(e["operation"] for e in trace["usage"])
        require(count["model"]==row["model_attempts"]==5 and count["search"]==row["search_attempts"]==4
                and count["embedding"]==row["embedding_attempts"],"usage inventory")
        require(all(e["measurement"]=="scripted" and e["status"]=="ok" and "elapsed_ms" not in e for e in trace["usage"]),"scripted trace usage")
        for u in row["updates"]:counts[u["action"]]+=1
        require(row["provider_attempts"]==0 and row["configured_live_cost_microusd"] is None,"no provider expenditure")
    require(prior==frozen and counts=={"added":13,"exact_merge":7},"bounded lesson consolidation")
    require(snap["revision"]==20 and len(snap["lessons"])==probe["stored_lessons"]==13,"snapshot inventory")
    mapping={l["id"]:l for l in snap["lessons"]};stored={}
    require(len(mapping)==13,"unique identities")
    for l in snap["lessons"]:
        require(l["id"]=="L-"+digest({"rule":l["rule"],"scope":l["scope"],"family":l["family"]}),"lesson identity")
        require(l["review"]["status"]=="approved" and l["review"]["reviewer"]=="fixture_policy","explicit review")
        require(len(l["vector"])==128 and abs(math.sqrt(sum(x*x for x in l["vector"]))-1)<1e-7,"vector normalization")
        sources={s["task_id"] for c in l["contributions"] for s in c["sources"]}
        require(l["support_count"]==len(sources) and sources<=set(list(tasks)[:10]),"unique acquisition support")
        for c in l["contributions"]:
            key=digest(c);require(key not in stored,"candidate double-count")
            stored[key]=c
            require(c["rule"]==l["rule"],"exact canonical fixture consolidation")
            require(l["scope"]=="global" and l["family"]=="general" or l["scope"]=="family" and c["family"]==l["family"],"scope")
    require(stored==contributions and len(stored)==20,"all extracted candidates accounted")
    require(sorted(l["support_count"] for l in snap["lessons"] if l["scope"]=="global")==[3,3,4],"global support distribution")
    require(sum(l["scope"]=="family" for l in snap["lessons"])==probe["family_lessons"]==10,"family coverage")
    for row in held:
        require(row["before"]==row["after"]==frozen and row["status"]=="read_only"
                and row["extracted_candidates"]==0 and not row["updates"],"frozen held-out isolation")
        hits=row["retrieved"];require(0<len(hits)<=5,"retrieval cap")
        require([h["score"] for h in hits]==sorted([h["score"] for h in hits],reverse=True),"ranking")
        require([h["lesson_id"] for h in hits]==row["injected_lesson_ids"],"injection")
        require(any(h["family"]==tasks[row["task_id"]]["family"] for h in hits),"relevant family hit")
        for hit in hits:
            lesson=mapping[hit["memory_id"]]
            require(hit["scope"]==lesson["scope"] and hit["family"]==lesson["family"],"hit identity")
            require(lesson["scope"]=="global" or lesson["family"]==tasks[row["task_id"]]["family"],"read scope")
            require(hit["source_task_ids"]==sorted({s["task_id"] for c in lesson["contributions"] for s in c["sources"]}),"hit provenance")
        require(row["embedding_attempts"]==1 and row["provider_attempts"]==0,"held out usage")
    off=probe["memory_off"]
    require(off["status"]=="memory_off" and not off["retrieved"] and not off["updates"] and off["embedding_attempts"]==0
            and off["before"] is None and off["after"] is None,"memory off isolation")
    for key,value in probe["totals"].items():require(sum(r[key] for r in acquisition+held)==value,"aggregate usage")
    xml=ET.parse(out/"batch04-pytest.xml").getroot();suite=xml.find("testsuite") if xml.tag=="testsuites" else xml
    require(suite is not None and all(int(suite.get(k,-1))==0 for k in ("errors","failures","skipped")),"pytest failure")
    total=int(suite.get("tests",0));new=sum("test_batch04" in x.attrib.get("classname","") for x in suite.iter("testcase"))
    require(total-new>=259 and new>=77,"test inventory")
    print(json.dumps({"status":"pass","acquisition_tasks":10,"held_out_read_only_tasks":10,"memory_off_tasks":1,
        "candidates":20,"stored_reviewed_rules":13,"family_rules":10,"global_rules":3,"exact_merges":7,
        "global_support_counts":[3,3,4],"frozen_digest":frozen,"totals":probe["totals"],
        "pytest_passed":total,"new_batch04_tests":new,"live_provider_attempts":0},indent=2))


if __name__=="__main__":main()
