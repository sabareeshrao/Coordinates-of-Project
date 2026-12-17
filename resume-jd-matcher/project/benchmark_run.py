"""Gold evaluation: saved offline regression outputs or explicitly authorized native live runs.

No real resumes, no fit scorer, no live requests in default mode. Live results stay ignored.
"""
import argparse
from dataclasses import asdict
import hashlib
import json
import os
import re
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import time

from batch_metrics import Meter, RunGate, load_price
from batch_pipeline import InputDocument, prepare_and_extract, read_local
from demo_services import SyntheticService
from evaluation import evaluate, load_json, subset, split_duration, INVALID
from extraction import InstructorProvider, ProviderFault
from gold_build import build
from privacy import FixtureRegistry, EMAIL, URL, ADDRESS, PHONE, SENSITIVE_LINE
from verify_baseline import verify

ROOT=Path(__file__).resolve().parent
GOLD=ROOT/"evals/gold_v1.json"
BASELINE_REVISION="e48f78ccf182746d4f01e2093fe2ccd884269656"
BASELINE_WORKER="""
import json,sys
from agent import parse_resume,read_resume_text
result=parse_resume(read_resume_text(sys.argv[1]))
# Keep only evaluation fields before leaving the isolated worker. Never print contact or fit.
if not isinstance(result,dict):
    print(json.dumps(None))
else:
    out={}
    if 'skills' in result: out['skills']=result['skills']
    if 'experience' in result:
        value=result['experience']
        out['experience']=[{k:r[k] for k in ('title','company','duration') if k in r}
                           if isinstance(r,dict) else None for r in value] if isinstance(value,list) else value
    print(json.dumps(out))
"""

def write_json(path,data,*,exclusive=False):
    with Path(path).open("x" if exclusive else "w",encoding="utf-8") as stream:
        json.dump(data,stream,indent=2,ensure_ascii=False)
        stream.write("\n")

def fixtures(gold,registry):
    """Verify all gold records and exact shipped bytes before any provider admission."""
    if gold!=build(): raise ValueError("gold_integrity")
    output=[]
    for record in gold["records"]:
        item=registry.entries.get(record["id"])
        if item is None or item["file"]!=record["file"] or item["sha256"]!=record["file_sha256"]:
            raise ValueError("fixture_integrity")
        doc=read_local(ROOT/"fixtures/generated"/item["file"])
        if doc.input_flag or hashlib.sha256(doc.data).hexdigest()!=item["sha256"] or registry.lookup(doc.filename,doc.data)!=item:
            raise ValueError("fixture_integrity")
        output.append((record,doc))
    return output

def capture_enhanced(cases,provider,registry,price=None):
    gate=RunGate()
    result=[]
    for record,doc in cases:
        meter=Meter(provider,None,gate,price)
        extraction,view=prepare_and_extract(doc,meter,registry,"candidate")
        # Only validated source-grounded professional output, no raw failed payload.
        result.append({"id":record["id"],"status":extraction.status,"flags":list(extraction.flags),
            "view_id":extraction.view_id,"data":extraction.data.model_dump(mode="json") if extraction.status=="validated" else None,
            "attempts":[asdict(a) for a in extraction.attempts],"metrics":asdict(meter.finish(extraction,extraction.status))})
    return result

def baseline_python():
    return ROOT/"baseline/.venv"/("Scripts/python.exe" if os.name=="nt" else "bin/python")

def preflight_baseline(python):
    if not python.is_file(): return None
    try:
        names=[line.split("==")[0] for line in (ROOT/"baseline/requirements.txt").read_text().splitlines() if line]
        expected=dict(line.split("==") for line in (ROOT/"baseline/requirements.txt").read_text().splitlines() if line)
        proc=subprocess.run([str(python),"-c",
            "import json,sys,importlib.metadata;print(json.dumps({n:importlib.metadata.version(n) for n in sys.argv[1:]}))",
            *names],capture_output=True,text=True,timeout=15,check=True)
        versions=json.loads(proc.stdout)
        return versions if versions==expected else None
    except (OSError,ValueError,subprocess.SubprocessError): return None

def safe_scalar(value,*,duration=False):
    if value is None: return None
    if not isinstance(value,str) or not 1<=len(value)<=300 or "\n" in value or "\r" in value:
        return {"invalid":True}
    if EMAIL.search(value) or URL.search(value) or ADDRESS.search(value) or SENSITIVE_LINE.match(value):
        return {"invalid":True}
    if any(len(re.sub(r"\D","",p))>=10 for p in PHONE.findall(value)):
        if not duration or INVALID in split_duration(value): return {"invalid":True}
    return value

def sanitize_baseline(value):
    """Keep original evaluation-shaped fields only; malformed fields remain invalid.

    Local ignored evidence, not a certified anonymized public dataset. No raw stdout retained.
    """
    if not isinstance(value,dict): return None
    result={}
    if "skills" in value:
        skills=value["skills"]
        if isinstance(skills,dict):
            # The four original schema groups, plus other group values only under a safe
            # generic bucket, so invented categories cannot hide an invented skill.
            groups={"languages","frameworks","tools","soft_skills"}
            result["skills"]={}
            extra=[]
            for k,v in skills.items():
                cleaned=[safe_scalar(x) for x in v] if isinstance(v,list) else None if v is None else {"invalid":True}
                if k in groups: result["skills"][k]=cleaned
                elif isinstance(cleaned,list): extra.extend(cleaned)
                elif cleaned is not None: extra.append({"invalid":True})
            if extra: result["skills"]["other_groups"]=extra
        else: result["skills"]=None if skills is None else {"invalid":True}
    if "experience" in value:
        raw=value["experience"]
        result["experience"]=[{k:safe_scalar(r[k],duration=k=="duration") for k in ("title","company","duration") if k in r}
                              if isinstance(r,dict) else {"invalid":True} for r in raw] if isinstance(raw,list) else None if raw is None else {"invalid":True}
    return result

def capture_baseline(cases,python):
    env=dict(os.environ,OPENAI_BASE_URL="https://api.openai.com/v1",OPENAI_API_BASE="https://api.openai.com/v1",
             LANGSMITH_TRACING="false",LANGSMITH_TRACING_V2="false",LANGCHAIN_TRACING_V2="false",LANGCHAIN_TRACING="false",
             PYTHON_DOTENV_DISABLED="1")
    results=[];blocked=False
    for record,doc in cases:
        row={"id":record["id"],"status":"format_not_supported","data":None,"worker_attempts":0,
             "provider_requests":None,"input_tokens":None,"output_tokens":None,"estimated_usd":None}
        if record["format"]!="pdf":
            results.append(row);continue
        if blocked:
            row["status"]="not_attempted_after_worker_failure";results.append(row);continue
        start=time.perf_counter()
        row["worker_attempts"]=1
        try:
            # Exact approved bytes, isolated scratch copy, no original path/TOCTOU race.
            with TemporaryDirectory() as folder:
                safe_path=Path(folder)/"synthetic.pdf"
                safe_path.write_bytes(doc.data)
                proc=subprocess.run([str(python),"-c",BASELINE_WORKER,str(safe_path)],cwd=ROOT/"baseline",
                                    env=env,capture_output=True,text=True,timeout=120,check=False)
            if proc.returncode:
                row["status"]="provider_or_parser_failure";blocked=True
            else:
                row["data"]=sanitize_baseline(json.loads(proc.stdout))
                row["status"]="parsed" if row["data"] is not None else "invalid_output"
        except (subprocess.TimeoutExpired,OSError,ValueError,TypeError):
            row["status"]="timeout_or_invalid_output";blocked=True
        # Native SDK default retries not instrumented; outer worker attempts only.
        row["elapsed_seconds"]=time.perf_counter()-start
        results.append(row)
    return results

def stripped_times(rows):
    result=[]
    for row in rows:
        m=row["metrics"]
        result.append({**row,"metrics":{k:v for k,v in m.items() if k not in {"elapsed_seconds","calls"}} |
             {"calls":[{k:v for k,v in c.items() if k!="seconds"} for c in m["calls"]]}})
    return json.loads(json.dumps(result))

def pending(key,versions):
    return {"scope":"live baseline/enhanced extraction comparison on gold-v1; PDF common subset",
            "status":"Pending","authorized_key_configured":key,"baseline_dependency_check":versions,
            "prerequisites":[p for p,missing in (
                ("OPENAI_API_KEY in authorized process environment and explicit --live opt-in",not key),
                ("isolated baseline Python with exact original requirements",versions is None)) if missing],
            "baseline_source_revision":BASELINE_REVISION,"baseline_model":"gpt-4o-mini","baseline_temperature":0,
            "enhanced_requested_model":"gpt-4o-mini (comparison requires same alias)",
            "total_gold":15,"native_common_pdf":9,"baseline_live_worker_attempts":0,"enhanced_live_calls":0,
            "baseline_metrics":None,"enhanced_metrics":None,
            "agreement_live":None,"identity_live":None}

def main():
    parser=argparse.ArgumentParser()
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--check",action="store_true")
    mode.add_argument("--live",action="store_true",help="Authorize live extraction on exact shipped synthetic benchmark only.")
    parser.add_argument("--baseline-python",type=Path,default=baseline_python())
    parser.add_argument("--output",type=Path,default=ROOT/"results/batch5-live")
    args=parser.parse_args()
    gold=load_json(GOLD);registry=FixtureRegistry();cases=fixtures(gold,registry)
    pdf_ids=[r["id"] for r,_ in cases if r["format"]=="pdf"]
    if args.live:
        verify()
        key=bool(os.environ.get("OPENAI_API_KEY"))
        versions=preflight_baseline(args.baseline_python)
        if not key or versions is None:
            report=pending(key,versions)
            print(json.dumps(report,indent=2));return 2
        # Fixed alias for comparable requested model, not proof of backend version equality.
        if os.environ.get("OPENAI_MODEL","gpt-4o-mini")!="gpt-4o-mini":
            print(json.dumps({"status":"Pending","reason":"comparison_requires_gpt-4o-mini","live_calls":0}));return 2
        # Require ignored local folder, never overwrite or publish outputs.
        if not args.output.resolve().is_relative_to((ROOT/"results").resolve()):
            print(json.dumps({"status":"blocked","reason":"live_output_must_be_under_ignored_results"}));return 2
        args.output.mkdir(parents=True,exist_ok=False)
        provider=InstructorProvider.from_environment(authorized=True)
        enhanced=capture_enhanced(cases,provider,registry,load_price(os.environ.get("MATCHER_PRICING_FILE"),provider.model))
        write_json(args.output/"enhanced-professional.json",enhanced,exclusive=True)
        provider_stop=any(set(r["flags"])&{"rate_limit","provider_auth"} for r in enhanced)
        baseline=([{"id":r["id"],"status":"not_attempted_provider_gate" if r["format"]=="pdf" else "format_not_supported",
                     "worker_attempts":0,"data":None,"provider_requests":None,"input_tokens":None,"output_tokens":None,"estimated_usd":None}
                    for r,_ in cases] if provider_stop else capture_baseline(cases,args.baseline_python))
        write_json(args.output/"baseline-professional.json",baseline,exclusive=True)
        # Reopen actual saved outputs before computing metrics.
        enhanced=load_json(args.output/"enhanced-professional.json");baseline=load_json(args.output/"baseline-professional.json")
        baseline_complete=all(r["worker_attempts"]==1 for r in baseline if r["id"] in pdf_ids)
        report={"scope":"authorized live extraction only; no fit scorer","gold_version":gold["version"],
            "comparison_status":"observations_complete" if baseline_complete and not provider_stop else "Pending (incomplete live attempts)",
            "native_baseline_attempted":sum(r["worker_attempts"] for r in baseline),
            "enhanced_admitted_service_calls":sum(len(r["metrics"]["calls"]) for r in enhanced),
            "baseline_revision":BASELINE_REVISION,"baseline_dependency_versions":versions,
            "baseline_model":"gpt-4o-mini","baseline_temperature":0,"baseline_outer_worker_limit":1,
            "baseline_sdk_requests_or_tokens":"not observable from unmodified original response",
            "enhanced_model":provider.model,"enhanced_temperature":"SDK default; not explicitly set",
            "enhanced_max_attempts":4,"enhanced_sdk_retries":0,
            "enhanced_all":evaluate(gold,enhanced,"enhanced"),
            "native_pdf_ids":pdf_ids,
            "enhanced_pdf":evaluate(subset(gold,pdf_ids),[r for r in enhanced if r["id"] in pdf_ids],"enhanced"),
            "baseline_pdf":evaluate(subset(gold,pdf_ids),[r for r in baseline if r["id"] in pdf_ids],"baseline") if baseline_complete else None}
        write_json(args.output/"metrics.json",report,exclusive=True)
        print("Live saved local metrics (do not publish raw outputs without review).");return 0
    service=SyntheticService(exercise_retry=True)
    output=capture_enhanced(cases,service,registry)
    raw=ROOT/"evals/batch5_scripted_outputs.json";metrics=ROOT/"evals/batch5_scripted_metrics.json"
    if args.check:
        saved=load_json(raw);assert stripped_times(saved)==stripped_times(output)
    else:
        write_json(raw,output)
    # Calculate only from saved outputs; these are contract regression diagnostics, not model accuracy.
    report={"scope":"Actual saved scripted outputs from real local readers and deterministic synthetic service; regression diagnostics only, NOT live model accuracy.",
            "gold_version":gold["version"],"method":"scripted_offline","live_provider_calls":0,
            "enhanced_regression":evaluate(gold,load_json(raw),"enhanced"),
            "baseline_model_metrics":None,"live_enhanced_model_metrics":None}
    if args.check: assert load_json(metrics)==report
    else: write_json(metrics,report)
    print(json.dumps({"scope":"scripted regression only","statuses":report["enhanced_regression"]["statuses"],
        "micro":report["enhanced_regression"]["micro"],"dates":report["enhanced_regression"]["dates"]},indent=2));return 0
if __name__=="__main__": sys.exit(main())
