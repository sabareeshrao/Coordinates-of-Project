"""Independent stdlib reconciliation of Batch 02 captured probe and full pytest."""
import argparse
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def require(condition,message):
    if not condition:raise ValueError(message)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--results-dir",type=Path,default=ROOT/"results")
    o=p.parse_args()
    probe=json.loads((o.results_dir/"batch02-probe.json").read_bytes())
    rows=probe["tasks"]
    require(probe["status"]=="pass" and probe["provenance"]=="scripted_fixtures_not_measured_quality","probe provenance")
    raw=(ROOT/"evals/corpus.jsonl").read_bytes()
    sha=hashlib.sha256(raw).hexdigest()
    pin=re.search(r'^CORPUS_SHA256 = "([a-f0-9]{64})"$',(ROOT/"src/technical_writer/fixtures.py").read_text(),re.M)
    require(pin and pin.group(1)==sha==probe["corpus_sha256"],"fixture corpus mismatch")
    require([r["task_id"] for r in rows]==[f"T{i:02d}" for i in range(1,21)],"all 20 task probes")
    require([r["split"] for r in rows]==["acquisition"]*10+["held_out"]*10,"split mismatch")
    for i,r in enumerate(rows):
        require(r["draft_round"]==0 and r["revision_round"]==1 and r["draft_fingerprint"]!=r["revision_fingerprint"],"round identity")
        require(r["attribution_count"]==r["change_count"]==1 and len(r["candidate_evidence_ids"])==1,"source and change inventory")
        require(r["lesson_candidate_count"]==(1 if i<10 else 0),"lesson extraction isolation")
        require(r["model_attempts"]==(5 if i<10 else 4) and r["search_attempts"]==2,"role coverage")
        require(r["scripted_units"]=={"input_tokens":r["model_attempts"]*100,"output_tokens":r["model_attempts"]*40,"search_credits":2,"embedding_tokens":0},"scripted units reconcile")
        require(r["provider_attempts"]==0 and r["configured_live_cost_microusd"] is None,"no real calls/cost")
    for k,v in probe["totals"].items():require(sum(r[k] for r in rows)==v,"total mismatch")
    require(probe["real_provider_cost"] is None and probe["human_calibration"]=="Pending","no fake measurements")
    xml=ET.parse(o.results_dir/"batch02-pytest.xml").getroot()
    suite=xml.find("testsuite") if xml.tag=="testsuites" else xml
    require(suite is not None and int(suite.get("tests",0))>=169,"test execution inventory")
    require(all(int(suite.get(k,-1))==0 for k in ("errors","failures","skipped")),"test failures")
    require(sum(1 for x in suite.iter("testcase") if "test_batch02" in x.attrib.get("classname",""))>=88,"Batch 02 test inventory")
    print(json.dumps({"status":"pass","task_probes":20,"scripted_model_attempts":probe["totals"]["model_attempts"],
        "scripted_search_attempts":probe["totals"]["search_attempts"],"provider_attempts":0,"pytest_passed":int(suite.get("tests")),
        "new_batch02_tests":sum(1 for x in suite.iter("testcase") if "test_batch02" in x.attrib.get("classname",""))},indent=2))

if __name__=="__main__":main()
