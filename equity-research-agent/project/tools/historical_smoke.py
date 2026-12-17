"""Actual local fixture/SQLite/subprocess historical-tool demonstration; no model or network."""
from __future__ import annotations

from datetime import date
import json
from pathlib import Path
import sys
import tempfile

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

from historical_tools import HistoricalTools, PriceWindow, align_price_history
from provider_adapters import FixtureAdapter
from provider_cache import DiskCache
from provider_contracts import RuntimePolicy
from provider_gateway import ProviderGateway


def run():
    fixture=FixtureAdapter.from_generated()
    policy=RuntimePolicy()
    window=PriceWindow(start=date(2025,12,31),end=date(2026,11,30))
    with tempfile.TemporaryDirectory() as tmp:
        tools=HistoricalTools(ProviderGateway(policy=policy,fixture=fixture,cache=DiskCache(policy,Path(tmp))))
        financials=[tools.get_financials("DEMO-"+name) for name in ("ALPHA","GAMMA","BETA","DELTA","ECHO")]
        prices=[tools.get_price_history("DEMO-"+name,window) for name in ("ALPHA","GAMMA","DELTA","USINDEX","ECHO","EUINDEX")]
        raw=tools.get_price_history("DEMO-ALPHA",window,adjustment="unadjusted")
        repeated_fin=tools.get_financials("DEMO-ALPHA")
        repeated_price=tools.get_price_history("DEMO-ALPHA",window)
        results=[*financials,*prices,raw,repeated_fin,repeated_price]
        assert [x.status for x in financials]==["complete","complete","partial","partial","partial"]
        assert [len(x.allowed_observation_ids) for x in financials]==[25,25,24,15,25]
        assert [len(x.allowed_observation_ids) for x in prices]==[5,5,4,5,5,5]
        pairs=[align_price_history(prices[i],prices[3]) for i in range(3)]
        cross=align_price_history(prices[4],prices[3])
        euro=align_price_history(prices[4],prices[5])
        raw_pair=align_price_history(raw,prices[3])
        assert [len(p.pairs) for p in pairs]==[5,5,4]
        assert all(p.status=="comparable" for p in pairs)
        assert cross.status==raw_pair.status=="incompatible" and euro.status=="comparable"
        assert repeated_fin.audit.kind==repeated_price.audit.kind=="cache_hit"
        assert repeated_fin.allowed_observation_ids==financials[0].allowed_observation_ids
        assert repeated_price.allowed_observation_ids==prices[0].allowed_observation_ids
        attempts=[a for r in results for a in r.audit.attempts]
        assert len(attempts)==12 and all(a.kind=="fixture_fetch" and a.sdk_requests_started==0 for a in attempts)
        # Deliberately record compact source-grounded examples, not full repeated output.
        def finance_record(r):
            return dict(symbol=r.ticker.symbol,status=r.status,currency=r.reporting_currency,issues=[i.model_dump(mode="json") for i in r.issues],
                business=r.business.model_dump(mode="json") if r.business else None,
                statements=[dict(period=s.period.model_dump(mode="json"),published_at=s.published_at.isoformat(),
                    fields=[dict(metric=o.context.metric,status=o.status,quantity=o.quantity.model_dump(mode="json") if o.quantity else None,
                        observation_id=o.observation_id,payload_id=o.payload_id,source_pointer=o.source_pointer)
                        for o in s.observations]) for s in r.statements])
        def price_record(r):
            return dict(symbol=r.ticker.symbol,status=r.status,convention=r.convention,return_basis=r.return_basis,
                issues=[i.model_dump(mode="json") for i in r.issues],
                quotes=[dict(date=o.context.basis.on.isoformat(),status=o.status,value=o.quantity.model_dump(mode="json") if o.quantity else None,
                    observation_id=o.observation_id,payload_id=o.payload_id,source_pointer=o.source_pointer)
                    for o in r.observations],actions=[a.model_dump(mode="json") for a in r.actions])
        return dict(scope="Actual local fictional historical normalization; not real market data or provider measurements",
            as_of=fixture.bundle.as_of.isoformat(),requests=len(results),fixture_attempts=len(attempts),cache_hits=2,
            live_attempts=0,sdk_requests_started=0,financials=[finance_record(r) for r in financials],
            prices=[price_record(r) for r in (*prices,raw)],
            alignments=[x.model_dump(mode="json") for x in (*pairs,cross,euro,raw_pair)],
            audits=[r.audit.model_dump(mode="json") for r in results])


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
