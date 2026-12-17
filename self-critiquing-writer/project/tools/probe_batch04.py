"""Actual ten-task acquisition and frozen held-out retrieval; no quality claims."""
from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from technical_writer.memory import run_memory_offline
from technical_writer.memory_store import JsonLessonStore,MemoryConfig
from technical_writer.registry import load_pinned_registry


def deny_network(event,args):
    if event in {"socket.connect","socket.connect_ex","socket.getaddrinfo","socket.gethostbyname","socket.gethostbyname_ex"}:
        raise RuntimeError("Batch 04 probe forbids network")


def row(task,r):
    return {"task_id":task.id,"split":task.split,"before":r.snapshot_digest,"after":r.after_digest,
        "status":r.learning_status,"retrieved":[{"memory_id":h.memory_id,"lesson_id":h.lesson.id,
            "family":h.lesson.family,"scope":h.scope,"score":h.score,"support":h.lesson.support_count,
            "source_task_ids":list(h.lesson.source_task_ids)} for h in r.retrieved],
        "injected_lesson_ids":[l.id for l in r.graph.injected_lessons],
        "extracted_candidates":len(r.extraction.candidates) if r.extraction else 0,
        "rejected_candidates":r.extraction.rejected if r.extraction else 0,
        "updates":[u.model_dump(mode="json") for u in r.updates],
        "draft_fingerprints":[d.fingerprint for d in r.graph.report.drafts],
        "critic_scores_scripted":[str(c.overall) for c in r.graph.report.critiques],
        "model_attempts":r.usage.attempts_model,"search_attempts":r.usage.attempts_search,
        "embedding_attempts":r.usage.attempts_embedding,"provider_attempts":r.usage.provider_attempts,
        "units":r.usage.scripted.model_dump(mode="json"),"configured_live_cost_microusd":None}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--results-dir",type=Path,default=ROOT/"results")
    out=p.parse_args().results_dir;out.mkdir(parents=True,exist_ok=True)
    sys.addaudithook(deny_network)
    config=MemoryConfig(namespace="batch04")
    tasks=load_pinned_registry()
    acquisition=[];held_out=[];traces=[]
    with tempfile.TemporaryDirectory(prefix="day06-memory-probe-") as directory:
        for task in list(tasks.values())[:10]:
            # Reopen the persisted namespace for every task.
            store=JsonLessonStore(directory,config)
            r=run_memory_offline(task.id,store=store,enabled=True,learn=True,fixture_review=True)
            item=row(task,r)
            item["stored_lessons"]=len(store.inspect().lessons)
            acquisition.append(item)
            assert r.extraction is not None and r.learning_status=="stored_or_review_pending"
            traces.append({"task_id":task.id,"drafts":[d.model_dump(mode="json") for d in r.graph.report.drafts],
                "critiques":[c.model_dump(mode="json") for c in r.graph.report.critiques],
                "extraction":r.extraction.model_dump(mode="json"),
                "retrieved":item["retrieved"],"injected_lesson_ids":item["injected_lesson_ids"],
                "updates":item["updates"],"usage":[e.model_dump(mode="json",exclude={"elapsed_ms"}) for e in r.usage.entries]})
        store=JsonLessonStore(directory,config)
        frozen=store.freeze()
        frozen_path=store.directory/"snapshots"/(frozen.fingerprint+".json")
        (out/"batch04-frozen.json").write_bytes(frozen_path.read_bytes())
        original=store.path.read_bytes()
        for task in list(tasks.values())[10:]:
            reopened=JsonLessonStore(directory,config)
            snapshot=reopened.read_frozen(frozen.fingerprint)
            r=run_memory_offline(task.id,store=reopened,enabled=True,frozen=snapshot)
            assert r.learning_status=="read_only" and reopened.path.read_bytes()==original
            held_out.append(row(task,r))
        # OFF bypasses the nonempty store completely.
        off=run_memory_offline("T11",store=store,enabled=False)
        assert off.usage.attempts_embedding==0 and not off.retrieved and store.path.read_bytes()==original
    (out/"batch04-learning.jsonl").write_text("".join(json.dumps(t,sort_keys=True,separators=(",",":"),ensure_ascii=False)+"\n" for t in traces))
    summary={"schema_version":1,"status":"pass","provenance":"scripted_not_measured",
        "scope":"actual graph acquisition (10 tasks), frozen held-out retrieval (10 tasks), memory-off isolation (one task)",
        "frozen_digest":frozen.fingerprint,"review_policy":"authored_fixture_policy_not_human_evaluation",
        "stored_lessons":len(frozen.lessons),"family_lessons":sum(l.scope=="family" for l in frozen.lessons),
        "global_lessons":sum(l.scope=="global" for l in frozen.lessons),
        "acquisition":acquisition,"held_out":held_out,"memory_off":row(tasks["T11"],off),
        "totals":{key:sum(r[key] for r in acquisition+held_out) for key in ("model_attempts","search_attempts","embedding_attempts","provider_attempts")},
        "actual_provider_cost":None,"human_calibration":"Pending",
        "elapsed_ms_omitted_from_deterministic_learning_trace":True}
    (out/"batch04-probe.json").write_text(json.dumps(summary,indent=2)+"\n")


if __name__=="__main__":main()
