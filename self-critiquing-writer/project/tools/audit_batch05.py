"""Independent stdlib audit: blind mapping, exact anchors, scores, metrics, Pending labels."""
import argparse
from collections import Counter
from decimal import Decimal
import hashlib
import json
import math
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
CRITERIA=("correctness","completeness","clarity","evidence","concision")


def require(condition,message):
    if not condition:raise ValueError(message)


def digest(value):
    return hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()


def mean(scores):
    require(set(scores)==set(CRITERIA) and all(type(v) is int and 1<=v<=10 for v in scores.values()),"strict scores")
    return Decimal(sum(scores.values()))/5


def rank(values):
    result=[]
    for value in values:
        result.append(1+sum(x<value for x in values)+(sum(x==value for x in values)-1)/2)
    return result


def metrics(pairs):
    n=len(pairs)
    deltas={k:[abs(a[k]-b[k]) for a,b in pairs] for k in CRITERIA}
    all_diff=[d for values in deltas.values() for d in values]
    exact=all_diff.count(0);within=sum(d<=1 for d in all_diff)
    a=[mean(x) for x,y in pairs];b=[mean(y) for x,y in pairs]
    rho=None
    if n>=3 and len(set(a))>1 and len(set(b))>1:
        x,y=rank(a),rank(b);mx=sum(x)/n;my=sum(y)/n
        rho=round(sum((i-mx)*(j-my) for i,j in zip(x,y,strict=True))/
                  math.sqrt(sum((i-mx)**2 for i in x)*sum((j-my)**2 for j in y)),8)
    return {"pairs":n,"criterion_denominator":5*n,"criterion_mae":round(sum(all_diff)/(5*n),8),
        "criterion_mae_by_name":{k:round(sum(v)/n,8) for k,v in deltas.items()},
        "exact_count":exact,"exact_rate":round(exact/(5*n),8),"within_one_count":within,
        "within_one_rate":round(within/(5*n),8),
        "overall_mae":round(float(sum(abs(i-j) for i,j in zip(a,b,strict=True))/n),8),"spearman_rho":rho}


def compare_metrics(stored,pairs):
    for key,value in metrics(pairs).items():require(stored[key]==value,f"agreement arithmetic {key}")


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--results-dir",type=Path,default=ROOT/"results")
    out=p.parse_args().results_dir
    def load(name):return json.loads((out/name).read_bytes())
    def lines(name):return list(map(json.loads,(out/name).read_text().splitlines()))
    probe=load("batch05-probe.json");worksheet=load("batch05-worksheet.json")
    rubric=hashlib.sha256((ROOT/"rubric.md").read_bytes()).hexdigest()
    require(probe["rubric_sha256"]==worksheet["rubric_sha256"]==rubric,"rubric hash")
    require(probe["provenance"]=="scripted_not_measured" and probe["selection_declared_before_judge"],"probe provenance and selection")
    tasks={t["id"]:t for t in map(json.loads,(ROOT/"evals/tasks.jsonl").read_text().splitlines())}
    writer_rows=lines("batch05-writer-runs.jsonl")
    require([r["task_id"] for r in writer_rows]==list(tasks)[10:],"held out writer tasks")
    writers={r["writer_run_id"]:r for r in writer_rows}
    for w in writer_rows:
        require(w["task_fingerprint"]==digest(tasks[w["task_id"]]),"writer task identity")
        require(len(w["drafts"])==len(w["critiques"])==2,"writer draft inventory")
        require(all(e["role"]!="judge" and e["measurement"]=="scripted" for e in w["usage"]["entries"]),"no judge in loop")
        require(w["usage"]["provider_attempts"]==0 and w["usage"]["configured_live_cost_microusd"] is None,"writer cost")
    rows=lines("batch05-cases.jsonl");mapping=lines("batch05-blind-mapping.jsonl")
    cases={c["case_id"]:c for c in rows};maps={m["case_id"]:m for m in mapping}
    require(len(cases)==len(maps)==len(rows)==len(mapping)==20 and list(cases)==list(maps),"blind inventory")
    require(list(cases)==sorted(cases,key=lambda cid:digest({"seed":probe["seed"],"case":cid})),"seeded blind order")
    for cid,c in cases.items():
        m=maps[cid];w=writers[m["writer_run_id"]];t=tasks[m["task_id"]];i=m["source_round"]
        d=w["drafts"][i];critic=w["critiques"][i];b=json.loads(c["payload_json"])
        require(c["draft_fingerprint"]==digest(b) and c["rubric_sha256"]==rubric,"public fingerprint")
        require(set(b)=={"task","audience","must_cover","word_budget","evidence","draft"},"blind metadata fields")
        require((b["task"],b["audience"],b["must_cover"])==(t["task"],t["audience"],t["must_cover"]),"task content")
        require(set(b["draft"])=={"title","claims"} and b["draft"]=={"title":d["title"],"claims":d["claims"]},"exact blinded draft")
        require(m["source_draft_fingerprint"]==digest(d)==critic["draft_fingerprint"] and m["critic_scores"]==critic["scores"],"source/critic mapping")
        require(m["writer_selected"]==(w["selected_round"]==i),"writer selection")
        require(cid=="B-"+digest({"seed":probe["seed"],"original":digest(d),"writer":m["writer_run_id"],"blind":digest(b)}),"case ID")
        evidence={e["evidence_id"]:e for e in w["evidence"]}
        used={x["evidence_id"] for claim in d["claims"] for x in claim["citations"]}
        require(set(e["id"] for e in b["evidence"])==used,"only cited evidence")
        for e in b["evidence"]:
            original=evidence[e["id"]]
            require(e=={"id":original["evidence_id"],**{k:original[k] for k in ("url","title","excerpt")},
                       "provenance":original["origin"]},"exact evidence projection")
        require(all(cite["quote"] in evidence[cite["evidence_id"]]["excerpt"] for claim in d["claims"] for cite in claim["citations"]),"citation exact")
    selected=[cid for cid in cases if maps[cid]["source_round"]==(int(maps[cid]["task_id"][1:])-11)%2]
    require([c["case_id"] for c in worksheet["cases"]]==selected and len(selected)==10,"predeclared worksheet selection")
    require(all(c==cases[c["case_id"]] for c in worksheet["cases"]),"worksheet identity")
    template=load("batch05-human-labels-template.json")["labels"]
    require([row["case_id"] for row in template]==selected,"template case IDs")
    for row in template:
        require(row["reviewer_id"] is None and row["timestamp"] is None and not row["independent_review"]
                and all(v is None for v in row["scores"].values()) and all(not n["rationale"] and not n["quote"] for n in row["notes"]),
                "no fabricated human labels")
    cal=load("batch05-calibration.json")
    require(cal["status"]=="Pending" and cal["human_labels"]==cal["paired_available"]==cal["genuine_live_pairs"]==0
            and cal["available_judge_scores"]==10 and cal["metrics"] is None,"calibration pending")
    require((out/"batch05-human-worksheet.md").read_text().count("## Draft ")==10,"worksheet count")
    passes={name:lines(f"batch05-judge-{name}.jsonl") for name in ("primary","repeat","reverse")}
    require([r["rating"]["case_id"] for r in passes["primary"]]==list(cases),"primary order")
    require([r["rating"]["case_id"] for r in passes["repeat"]]==selected,"repeat order")
    require([r["rating"]["case_id"] for r in passes["reverse"]]==selected[::-1],"reverse order")
    baseline={}
    for name,recs in passes.items():
        for rec in recs:
            rating=rec["rating"];cid=rating["case_id"];case=cases[cid];body=json.loads(case["payload_json"])
            require(rating["status"]=="ok" and rating["provenance"]=="scripted_not_measured" and rating["draft_fingerprint"]==case["draft_fingerprint"],"judge status/provenance")
            assessment=rating["assessment"];mean(assessment["scores"])
            require(rating["rubric_sha256"]==rubric and rating["protocol"]=="day06-independent-judge-v1","judge protocol")
            blind={"task_id":maps[cid]["task_id"],"round":0,**body["draft"]}
            require(rating["blinded_domain_fingerprint"]==digest(blind)==assessment["draft_fingerprint"],"assessment identity")
            require(tuple(x["criterion"] for x in assessment["notes"])==CRITERIA,"criterion rationale inventory")
            draft_body="\n\n".join(x["text"] for x in body["draft"]["claims"])
            for note in assessment["notes"]:
                require(bool(note["quote"] or note["missing_requirement"]) and
                    (not note["quote"] or note["quote"] in draft_body) and
                    (not note["missing_requirement"] or note["missing_requirement"] in body["must_cover"]) and
                    set(note["evidence_ids"])<={e["id"] for e in body["evidence"]},"grounded rationale")
            spec=rec["model_spec"]
            require(spec["role"]=="judge" and spec["model"]==rating["model"],"separate judge model")
            require(rating["configuration_digest"]==digest({"spec":spec,"protocol":rating["protocol"],
                    "rubric_sha256":rubric,"temperature":0,"strict":True,"store":False}),"config digest")
            u=rec["usage"]
            require(u["attempts_model"]==1 and u["provider_attempts"]==0 and u["configured_live_cost_microusd"] is None,"judge attempts/cost")
            require(len(u["entries"])==1 and u["entries"][0]["role"]=="judge" and u["entries"][0]["request_digest"]==rating["request_digest"]
                    and u["entries"][0]["status"]=="ok" and u["entries"][0]["measurement"]=="scripted","isolated judge ledger")
            if name=="primary":baseline[cid]=rating
            else:
                require(rating["request_digest"]==baseline[cid]["request_digest"] and rating["assessment"]==baseline[cid]["assessment"],"repeatability/order drift")
    comp=probe["comparison"]
    require(comp["drafts"]==comp["judge_scored"]==comp["critic_scored"]==20 and comp["writer_runs"]==10,"comparison denominator")
    pairs=[]
    for row in comp["rows"]:
        cid=row["case_id"];a=maps[cid]["critic_scores"];b=baseline[cid]["assessment"]["scores"];pairs.append((a,b))
        require(row["critic_scores"]==a and row["judge_scores"]==b and Decimal(row["judge_minus_critic"])==mean(b)-mean(a),"critic-judge delta")
        require(row["critic_threshold"]==(mean(a)>=8) and row["judge_threshold"]==(mean(b)>=8),"threshold independence")
    compare_metrics(comp["paired_discrepancy"],pairs)
    require(comp["critic_accepted"]==sum(mean(a)>=8 for a,b in pairs) and comp["judge_accepted"]==sum(mean(b)>=8 for a,b in pairs),"separate acceptance")
    require(all(comp[k] is None for k in ("writer_run_cost_deduplicated_microusd","judge_cost_microusd","judge_cost_per_accepted_case_microusd")),"null unmeasured costs")
    for kind,name in (("repeat","repeat"),("reverse_order","reverse")):
        bias=next(v for v in probe["bias_probes"] if v["kind"]==kind)
        require(bias["first_order"]==selected and bias["second_order"]==[r["rating"]["case_id"] for r in passes[name]],"bias comparison order")
        compare_metrics(bias["drift"],[(baseline[cid]["assessment"]["scores"],baseline[cid]["assessment"]["scores"]) for cid in selected])
    require(probe["judge_attempts"]==sum(len(v) for v in passes.values())==40 and probe["writer_attempts"]==40
            and probe["writer_search_attempts"]==40 and probe["provider_attempts"]==0 and probe["actual_human_labels"]==0
            and probe["actual_live_cost"] is None,"aggregate accounting")
    xml=ET.parse(out/"batch05-pytest.xml").getroot();suite=xml.find("testsuite") if xml.tag=="testsuites" else xml
    require(suite is not None and all(int(suite.get(k,-1))==0 for k in ("errors","failures","skipped")),"pytest failure")
    total=int(suite.get("tests",0));new=sum("test_batch05" in x.attrib.get("classname","") for x in suite.iter("testcase"))
    require(total-new>=336 and new>=78,"test inventory")
    print(json.dumps({"status":"pass","writer_tasks":10,"independently_judged_drafts":20,"worksheet_drafts":10,
        "judge_attempts":40,"repeat_pairs":10,"reverse_order_pairs":10,"actual_human_labels":0,
        "calibration_status":"Pending","live_provider_attempts":0,"pytest_passed":total,"new_batch05_tests":new,
        "scripted_critic_accepted":comp["critic_accepted"],"scripted_judge_accepted":comp["judge_accepted"]},indent=2))


if __name__=="__main__":main()
