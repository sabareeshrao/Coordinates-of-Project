"""Actual writer/judge execution; blinded worksheet, comparison and order probes."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from technical_writer.calibration import CalibrationWorksheet,HumanLabelSet,blank_labels,calibrate,render_worksheet
from technical_writer.graph import run_writer
from technical_writer.judge import prepare_case,evaluate_case,blinded_order,RUBRIC_SHA256
from technical_writer.judge_metrics import compare_cases,compare_passes
from technical_writer.providers import ProviderGateway
from technical_writer.registry import load_pinned_registry


def deny_network(event,args):
    if event in {"socket.connect","socket.connect_ex","socket.getaddrinfo","socket.gethostbyname","socket.gethostbyname_ex"}:
        raise RuntimeError("Batch 05 probe forbids network")


def stable_usage(usage):
    if usage is None:return None
    value=usage.model_dump(mode="json")
    for entry in value["entries"]:entry.pop("elapsed_ms")
    return value


def stable_record(record):
    return {"rating":record.rating.model_dump(mode="json"),
            "model_spec":record.model_spec.model_dump(mode="json"),"usage":stable_usage(record.usage)}


def write_json(out,name,value):
    (out/name).write_text(json.dumps(value,indent=2,ensure_ascii=False)+"\n")


def write_jsonl(out,name,values):
    (out/name).write_text("".join(json.dumps(value,sort_keys=True,separators=(",",":"),ensure_ascii=False)+"\n" for value in values))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--results-dir",type=Path,default=ROOT/"results")
    out=p.parse_args().results_dir;out.mkdir(parents=True,exist_ok=True)
    sys.addaudithook(deny_network)
    seed=20261217
    cases=[];bindings={};writer_runs=[]
    for task in list(load_pinned_registry().values())[10:]:
        writer=ProviderGateway.offline(task,graph_fixtures=True)
        result=run_writer(writer)
        per=[]
        for i in range(len(result.report.drafts)):
            case=prepare_case(writer,result,i,seed=seed)
            cases.append(case);per.append(case)
            bindings[case.public.case_id]=(writer,result,case)
        writer_runs.append({"writer_run_id":per[0].mapping.writer_run_id,"task_id":task.id,
            "task_fingerprint":task.fingerprint(),"drafts":[d.model_dump(mode="json") for d in result.report.drafts],
            "critiques":[c.model_dump(mode="json") for c in result.report.critiques],
            "evidence":[e.model_dump(mode="json") for e in result.evidence],
            "selected_round":result.report.selected_round,"stop_reason":result.report.stop_reason,
            "usage":stable_usage(result.report.usage)})
    # Predeclared deterministic selection before any judge dispatch: one held-out
    # task each, alternating original/revised drafts. No judge score used.
    selected=[c for c in cases if c.mapping.source_round==(int(c.mapping.task_id[1:])-11)%2]
    ordered=blinded_order(cases,seed=seed)
    worksheet_order=blinded_order(selected,seed=seed)
    worksheet=CalibrationWorksheet(seed=seed,cases=tuple(c.public for c in worksheet_order))
    write_json(out,"batch05-worksheet.json",worksheet.model_dump(mode="json"))
    (out/"batch05-human-worksheet.md").write_text(render_worksheet(worksheet))
    write_json(out,"batch05-human-labels-template.json",blank_labels(worksheet))
    write_json(out,"batch05-human-label-schema.json",HumanLabelSet.model_json_schema())
    write_jsonl(out,"batch05-cases.jsonl",[c.public.model_dump(mode="json") for c in ordered])
    mapping=[]
    for c in ordered:
        m=c.mapping.model_dump(mode="json");m.pop("writer_usage")
        mapping.append(m)
    write_jsonl(out,"batch05-blind-mapping.jsonl",mapping)
    write_jsonl(out,"batch05-writer-runs.jsonl",writer_runs)
    def execute(order):
        records=[]
        for c in order:
            g,r,_=bindings[c.public.case_id]
            before=tuple(g.ledger.entries)
            j=evaluate_case(g,r,c)
            assert j.rating.status=="ok" and j.usage.provider_attempts==0 and tuple(g.ledger.entries)==before
            records.append(j)
        return records
    primary=execute(ordered)
    chosen={c.public.case_id for c in worksheet_order}
    baseline=[r for r in primary if r.rating.case_id in chosen]
    repeat=execute(worksheet_order)
    reverse=execute(worksheet_order[::-1])
    for name,records in (("primary",primary),("repeat",repeat),("reverse",reverse)):
        write_jsonl(out,f"batch05-judge-{name}.jsonl",[stable_record(r) for r in records])
    cal=calibrate(worksheet,HumanLabelSet(labels=()),tuple(r.rating for r in baseline))
    write_json(out,"batch05-calibration.json",cal.model_dump(mode="json"))
    comparison=compare_cases(ordered,primary)
    probes=[compare_passes(baseline,repeat,kind="repeat"),compare_passes(baseline,reverse,kind="reverse_order")]
    summary={"schema_version":1,"status":"pass","provenance":"scripted_not_measured",
        "rubric_sha256":RUBRIC_SHA256,"writer_tasks":len(writer_runs),"prepared_cases":len(cases),
        "worksheet_cases":len(worksheet_order),"selection_declared_before_judge":True,"seed":seed,
        "comparison":comparison,"bias_probes":probes,
        "judge_attempts":sum(r.usage.attempts_model for r in [*primary,*repeat,*reverse]),
        "writer_attempts":sum(x["usage"]["attempts_model"] for x in writer_runs),
        "writer_search_attempts":sum(x["usage"]["attempts_search"] for x in writer_runs),
        "provider_attempts":sum(r.usage.provider_attempts for r in [*primary,*repeat,*reverse]),
        "calibration_status":cal.status,"actual_human_labels":cal.human_labels,"actual_live_cost":None,
        "elapsed_ms_omitted_for_determinism":True}
    write_json(out,"batch05-probe.json",summary)


if __name__=="__main__":main()
