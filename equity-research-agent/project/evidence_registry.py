"""Run-local verified evidence uses; source prose never enters the model context."""
from __future__ import annotations

from datetime import date, timedelta
from typing import Literal

from data_contracts import (ApprovedEvidence, BusinessEvidence, CalculatedMetric, NewsEvidence,
    Observation, basis_end, canonical_json, stable_id)
from historical_tools import PriceWindow
from numeric_verify import verify
from planner import validate_manifest, review_date
from tool_registry import ToolRecord, values_from


def price_window(manifest):
    end=manifest.as_of.date()
    return PriceWindow(start=date(end.year-1,12,31),end=end)


class EvidenceRegistry:
    """One trusted, initially empty ToolSuite per run. No global fixture lookup by a model."""
    def __init__(self, manifest, suite):
        self.manifest=validate_manifest(manifest,suite.bundle)
        if suite.tools or suite.alignments:
            raise ValueError("Run must begin with its own empty tool ledger")
        self.suite=suite
        self.securities={s.security_id:s for s in suite.bundle.securities}
        self.approved={e.record_id:e for e in suite.bundle.evidence}
        self.records={}
        self.uses={}
        self.receipts={}
        self.call_count=0
        self.poisoned=False
        self.planned=None
        self.model_budget=None

    def check_scope(self, record, tool, authorized_ids, expected_calc=None):
        """Exact normalized provider request scope, distinct from numerical proof."""
        m=self.manifest; end=m.as_of.date()
        if tool=="python_calc":
            if record.requests or record.output.request!=expected_calc:
                raise ValueError("Calculation request mismatch")
        else:
            op={"get_financials":"financials","get_peers_metrics":"financials",
                "get_price_history":"prices","search_news":"news"}[tool]
            if len(record.requests)!=len(authorized_ids):
                raise ValueError("Source request count mismatch")
            for req,sid in zip(record.requests,authorized_ids,strict=True):
                sec=self.securities[sid]
                start=(date(end.year-5,1,1) if op=="financials" else
                    price_window(m).start if op=="prices" else end-timedelta(days=29))
                currency=sec.reporting_currency if op=="financials" else sec.trading_currency
                if (req.provider,req.operation,req.symbol,req.exchange,req.currency,req.as_of,
                    req.start,req.end,req.cadence,req.adjustment,req.max_results)!=(
                    "fixture",op,sec.symbol,sec.exchange,currency,m.as_of,start,end,
                    {"financials":"annual","prices":"1d","news":"news"}[op],
                    "split_adjusted" if op=="prices" else "not_applicable",10):
                    raise ValueError("Source request outside approved run/period/currency")

    def admit(self, record, tool, authorized_ids, expected_calc=None):
        """Validate exact actual ledger entry, source request scope, pinned replay and approved records."""
        if (not isinstance(record,ToolRecord) or len(self.suite.tools)!=len(self.records)+1 or
            self.suite.tools[-1]!=record or record.tool!=tool or record.tool_id in self.records):
            raise ValueError("Not a new actual tool ledger record")
        self.check_scope(record,tool,authorized_ids,expected_calc)
        # Independently replay entire admitted ledger including new record. No network/model calls.
        verify(self.suite.snapshot())
        uses={}
        m=self.manifest
        allowed={m.target_id,*m.peer_ids,m.benchmark_id}
        for key,obj in values_from(record.output).items():
            if isinstance(obj,ApprovedEvidence):
                continue
            context=getattr(obj,"context",None)
            security_id=context.security_id if context else obj.security_id
            if security_id not in allowed:
                raise ValueError("Record security outside run")
            if context and basis_end(context.basis)>m.as_of.date():
                raise ValueError("Record after research cutoff")
            if isinstance(obj,(Observation,CalculatedMetric)) and obj.status!="available":
                continue
            evidence=self.approved.get(key)
            if isinstance(obj,CalculatedMetric):
                evidence=ApprovedEvidence(evidence_id=stable_id("ev","calculation",key,None),
                    kind="calculation",record_id=key)
            if evidence is None:
                continue
            uses[key]=(obj,evidence)
        self.records[record.tool_id]=record
        self.uses[record.tool_id]=uses
        return tuple(e.evidence_id for _,e in uses.values())

    def prerequisites(self, step):
        result=[]
        for rid in step.prerequisite_result_ids:
            receipt=self.receipts.get(rid)
            if receipt is None or receipt.result.status!="completed" or receipt.result.run_id!=self.manifest.run_id:
                raise ValueError("Required completed same-run step result unavailable")
            result.extend(receipt.verified_tool_ids)
        return tuple(dict.fromkeys(result))

    def context(self, step, prior_ids, current_ids, byte_limit=13500):
        """Prior producer IDs are trusted only from completed named prerequisites.
        Include selected exact record/producer pairs, not entire source output/transcript.
        """
        records=[]; visible=set()
        key=step.step_key
        for tid in dict.fromkeys((*prior_ids,*current_ids)):
            for rid,(obj,e) in self.uses[tid].items():
                item={"producer_id":tid,"record_id":rid,"evidence_id":e.evidence_id}
                if isinstance(obj,(Observation,CalculatedMetric)):
                    if key=="business_overview" or key=="recent_news_catalysts":
                        continue
                    if key=="historical_revenue" and obj.context.metric not in ("revenue","revenue_cagr"):
                        continue
                    if (key=="margins" or review_date(key)) and obj.context.metric not in ("gross_profit","operating_income","net_income","revenue","gross_margin","operating_margin","net_margin"):
                        continue
                    if review_date(key) and getattr(obj.context.basis,"end",None)!=review_date(key):
                        continue
                    item.update(kind=e.kind,security_id=obj.context.security_id,metric=obj.context.metric,
                        basis=obj.context.basis.model_dump(mode="json"),quantity=obj.quantity.model_dump(mode="json"))
                elif isinstance(obj,NewsEvidence):
                    item.update(kind="news",security_id=obj.security_id,date=obj.published_at.date().isoformat())
                elif isinstance(obj,BusinessEvidence):
                    if key in ("margins","historical_revenue","price_vs_benchmark"):
                        continue
                    item.update(kind="business",security_id=obj.security_id,date=obj.available_at.date().isoformat())
                else:
                    continue  # corporate actions retained in source ledger; not executable operands
                records.append(item)
        # Latest fiscal observations first, then stable identities. Revenue/price endpoints fit in normal fixtures.
        records.sort(key=lambda i:(i.get("basis",{}).get("end",i.get("basis",{}).get("on","")),i["record_id"]), reverse=True)
        selected=[]; remaining=byte_limit-2
        for item in records:
            cost=len(canonical_json(item).encode())+1
            if cost<=remaining:
                selected.append(item); remaining-=cost
                visible.add((item["producer_id"],item["record_id"]))
        return {"observations":selected,"omitted":len(records)-len(selected)},visible

    def admitted_bundle(self):
        """Validated local view for a later state adapter; never sent whole to the model."""
        if self.poisoned:
            raise ValueError("Quarantined registry")
        from data_contracts import DataBundle
        from data_contracts import CorporateAction
        groups={k:{} for k in ("observations","calculations","businesses","news","actions","evidence")}
        provenance_ids=set()
        for values in self.uses.values():
            for rid,(obj,e) in values.items():
                key={Observation:"observations",CalculatedMetric:"calculations",
                    BusinessEvidence:"businesses",NewsEvidence:"news",CorporateAction:"actions"}[type(obj)]
                groups[key][rid]=obj.model_dump(mode="json")
                groups["evidence"][e.evidence_id]=e.model_dump(mode="json")
                if hasattr(obj,"provenance_id"):
                    provenance_ids.add(obj.provenance_id)
        data=self.suite.bundle
        provenance=[p for p in data.provenance if p.provenance_id in provenance_ids]
        payload_ids={p.payload_id for p in provenance}
        source_ids={p.source_id for p in provenance}
        fields=dict(schema_version=data.schema_version,mode=data.mode,as_of=data.as_of.isoformat(),
            securities=[s.model_dump(mode="json") for s in data.securities if s.security_id in
                {self.manifest.target_id,*self.manifest.peer_ids,self.manifest.benchmark_id}],
            sources=[s.model_dump(mode="json") for s in data.sources if s.source_id in source_ids],
            payloads=[p.model_dump(mode="json") for p in data.payloads if p.payload_id in payload_ids],
            provenance=[p.model_dump(mode="json") for p in provenance],
            **{k:list(v.values()) for k,v in groups.items()})
        return DataBundle.model_validate_json(canonical_json(fields))
