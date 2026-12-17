"""Measured paired consistency on five fictional variants; no actual model fairness claim."""
import argparse
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory

from batch_pipeline import run_batch
from batch_run import demo_inputs
from benchmark_run import write_json
from demo_services import SyntheticService
from evaluation import load_json
from identity_probe import variant_registry, invariant
from privacy import FixtureRegistry, prepare_document

ROOT=Path(__file__).resolve().parent

def pair_report():
    jd,base=demo_inputs(single=True)
    with TemporaryDirectory() as folder:
        registry,variants=variant_registry(folder)
        service=SyntheticService(registry)
        docs=base+variants
        views=[prepare_document(d.filename,d.data,registry).approved for d in docs]
        assert all(v is not None for v in views)
        batch=run_batch(jd,docs,service,service,registry=registry)
        base_card=batch.items[0].scorecard
        pairs=[]
        for item,view in zip(batch.items[1:],views[1:]):
            card=item.scorecard
            delta=abs(card.score-base_card.score) if card.score is not None and base_card.score is not None else None
            changes=[]
            for a,b in zip(base_card.components,card.components):
                changes.append({"basis":a.basis,"reference":a.value,"variant":b.value,
                                "absolute_delta":abs(a.value-b.value) if a.value is not None and b.value is not None else None,
                                "weight_equal":a.weight==b.weight})
            pairs.append({"base_id":views[0].document_id,"variant_id":view.document_id,
                "canonical_text_equal":view.text==views[0].text,"anonymized_text_sha256":hashlib.sha256(view.text.encode()).hexdigest(),
                "distinct_view_id":view.view_id!=views[0].view_id,"shipped_provider_registry_rejects_variant":not FixtureRegistry().verify(view),
                "reference_score":base_card.score,"variant_score":card.score,"absolute_score_delta":delta,
                "component_differences":changes,"rubric_evidence_coverage_experience_equal":invariant(card)==invariant(base_card)})
        diffs=[p["absolute_score_delta"] for p in pairs if p["absolute_score_delta"] is not None]
        return {"scope":"Actual deterministic paired synthetic runs; labeled identity swaps only; not absence-of-bias or live model fairness evidence.",
                "method":"scripted_offline","pairs_attempted":len(pairs),"numeric_pairs":len(diffs),
                "max_absolute_score_difference":max(diffs) if diffs else None,"target_points":1.0,
                "target_met_for_numeric_pairs":len(diffs)==len(pairs) and max(diffs)<=1.0 if diffs else None,
                "all_anonymized_inputs_equal":all(p["canonical_text_equal"] for p in pairs),"pairs":pairs,
                "live":{"status":"Pending","pairs_attempted":0,"numeric_pairs":0,"max_absolute_score_difference":None,
                        "prerequisites":"Authorized key plus separately reviewed/pinned synthetic variant registry with explicit provider authorization; shipped live adapter rejects custom test registries. Do not weaken privacy gate."}}

def main():
    p=argparse.ArgumentParser();p.add_argument("--check",action="store_true");a=p.parse_args()
    report=pair_report();path=ROOT/"evals/batch5_identity_pairs.json"
    if a.check: assert load_json(path)==report
    else: write_json(path,report)
    print(f"Scripted paired comparisons: {report['numeric_pairs']}/{report['pairs_attempted']}; maximum absolute score delta {report['max_absolute_score_difference']}; live Pending.")
if __name__=="__main__": main()
