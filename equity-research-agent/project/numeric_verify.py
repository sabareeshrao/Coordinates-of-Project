"""Independent arithmetic (Fraction/integer root) and pinned source/ledger verification."""
from __future__ import annotations

from fractions import Fraction
from datetime import timedelta

from data_contracts import (CalculatedMetric, Observation, CorporateAction,
    canonical_json, digest_text, raw_at, check_calculation_context, basis_end)
from historical_tools import FinancialHistory, PriceHistory, normalize_financials, normalize_prices
from news_tools import NewsResult, normalize_news
from numeric_calc import CalcResult, evaluate
from peer_tools import PeerReport, normalize_peer, compare_peer, load_peer_manifest, MANIFEST_PATH
from provider_adapters import FixtureAdapter
from tool_registry import (RegistrySnapshot, AlignmentRecord, graph, bundle_hash, pinned_bundle_hash, values_from)

# Deliberately independent from the Decimal arithmetic and production rounding.
SCALES={"one":1,"thousand":1000,"million":10**6,"billion":10**9}
PRECISION=10**12
def require(ok,message):
    if not ok: raise ValueError(message)

def rational(raw,scale):
    return Fraction(str(raw))*SCALES[scale]

def annual_root_rounded(ratio,years):
    """Exact integer comparison with midpoint; ties round to even."""
    require(ratio>0 and 1<=years<=4,"Invalid independent annual interval")
    threshold=ratio.numerator*PRECISION**years
    divisor=ratio.denominator
    lo,hi=0,max(PRECISION,(ratio.numerator*PRECISION+divisor-1)//divisor)+1
    while hi-lo>1:
        mid=(hi+lo)//2
        if mid**years*divisor<=threshold: lo=mid
        else: hi=mid
    midpoint=(2*lo+1)**years*divisor
    rhs=ratio.numerator*(2*PRECISION)**years
    if rhs>midpoint or rhs==midpoint and lo%2: lo+=1
    return Fraction(lo-PRECISION,PRECISION)

def independently_check_metric(calc,inputs,raw_values,securities,chain=()):
    require(calc.status=="available" and len(inputs)==2,"Unavailable result cannot assert numeric value")
    a,b=inputs
    check_calculation_context(calc,inputs,securities)
    def value(o):
        key=o.observation_id if isinstance(o,Observation) else o.calculation_id
        require(key in raw_values,"Independent numeric input not admitted")
        return raw_values[key]
    x,y=value(a),value(b)
    if calc.operation in ("margin","valuation"):
        require(y>0 and (calc.operation!="valuation" or x>0),"Invalid ratio denominator")
        expected=Fraction(round(x/y*PRECISION),PRECISION)
    elif calc.operation=="cagr":
        require(x>0 and y>0 and 2<=len(chain)<=5,"Invalid CAGR inputs")
        require(all(q.context.basis.start==p.context.basis.end+timedelta(days=1) and
            q.context.basis.fiscal_year==p.context.basis.fiscal_year+1 for p,q in zip(chain,chain[1:])),
            "Independent fiscal chain gap")
        require(chain[0]==a and chain[-1]==b and all(o.context.security_id==calc.context.security_id and
            o.context.metric=="revenue" and o.context.basis.frequency=="annual" and
            o.quantity.currency==a.quantity.currency and o.observation_id in raw_values for o in chain),
            "Independent chain identity mismatch")
        expected=annual_root_rounded(y/x,len(chain)-1)
    elif calc.operation=="return":
        require(x>0 and y>0 and calc.context.adjustment=="split_adjusted","Invalid price inputs")
        expected=Fraction(round((y/x-1)*PRECISION),PRECISION)
    elif calc.operation=="relative":
        expected=Fraction(round((x-y)*PRECISION),PRECISION)
    else: raise ValueError("Unknown calculation")
    require(calc.quantity.scale=="one" and calc.quantity.currency is None and
            calc.quantity.unit==("multiple" if calc.operation=="valuation" else "ratio"),
            "Independent result unit or scale mismatch")
    require(rational(calc.quantity.amount,calc.quantity.scale)==expected,
            "Independent arithmetic mismatch")
    return expected

def verify(snapshot,fixture=None):
    """Re-read pinned raw fixture; verify stored outputs, every accepted input and canonical DAG.

    Transport event chronology is verified structurally, not attested by an external provider.
    No model or provider requests occur during verification.
    """
    snapshot=RegistrySnapshot.model_validate_json(canonical_json(snapshot.model_dump(mode="json")))
    fixture=fixture or FixtureAdapter.from_generated()
    bundle=fixture.bundle
    require(snapshot.dataset_sha256==bundle_hash(bundle)==pinned_bundle_hash(),"Pinned fixture mismatch")
    originals={}
    for attr,key in (("observations","observation_id"),("actions","action_id"),("news","news_id"),
                     ("businesses","business_id"),("evidence","evidence_id")):
        originals.update({getattr(o,key):o for o in getattr(bundle,attr)})
    payloads={p.payload_id:p for p in bundle.payloads}
    provenance={p.provenance_id:p for p in bundle.provenance}
    securities={s.security_id:s for s in bundle.securities}
    approved={e.record_id for e in bundle.evidence}
    manifest=load_peer_manifest(bundle)
    selections={(s.target_symbol,s.peer_symbol):s for s in manifest.selections}
    manifest_hash=digest_text(MANIFEST_PATH.read_text(encoding="utf-8"))
    by_tool={r.tool_id:r for r in snapshot.tools}
    alignments={}
    for a in snapshot.alignments:
        require(a.target_tool_id in by_tool and a.benchmark_tool_id in by_tool,"Orphan alignment")
        require(a==AlignmentRecord.create(by_tool[a.target_tool_id],by_tool[a.benchmark_tool_id]),"Altered alignment")
        alignments[a.alignment_id]=a
    seen={}; seen_calls=set(); raw_values={}; numeric_uses=0; calculation_uses=0
    for r in snapshot.tools:
        out=r.output
        for t in r.transports:
            audit=t.audit
            require(audit.call_id not in seen_calls and audit.request.as_of==bundle.as_of,"Duplicate invocation or cutoff mismatch")
            seen_calls.add(audit.call_id)
            require(audit.cache_accessed_at is None or audit.started_at<=audit.cache_accessed_at<=audit.ended_at,
                    "Misdated cache-use provenance")
            require(all(a.sdk_requests_started in (None,0) for a in audit.attempts),"Fictional trace asserts HTTP")
            if t.capture:
                c=t.capture
                c.check_for(audit.request,audit.ended_at,2_000_000,None)
                require(c.original_payload_id in payloads,"Unknown original artifact")
                p=payloads[c.original_payload_id]
                require(p.source_id==c.source.source_id and p.content_sha256==c.original_content_sha256 and
                        p.retrieved_at==c.retrieved_at,"Capture source artifact mismatch")
        if isinstance(out,FinancialHistory):
            expected=normalize_financials(r.transports[0],out.ticker,bundle)
        elif isinstance(out,PriceHistory):
            expected=normalize_prices(r.transports[0],out.ticker,bundle)
        elif isinstance(out,NewsResult):
            expected=normalize_news(r.transports[0],out.ticker,bundle)
        elif isinstance(out,PeerReport):
            target,*peers=[normalize_peer(t,i.ticker,bundle) for t,i in zip(r.transports,(out.target,*out.peers),strict=True)]
            expected=PeerReport(target=target,peers=tuple(peers),manifest_sha256=manifest_hash,
                comparisons=tuple(compare_peer(target,p,selections.get((target.ticker.symbol,p.ticker.symbol))) for p in peers))
        elif isinstance(out,CalcResult):
            earlier={k:a for k,a in alignments.items() if a.target_tool_id in seen and a.benchmark_tool_id in seen}
            if out.request:
                expected=evaluate(out.request,seen,earlier,bundle,values_from)
            else:
                # Rejected raw inputs are deliberately not retained. Validate the
                # sanitized denial contract, not unverifiable original text.
                require(out.status=="invalid" and out.reason in ("invalid_expression","explicit_context_required") and
                        out.rejected.length>=0,"Invalid rejection record")
                expected=out
        require(expected==out,"Tool result differs from replay of admitted source/arguments")
        values=values_from(out)
        for key,obj in values.items():
            if isinstance(obj,CalculatedMetric): continue
            require(originals.get(key)==obj,"Record is not the exact pinned source identity")
            if isinstance(obj,(Observation,CorporateAction)) and obj.quantity is not None:
                require(key in approved,"Numeric observation is not approved")
                prov=provenance[obj.provenance_id]
                payload=payloads[prov.payload_id]
                scalar=raw_at(payload,obj.source_pointer)
                require(rational(scalar,obj.quantity.scale)==rational(obj.quantity.amount,obj.quantity.scale),
                        "Raw amount/scale differs")
                require(prov.source_retrieved_at==payload.retrieved_at,"Original retrieval mismatch")
                if isinstance(obj,Observation):
                    require(obj.status=="available" and obj.available_at<=bundle.as_of and basis_end(obj.context.basis)<=bundle.as_of.date(),
                            "Numeric value not available at cutoff")
                raw_values[key]=rational(scalar,obj.quantity.scale)
                numeric_uses+=1
        for key,calc in values.items():
            if not isinstance(calc,CalculatedMetric): continue
            if isinstance(out,CalcResult):
                req=out.request
                require(req is not None and all(t in seen for t in req.input_tool_ids),"Unresolved earlier producer")
                inputs=[values_from(seen[t].output)[ref.record_id] for t,ref in zip(req.input_tool_ids,calc.inputs,strict=True)]
                chain=tuple(values_from(seen[req.input_tool_ids[0]].output)[i] for i in out.annual_chain)
                if req.alignment_id:
                    aligned=alignments[req.alignment_id]
                    require(aligned.target_tool_id in seen and aligned.benchmark_tool_id in seen,"Future alignment producer")
                    pairs=aligned.result.pairs
                    require(aligned.result.status=="comparable" and
                            (calc.context.basis.start,calc.context.basis.end)==(pairs[0].on,pairs[-1].on),
                            "Independent return window mismatch")
                    if calc.operation=="return":
                        field="target_observation_id" if calc.context.metric=="price_return" else "benchmark_observation_id"
                        require(tuple(ref.record_id for ref in calc.inputs)==(getattr(pairs[0],field),getattr(pairs[-1],field)),
                                "Independent aligned input identity mismatch")
            else:
                inputs=[values[ref.record_id] for ref in calc.inputs]; chain=()
            require(all((o.observation_id if isinstance(o,Observation) else o.calculation_id)==ref.record_id and
                        ref.kind==("observation" if isinstance(o,Observation) else "calculation")
                        for o,ref in zip(inputs,calc.inputs,strict=True)),"Wrong input identity/kind")
            raw_values[key]=independently_check_metric(calc,inputs,raw_values,securities,chain)
            calculation_uses+=1
        seen[r.tool_id]=r
    nodes,edges=graph(bundle,snapshot.tools,snapshot.alignments)
    require((nodes,edges)==(snapshot.nodes,snapshot.edges),"Graph inventory differs from exact lineage")
    return dict(tool_records=len(snapshot.tools),transport_records=len(seen_calls),
        numeric_source_uses=numeric_uses,calculation_uses=calculation_uses,
        unique_numeric_records=len(raw_values),nodes=len(nodes),edges=len(edges),
        alignments=len(alignments),cache_hits=sum(t.audit.kind=="cache_hit" for r in snapshot.tools for t in r.transports),
        fixture_attempts=sum(len(t.audit.attempts) for r in snapshot.tools for t in r.transports),
        live_attempts=0,model_calls=0)
