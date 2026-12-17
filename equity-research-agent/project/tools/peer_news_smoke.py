"""Actual offline peer/news invocation and exact source provenance; no real provider calls."""
from __future__ import annotations
import json
from pathlib import Path
import sys
import tempfile

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from provider_adapters import FixtureAdapter
from provider_cache import DiskCache
from provider_contracts import RuntimePolicy
from provider_gateway import ProviderGateway
from peer_tools import PeerTools
from news_tools import NewsTools, qualitative_evidence


def run():
    fixture=FixtureAdapter.from_generated()
    policy=RuntimePolicy()
    with tempfile.TemporaryDirectory() as tmp:
        gateway=ProviderGateway(policy=policy,cache=DiskCache(policy,Path(tmp)),fixture=fixture)
        peer_tool=PeerTools(gateway)
        news_tool=NewsTools(gateway)
        us=("DEMO-USONE","DEMO-USTWO","DEMO-USTHREE")
        eu=("DEMO-EUONE","DEMO-EUTWO","DEMO-EUTHREE")
        groups=[("DEMO-"+name,*(eu if name=="ECHO" else us)) for name in ("ALPHA","BETA","GAMMA","DELTA","ECHO")]
        reports=[peer_tool.get_peers_metrics(group) for group in groups]
        cross=peer_tool.get_peers_metrics(("DEMO-ECHO","DEMO-USONE"))
        repeat=peer_tool.get_peers_metrics(groups[0])
        assert [r.comparable_count for r in reports]==[15,15,9,15,0]
        assert cross.comparable_count==0 and repeat.target.measures==reports[0].target.measures
        assert all(x.audit.kind=="cache_hit" for x in (repeat.target,*repeat.peers))
        recent=[news_tool.search_news("DEMO-"+name) for name in ("ALPHA","BETA","GAMMA","DELTA","ECHO")]
        again=news_tool.search_news("DEMO-ALPHA")
        short=news_tool.search_news("DEMO-ALPHA",days=7)
        assert [len(r.articles) for r in recent]==[1,0,1,0,1]
        assert again.audit.kind=="cache_hit" and again.articles==recent[0].articles
        assert short.status=="no_results"
        alpha=reports[0].target
        approval=next(e for e in fixture.bundle.evidence if e.record_id==alpha.business.business_id)
        summary=qualitative_evidence(fixture.bundle,security_id=alpha.ticker.security_id,
            topic="business_summary",evidence_ids=[approval.evidence_id],status="source_reported")
        all_reports=[*reports,cross,repeat]
        audits=[issuer.audit for rep in all_reports for issuer in (rep.target,*rep.peers)]+[
            r.audit for r in (*recent,again,short)]
        attempts=[a for audit in audits for a in audit.attempts]
        assert all(a.kind=="fixture_fetch" and a.sdk_requests_started==0 for a in attempts)
        # Compact unique issuer records plus all actual invocation audits; repeated
        # original observation/calculation/source IDs are referenced rather than copied.
        issuers={}
        for rep in all_reports:
            for issuer in (rep.target,*rep.peers):
                if issuer.ticker.symbol in issuers: continue
                issuers[issuer.ticker.symbol]=dict(security_id=issuer.ticker.security_id,
                    fiscal_period=issuer.latest_period.model_dump(mode="json") if issuer.latest_period else None,
                    reporting_currency=issuer.reporting_currency,
                    business_id=issuer.business.business_id if issuer.business else None,
                    issues=[x.model_dump(mode="json") for x in issuer.issues],
                    observations=[dict(observation_id=o.observation_id,metric=o.context.metric,
                        basis=o.context.basis.model_dump(mode="json"),source_id=o.source_id,
                        payload_id=o.payload_id,provenance_id=o.provenance_id,source_pointer=o.source_pointer,
                        status=o.status,quantity=o.quantity.model_dump(mode="json") if o.quantity else None)
                        for o in issuer.observations],
                    measures=[m.model_dump(mode="json") for m in issuer.measures])
        return dict(scope="Actual local fictional peer/news tools; not real market, model or provider metrics",
            as_of=fixture.bundle.as_of.isoformat(),requests=len(audits),fixture_attempts=len(attempts),
            cache_hits=sum(a.kind=="cache_hit" for a in audits),live_attempts=0,sdk_requests_started=0,
            peer_selection_manifest_sha256=reports[0].manifest_sha256,issuers=issuers,
            peer_reports=[dict(target=rep.target.ticker.symbol,peers=[p.ticker.symbol for p in rep.peers],
                status=rep.status,comparable_pairs=rep.comparable_count,
                comparisons=[c.model_dump(mode="json") for c in rep.comparisons]) for rep in (*reports,cross)],
            recent_news=[r.model_dump(mode="json",exclude={"audit"})|{"call_id":r.audit.call_id} for r in (*recent,short)],
            qualitative_business=summary.model_dump(mode="json"),
            audits=[a.model_dump(mode="json") for a in audits])


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
