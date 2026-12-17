"""Reproducible offline-only smoke, no-request preflight and fixed cache maintenance."""
from __future__ import annotations

import argparse
from datetime import date
import importlib.metadata
import json
import os
from pathlib import Path
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))

from provider_adapters import FixtureAdapter
from provider_cache import DiskCache
from provider_contracts import ProviderRequest, RuntimePolicy, VERSIONS, load_local_grants, now_utc
from provider_gateway import ProviderGateway


def offline_smoke():
    policy=RuntimePolicy()
    fixture=FixtureAdapter.from_generated()
    with tempfile.TemporaryDirectory() as directory:
        gateway=ProviderGateway(policy=policy,cache=DiskCache(policy,Path(directory)),fixture=fixture)
        base=dict(provider="fixture",symbol="DEMO-ALPHA",exchange="DEMO-US",currency="USD",
                  as_of=fixture.bundle.as_of,end=date(2026,11,30))
        financial=ProviderRequest(**base,operation="financials",start=date(2021,1,1),cadence="annual",adjustment="not_applicable")
        prices=ProviderRequest(**base,operation="prices",start=date(2025,12,31),cadence="1d",adjustment="split_adjusted")
        news=ProviderRequest(**base,operation="news",start=date(2026,1,1),cadence="news",adjustment="not_applicable")
        unsupported=ProviderRequest(**dict(base,symbol="DEMO-UNKNOWN"),operation="prices",start=date(2025,12,31),cadence="1d",adjustment="split_adjusted")
        blocked=ProviderRequest(provider="yfinance",operation="prices",symbol="ACME",exchange="XNAS",currency="USD",
            as_of=fixture.bundle.as_of,start=date(2025,12,31),end=date(2026,11,30),cadence="1d",adjustment="split_adjusted")
        results=[gateway.execute(r) for r in (financial,financial,prices,news,unsupported,blocked)]
        assert [r.audit.status for r in results]==["received","received","received","received","unsupported","live_disabled"]
        assert results[0].capture==results[1].capture and results[1].audit.kind=="cache_hit"
        assert sum(len(r.audit.attempts) for r in results)==4
        assert all(a.sdk_requests_started==0 for r in results for a in r.audit.attempts)
        return dict(scope="Actual offline fictional fixture transport, NOT market/provider performance",
                    requests=len(results),fixture_attempts=4,cache_hits=1,live_attempts=0,sdk_requests_started=0,
                    audits=[r.audit.model_dump(mode="json") for r in results])


def preflight():
    policy=RuntimePolicy.from_config()
    # Avoid reading any credential values into output or obtaining actual data.
    try:
        grants=load_local_grants() if policy.mode=="live" and policy.live_authorized else ()
        active=sum(g.reviewed_at<=now_utc()<g.expires_at for g in grants)
        state="valid_local_attestations" if grants else "no_loaded_grants"
    except ValueError:
        active=0
        state="invalid_local_grant_file"
    versions={package:importlib.metadata.version(distribution) for package,distribution in
              (("yfinance","yfinance"),("tavily","tavily-python"))}
    return dict(mode=policy.mode,explicit_live_flag=policy.live_authorized,
                tavily_credential_present=bool(os.getenv("TAVILY_API_KEY","").strip()),
                local_attestation_state=state,active_attestations=active,installed_versions=versions,
                sdk_versions_match=all(versions[k]==VERSIONS[k] for k in versions),
                live_smoke="Pending; no provider request made. Independent actual source rights and explicit authorization required.")


def main():
    parser=argparse.ArgumentParser()
    choices=parser.add_mutually_exclusive_group()
    choices.add_argument("--preflight",action="store_true")
    choices.add_argument("--clear-cache",action="store_true")
    choices.add_argument("--purge-expired",action="store_true")
    args=parser.parse_args()
    if args.preflight:
        result=preflight()
    elif args.clear_cache or args.purge_expired:
        cache=DiskCache(RuntimePolicy.from_config())
        result={"removed_records":cache.clear() if args.clear_cache else cache.purge_expired()}
    else:
        result=offline_smoke()
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()
