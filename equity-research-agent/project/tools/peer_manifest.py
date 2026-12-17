"""Reproduce the authored peer-selection manifest against pinned fictional-v1."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from data_contracts import canonical_json, digest_text
from fixtures.generate_fixtures import PRIMARY, ISSUERS
from peer_tools import MANIFEST_PATH, PeerSelectionManifest
from provider_adapters import FixtureAdapter


def build(bundle):
    securities={s.symbol:s for s in bundle.securities}
    business={b.security_id:b.business_id for b in bundle.businesses}
    selections=[]
    for name in PRIMARY:
        target=securities["DEMO-"+name]
        chosen=("USONE","USTWO","USTHREE") if target.reporting_currency=="USD" else ("EUONE","EUTWO","EUTHREE")
        for candidate in chosen:
            peer=securities["DEMO-"+candidate]
            selections.append(dict(target_symbol=target.symbol,peer_symbol=peer.symbol,
                comparison_group=target.comparison_group,reporting_currency=target.reporting_currency,
                fiscal_end_month=ISSUERS[name][1],target_business_id=business[target.security_id],
                peer_business_id=business[peer.security_id],rationale="author_selected_same_fictional_software_group",
                limitations=["no_independent_sector_taxonomy","different_issuer_scale","unknown_capital_structure"]))
    manifest=dict(version="fictional-peer-selection-v1",
        fixture_bundle_sha256=digest_text(canonical_json(bundle.model_dump(mode="json"))+"\n"),
        as_of=bundle.as_of.isoformat(),selections=selections)
    return PeerSelectionManifest.model_validate_json(canonical_json(manifest)).verify(bundle)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true",help="Maintainer-only regenerate after reviewed fixture/policy change")
    args=parser.parse_args()
    bundle=FixtureAdapter.from_generated().bundle
    manifest=build(bundle)
    body=json.dumps(manifest.model_dump(mode="json"),indent=2)+"\n"
    if args.write: MANIFEST_PATH.write_text(body,encoding="utf-8")
    elif MANIFEST_PATH.read_text(encoding="utf-8")!=body: raise SystemExit("Peer-selection manifest drift")
    print(f"Verified {len(manifest.selections)} reviewed fictional pairs; {digest_text(body)}")


if __name__=="__main__":
    main()
