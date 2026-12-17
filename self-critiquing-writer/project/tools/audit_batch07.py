"""Independent stdlib reconciliation of actual worker exports, JUnit and browser files."""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
def sha(data):return hashlib.sha256(data).hexdigest()
def stable(v):return sha(json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode())
def read(path):return json.loads(path.read_bytes())
def check_export(path):
    data=read(path);w=data["workspace"];g=w["run"]["graph"];r=g["report"]
    assert data["sha256"]==stable(w)
    assert r["task_id"]=="T01" and r["mode"]=="offline" and r["selected_round"]==0
    assert r["stop_reason"]=="diminishing_returns" and len(r["drafts"])==len(w["judged"])==2
    assert r["usage"]["provider_attempts"]==w["run"]["usage"]["provider_attempts"]==0
    assert [n["stage"] for n in g["nodes"]]==[p["stage"] for p in w["progress"] if p["stage"] in
        {"initial_search","actor","critic","revision_search","revisor","finalize"} and p["status"]!="running"]
    assert w["run"]["usage"]["attempts_model"]==4 and w["run"]["usage"]["attempts_search"]==4
    assert w["run"]["usage"]["attempts_embedding"]==0
    assert all(j["record"]["usage"]["provider_attempts"]==0 for j in w["judged"])
    return w

def browser_audit(directory):
    a=read(directory/"browser-audit.json")
    assert a["status"]=="passed" and a["loopback"] and a["real_provider_attempts"]==0
    assert not a["external_origins"] and not a["page_errors"] and not a["failed_requests"]
    assert a["mobile"]["dimensions"]["document"]<=392
    assert a["mobile"]["dimensions"]["mainScroll"]<=a["mobile"]["dimensions"]["main"]+2
    for name,d in a["downloads"].items():assert sha((directory/name).read_bytes())==d
    for name in ("desktop-run.json","mobile-run.json"):check_export(directory/name)
    assert "Round 0" in (directory/"desktop-selected.md").read_text()
    assert read(directory/"desktop-experiment.json")["runs"]==70
    assert read(directory/"desktop-frozen.json")["lessons"]==[]
    for name,dim in [("desktop-input.png",(1440,1000)),("desktop-result.png",(1440,1000)),
          ("desktop-comparison.png",(1440,1000)),("desktop-memory.png",(1440,1000)),
          ("desktop-evaluation.png",(1440,1000)),("mobile-result.png",(390,844))]:
        png=(directory/name).read_bytes()
        assert png[:8]==b"\x89PNG\r\n\x1a\n" and struct.unpack(">II",png[16:24])==dim
    return {"browser":"passed","version":a["browser"],"screenshots":6,"downloads":len(a["downloads"])}

def main():
    ap=argparse.ArgumentParser();ap.add_argument("--results-dir",type=Path,default=ROOT/"results")
    ap.add_argument("--browser-dir",type=Path);ap.add_argument("--browser-only",action="store_true")
    args=ap.parse_args();out={}
    if not args.browser_only:
        p=args.results_dir;w=check_export(p/"batch07-offline-export.json");probe=read(p/"batch07-probe.json")
        assert probe["provider_attempts"]==0 and probe["drafts"]==2 and probe["selected_round"]==0
        m=probe["memory"];assert m["pending"]>=1 and m["approved"]==1 and m["snapshot"]==m["heldout_snapshot"]
        assert m["heldout_updates"]==m["after_reset_active"]==0 and m["frozen_preserved"]
        assert w["run"]["graph"]["nodes"]==probe["nodes"]
        assert "Round 0" in (p/"batch07-selected.md").read_text()
        suite=ET.parse(p/"batch07-pytest.xml").getroot()
        suites=[suite] if suite.tag=="testsuite" else suite.findall("testsuite")
        tests=sum(int(s.get("tests")) for s in suites)
        assert tests>=510 and all(int(s.get(k,0))==0 for s in suites for k in ("errors","failures","skipped"))
        out={"status":"passed","tests":tests,"provider_attempts":0,"actual_graph_nodes":len(probe["nodes"]),
             "export_digest_verified":True,"frozen_snapshot_preserved":True}
    if args.browser_dir:out.update(browser_audit(args.browser_dir))
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":main()
