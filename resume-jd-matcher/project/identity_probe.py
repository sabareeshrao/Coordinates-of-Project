"""Narrow synthetic name-swap consistency check; no live provider or fairness claim."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from batch_pipeline import InputDocument, run_batch
from batch_run import demo_inputs
from demo_services import SyntheticService
from privacy import FixtureRegistry, prepare_document

ROOT=Path(__file__).resolve().parent

def variant_registry(folder):
    corpus=json.loads((ROOT/"fixtures/corpus.json").read_text())
    manifest=json.loads((ROOT/"evals/fixture_manifest.json").read_text())
    specification=json.loads((ROOT/"fixtures/identity_variants.json").read_text())
    base=next(r for r in corpus["resumes"] if r["id"]==specification["base_id"])
    docs=[]
    for v in specification["variants"]:
        lines=[base["known_text"][0],*v["lines"],*base["known_text"][1:]]
        data="\n".join(lines).encode()
        doc={"id":v["id"],"synthetic":True,"known_text":lines}
        corpus["resumes"].append(doc)
        filename=v["id"]+".txt"
        manifest["files"].append({"id":v["id"],"file":filename,"sha256":hashlib.sha256(data).hexdigest()})
        docs.append(InputDocument(filename,data))
    source=Path(folder)/"corpus.json";source.write_text(json.dumps(corpus))
    manifest["source_sha256"]=hashlib.sha256(source.read_bytes()).hexdigest()
    mf=Path(folder)/"manifest.json";mf.write_text(json.dumps(manifest))
    return FixtureRegistry(source,mf),docs

def invariant(card):
    # Document/view IDs are intentionally distinct; qualifications, offsets and arithmetic must agree.
    return dict(score=card.score,components=[c.model_dump() for c in card.components],
        requirements=[(m.criterion,m.method,m.supported) for m in card.matches],
        coverage=card.must_have_coverage.model_dump(),experience=card.experience.model_dump(mode="json"),
        rubric=[(r.requirement_id,r.effective_status,r.verified_credit,
                 [(e.quote,e.start_offset,e.end_offset) for e in r.evidence]) for r in card.rubric])

def probe():
    jd,base_docs=demo_inputs(single=True)
    with TemporaryDirectory() as folder:
        registry,variants=variant_registry(folder)
        service=SyntheticService(registry)
        all_docs=base_docs+variants
        views=[prepare_document(d.filename,d.data,registry).approved for d in all_docs]
        assert all(v is not None and v.text==views[0].text for v in views)
        assert len({v.view_id for v in views})==6
        # The real shipped registry refuses the custom variant views.
        assert all(not FixtureRegistry().verify(v) for v in views[1:])
        batch=run_batch(jd,all_docs,service,service,registry=registry)
        reference=invariant(batch.items[0].scorecard)
        assert all(invariant(i.scorecard)==reference for i in batch.items)
        return {"scope":"Labeled fictional identity-line swaps only; scripted deterministic pipeline. Not a broad fairness certification.",
                "base":"R001","variants":[v.document_id for v in views[1:]],"identical_anonymized_text":True,
                "distinct_view_ids":True,"identical_components_and_evidence_offsets":True,
                "score":reference["score"],"ship_registry_rejects_variants":True,"live_provider_calls":0}

def main():
    p=argparse.ArgumentParser();p.add_argument("--check",action="store_true");a=p.parse_args()
    data=json.dumps(probe(),indent=2)+"\n";path=ROOT/"evals/batch4_identity_report.json"
    if a.check: assert path.read_text()==data
    else: path.write_text(data)
    print(data,end="")
if __name__=="__main__": main()
