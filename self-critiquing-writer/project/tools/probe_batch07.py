"""Provider-disabled real UI worker run, memory lifecycle and export evidence."""
import argparse
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/"src")]
from technical_writer.contracts import digest
from technical_writer.lesson_schema import Review
from technical_writer.registry import load_pinned_registry
from ui.runtime import WorkspaceSpec,WorkspaceJob,local_store,export_json,export_markdown

def blocked(event,args):
    if event in ("socket.connect","socket.getaddrinfo"):
        raise AssertionError("Batch 07 probe must not use external network")

sys.addaudithook(blocked)
TASKS=load_pinned_registry()

def run(root,tid="T01",**options):
    t=TASKS[tid]
    spec=WorkspaceSpec(task_id=tid,audience=t.audience,requirements=t.must_cover,**options)
    job=WorkspaceJob(spec,root).start()
    assert job.done.wait(30) and job.error is None and job.result is not None
    return job.result

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--results-dir",type=Path,default=ROOT/"results")
    out=parser.parse_args().results_dir;out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory() as root:
        r=run(root);g=r.run.graph
        (out/"batch07-offline-export.json").write_bytes(export_json(r))
        (out/"batch07-selected.md").write_bytes(export_markdown(r))
        assert not (Path(root)/"memory").exists()
        learned=run(root,memory_mode="learn")
        store=local_store(root,"writer-local");pending=store.inspect()
        assert pending.lessons and learned.run.extraction
        store.review(pending.lessons[0].id,Review(status="approved",reviewer="operator",
            reason="Reviewed for general writing guidance."),expected_digest=pending.fingerprint,scope="global")
        frozen=store.freeze()
        held=run(root,"T11",memory_mode="frozen",snapshot=frozen.fingerprint)
        assert store.inspect().fingerprint==frozen.fingerprint
        store.reset(namespace="writer-local",expected_digest=frozen.fingerprint)
        probe={"schema_version":1,"provenance":"scripted_not_measured","task":g.report.task_id,
               "drafts":len(g.report.drafts),"selected_round":g.report.selected_round,"stop":g.report.stop_reason,
               "draft_digests":[d.fingerprint for d in g.report.drafts],
               "nodes":[n.model_dump(mode="json") for n in g.nodes],
               "critic_scores":[str(c.overall) for c in g.report.critiques],
               "judge_scores":[str(j.record.rating.assessment.scores.overall) for j in r.judged],
               "writer_model_attempts":r.run.usage.attempts_model,"writer_search_attempts":r.run.usage.attempts_search,
               "provider_attempts":sum(x.run.usage.provider_attempts for x in (r,learned,held)),
               "memory":{"pending":len(pending.lessons),"approved":sum(l.review.status=="approved" for l in frozen.lessons),
                         "snapshot":frozen.fingerprint,"heldout_snapshot":held.run.snapshot_digest,
                         "heldout_retrieved":len(held.run.retrieved),"heldout_updates":len(held.run.updates),
                         "after_reset_active":len(store.inspect().lessons),
                         "frozen_preserved":store.read_frozen(frozen.fingerprint).fingerprint==frozen.fingerprint}}
        (out/"batch07-probe.json").write_text(json.dumps(probe,indent=2,sort_keys=True)+"\n")
        print(json.dumps(probe,indent=2,sort_keys=True))

if __name__=="__main__":main()
