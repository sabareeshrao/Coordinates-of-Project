"""Independent numeric checks, source substitution attacks and real offline replay."""
from datetime import date
from decimal import Decimal
from fractions import Fraction

import pytest
from pydantic import ValidationError

from data_contracts import (CalculatedMetric, DateWindow, MetricContext, canonical_json,
    digest_text, stable_id)
from historical_tools import PriceWindow
from numeric_calc import CalcRequest
from numeric_verify import annual_root_rounded, independently_check_metric, verify
from provider_adapters import FixtureAdapter
from provider_cache import DiskCache
from provider_contracts import ProviderFailure, RuntimePolicy
from provider_gateway import ProviderGateway
from tool_registry import RegistrySnapshot, ToolSuite, ToolRecord, graph, values_from
from tools.numeric_probe import exercise, observation, request
from test_provider_boundary import InlineRunner

LATEST=date(2025,12,31); FIRST=date(2021,12,31)
WINDOW=PriceWindow(start=LATEST,end=date(2026,11,30))

@pytest.fixture(scope="module")
def fixture():
    return FixtureAdapter.from_generated()

@pytest.fixture
def suite(tmp_path,fixture):
    policy=RuntimePolicy(backoff_seconds=0)
    return ToolSuite(ProviderGateway(policy=policy,fixture=fixture,cache=DiskCache(policy,tmp_path),runner=InlineRunner()))

@pytest.fixture(scope="module")
def complete(tmp_path_factory,fixture):
    policy=RuntimePolicy(backoff_seconds=0)
    s=ToolSuite(ProviderGateway(policy=policy,fixture=fixture,
        cache=DiskCache(policy,tmp_path_factory.mktemp("complete")),runner=InlineRunner()))
    results=exercise(s)
    snapshot=s.snapshot()
    return s,results,snapshot

@pytest.mark.parametrize("label,expected",[
    ("alpha_cagr","0.2"),("alpha_gross_margin","0.6"),("alpha_operating_margin","0.2"),
    ("alpha_net_margin","0.1"),("alpha_pe","10"),("alpha_ev_ebitda","10"),
    ("alpha_return","0.4"),("benchmark_return","0.2"),("alpha_relative","0.2"),
    ("beta_zero","0"),("beta_return","0.2"),("delta_cagr","0.06904496765"),
    ("alpha_historical_margin","0.6")])
def test_independent_expected(complete,label,expected):
    result=complete[1][label].output
    assert result.status=="available"
    assert result.calculation.quantity.amount==Decimal(expected)

def test_all_five_actual_tool_outputs_and_dag(complete):
    s,res,snapshot=complete
    assert set(r.tool for r in snapshot.tools)=={"get_financials","get_price_history","get_peers_metrics","search_news","python_calc"}
    assert res["beta_missing"].output.status=="missing"
    assert res["gamma_pe"].output.reason=="nonpositive_denominator"
    assert res["wrong_issuer"].output.reason=="context_mismatch"
    assert res["malicious"].output.status=="invalid"
    assert len(res["alpha_cagr"].output.annual_chain)==5
    assert len(res["delta_cagr"].output.annual_chain)==3
    news=[r.output for r in s.tools if r.tool=="search_news"]
    assert [len(r.articles) for r in news]==[1,0]
    result=verify(snapshot)
    assert result["live_attempts"]==result["model_calls"]==0
    assert result["calculation_uses"]>=40 and result["cache_hits"]>=4
    wire=canonical_json(snapshot.model_dump(mode="json"))
    assert canonical_json(RegistrySnapshot.model_validate_json(wire).model_dump(mode="json"))==wire

@pytest.mark.parametrize("expression",[
    "1+2","2**99999999","__import__('os')","open('/etc/passwd')","gross_margin(1,0)",
    "revenue_cagr(NaN,Infinity)","gross_margin("+"x"*5000+")","gross_margin(obs_fake,obs_fake)",
    "gross_margin(1/0,2)","gross_margin(1e300,1e-300)","gross_margin(秘密,1)","x\nprint(123)"])
def test_adversarial_expression_no_code_or_raw_leak(suite,expression):
    result=suite.python_calc(expression).output
    assert result.status=="invalid" and result.calculation is None and result.request is None
    assert expression not in result.model_dump_json()
    assert result.rejected.length==len(expression)

def test_valid_syntax_needs_explicit_scope(suite):
    a=suite.get_financials("DEMO-ALPHA")
    req=request("gross_margin",observation(a,"gross_profit",LATEST),observation(a,"revenue",LATEST),a)
    assert suite.python_calc(req.expression).output.reason=="explicit_context_required"
    assert suite.python_calc(req).output.status=="available"

def test_unknown_and_unadmitted_ids(suite):
    a=suite.get_financials("DEMO-ALPHA")
    req=request("gross_margin",observation(a,"gross_profit",LATEST),observation(a,"revenue",LATEST),a)
    # A real source ID existing elsewhere in the pinned bundle does not authorize its use.
    elsewhere=next(o for o in suite.bundle.observations if o.context.security_id!=req.context.security_id and o.context.metric=="revenue")
    altered=req.model_copy(update={"expression":f"gross_margin({observation(a,'gross_profit',LATEST).observation_id},{elsewhere.observation_id})"})
    assert suite.python_calc(altered).output.reason=="unknown_tool_or_input"
    forged=req.model_copy(update={"input_tool_ids":(a.tool_id,stable_id("tool","not called"))})
    assert suite.python_calc(forged).output.reason=="unknown_tool_or_input"
    assert verify(suite.snapshot())["tool_records"]==3

def test_equal_value_wrong_ticker_or_period(suite):
    alpha=suite.get_peers_metrics(("DEMO-ALPHA","DEMO-USONE"))
    target,peer=alpha.output.target,alpha.output.peers[0]
    a=next(m.calculation for m in target.measures if m.metric=="pe")
    b=next(m.calculation for m in peer.measures if m.metric=="pe")
    assert a.quantity.amount==b.quantity.amount and a.calculation_id!=b.calculation_id
    # Equal expected multiple from peer cannot become target result.
    req=request("pe",observation(alpha,"market_cap",security_id=peer.ticker.security_id),
        observation(alpha,"net_income",security_id=peer.ticker.security_id),alpha,security_id=target.ticker.security_id)
    assert suite.python_calc(req).output.reason=="context_mismatch"
    h=suite.get_financials("DEMO-ALPHA")
    wrong=request("gross_margin",observation(h,"gross_profit",FIRST),observation(h,"revenue",LATEST),h)
    assert suite.python_calc(wrong).output.reason=="incompatible_input_basis"

def test_currency_adjustment_and_alignment_rejections(suite):
    a=suite.get_price_history("DEMO-ALPHA",WINDOW)
    e=suite.get_price_history("DEMO-ECHO",WINDOW)
    b=suite.get_price_history("DEMO-USINDEX",WINDOW)
    raw=suite.get_price_history("DEMO-ALPHA",WINDOW,adjustment="unadjusted")
    cross=suite.create_alignment(e.tool_id,b.tool_id)
    raw_alignment=suite.create_alignment(raw.tool_id,b.tool_id)
    assert cross.result.status==raw_alignment.result.status=="incompatible"
    aligned=suite.create_alignment(a.tool_id,b.tool_id)
    days=aligned.result.pairs; basis=DateWindow(start=days[0].on,end=days[-1].on)
    req=request("price_return",observation(a,"adjusted_close",basis.start),
        observation(a,"adjusted_close",basis.end),a,basis=basis,alignment=aligned.alignment_id)
    assert suite.python_calc(req.model_copy(update={"alignment_id":None})).output.reason=="alignment_required"
    assert suite.python_calc(req.model_copy(update={"alignment_id":cross.alignment_id})).output.reason=="incompatible_alignment"
    assert suite.python_calc(req.model_copy(update={"alignment_id":raw_alignment.alignment_id})).output.reason=="incompatible_alignment"
    mid=days[1].on
    wrong=request("price_return",observation(a,"adjusted_close",mid),observation(a,"adjusted_close",basis.end),
        a,basis=basis,alignment=aligned.alignment_id)
    assert suite.python_calc(wrong).output.reason=="wrong_alignment_inputs"

def test_stale_peer_and_short_financial_history(suite):
    e=suite.get_peers_metrics(("DEMO-ECHO","DEMO-EUONE"))
    key=e.output.target.ticker.security_id
    req=request("pe",observation(e,"market_cap",security_id=key),observation(e,"net_income",security_id=key),e)
    assert suite.python_calc(req).output.status=="stale"
    d=suite.get_financials("DEMO-DELTA")
    assert len(d.output.statements)==3
    with pytest.raises(ValueError): observation(d,"revenue",FIRST)

def test_cache_fetch_vs_reuses_and_clear(tmp_path,fixture):
    policy=RuntimePolicy(backoff_seconds=0)
    cache=DiskCache(policy,tmp_path)
    s=ToolSuite(ProviderGateway(policy=policy,fixture=fixture,cache=cache,runner=InlineRunner()))
    a=s.get_financials("DEMO-ALPHA")
    b=s.get_financials("DEMO-ALPHA")
    cache.clear()
    c=s.get_financials("DEMO-ALPHA")
    assert [r.output.audit.kind for r in (a,b,c)]==["fixture_fetch","cache_hit","fixture_fetch"]
    assert a.output.audit.source_retrieved_at==b.output.audit.source_retrieved_at==c.output.audit.source_retrieved_at
    assert a.output.audit.capture_id==b.output.audit.capture_id==c.output.audit.capture_id
    assert len({r.tool_id for r in (a,b,c)})==3 and values_from(a.output)==values_from(b.output)==values_from(c.output)
    assert verify(s.snapshot())["cache_hits"]==1

def test_rate_limit_failure_has_dag_no_numeric(tmp_path,fixture):
    policy=RuntimePolicy(backoff_seconds=0,max_attempts=2)
    runner=InlineRunner([ProviderFailure("rate_limit"),ProviderFailure("rate_limit")])
    s=ToolSuite(ProviderGateway(policy=policy,fixture=fixture,cache=DiskCache(policy,tmp_path),runner=runner))
    failed=s.get_financials("DEMO-ALPHA")
    assert failed.output.audit.status=="rate_limit" and len(failed.output.audit.attempts)==2
    assert not values_from(failed.output)
    assert s.search_news("DEMO-BETA").output.status=="no_results"
    check=verify(s.snapshot())
    assert check["fixture_attempts"]==3 and check["numeric_source_uses"]==0 and check["nodes"]>0

def test_explicit_live_registry_denied(tmp_path):
    policy=RuntimePolicy(mode="live")
    with pytest.raises(ValueError,match="offline-only"):
        ToolSuite(ProviderGateway(policy=policy,cache=DiskCache(policy,tmp_path)))

def test_orphan_and_cycle_rejected(complete):
    snap=complete[2]
    wire=snap.model_dump(mode="json")
    a,b,_=snap.edges[0]
    for edge in ((a,stable_id("obs","orphan"),"forged"),(b,a,"reverse_cycle")):
        mutated=dict(wire,edges=sorted([*wire["edges"],list(edge)]))
        with pytest.raises(ValidationError): RegistrySnapshot.model_validate_json(canonical_json(mutated))
    # Graph may be acyclic but incomplete; verifier reconstructs all relationships.
    incomplete=RegistrySnapshot.model_validate_json(canonical_json(dict(wire,edges=wire["edges"][1:])))
    with pytest.raises(ValueError,match="Graph inventory"): verify(incomplete)

def forged_number(calc,amount):
    fields=calc.model_dump(mode="json",exclude={"calculation_id","content_sha256"})
    fields["quantity"]["amount"]=amount
    fingerprint=digest_text(canonical_json(fields))
    return CalculatedMetric.model_validate_json(canonical_json(dict(fields,content_sha256=fingerprint,
        calculation_id=stable_id("calc",fingerprint))))

def test_rehashed_forged_number_and_checker_independence(complete):
    suite,results,snap=complete
    record=results["alpha_gross_margin"]
    calc=record.output.calculation
    fake=forged_number(calc,"0.61")
    r=record.output.request
    source=next(t for t in snap.tools if t.tool_id==r.input_tool_ids[0])
    inputs=[values_from(source.output)[ref.record_id] for ref in calc.inputs]
    raw={o.observation_id:Fraction(str(o.quantity.amount))*10**6 for o in inputs}
    with pytest.raises(ValueError,match="Independent arithmetic mismatch"):
        independently_check_metric(fake,inputs,raw,{s.security_id:s for s in suite.bundle.securities})
    # Even a recomputed tool content ID and a fresh graph cannot authorize an incorrect result.
    replacement=ToolRecord.create(record.ordinal,snap.dataset_sha256,record.tool,(),record.output.model_copy(update={"calculation":fake}))
    tools=tuple(replacement if t==record else t for t in snap.tools)
    nodes,edges=graph(suite.bundle,tools,snap.alignments)
    altered=RegistrySnapshot(dataset_sha256=snap.dataset_sha256,tools=tools,alignments=snap.alignments,nodes=nodes,edges=edges)
    with pytest.raises(ValueError,match="differs from replay"): verify(altered)

def test_wrong_tool_binding_rehashed(complete):
    suite,res,snap=complete
    record=res["alpha_gross_margin"]
    req=record.output.request
    other=next(t for t in snap.tools if t.tool=="get_financials" and t.output.ticker.symbol=="DEMO-BETA")
    fake=record.output.model_copy(update={"request":req.model_copy(update={"input_tool_ids":(other.tool_id,other.tool_id)})})
    replacement=ToolRecord.create(record.ordinal,snap.dataset_sha256,record.tool,(),fake)
    tools=tuple(replacement if t==record else t for t in snap.tools)
    nodes,edges=graph(suite.bundle,tools,snap.alignments)
    altered=RegistrySnapshot(dataset_sha256=snap.dataset_sha256,tools=tools,alignments=snap.alignments,nodes=nodes,edges=edges)
    with pytest.raises(ValueError,match="differs from replay"): verify(altered)

@pytest.mark.parametrize("ratio,years,expected",[(Fraction(20736,10000),4,Fraction(1,5)),
    (Fraction(1,4),2,Fraction(-1,2)),(Fraction(1),4,Fraction(0)),(Fraction(2),1,Fraction(1))])
def test_independent_no_float_roots(ratio,years,expected):
    assert annual_root_rounded(ratio,years)==expected

def test_misdated_cache_use_rejected(tmp_path,fixture):
    from datetime import timedelta
    policy=RuntimePolicy(backoff_seconds=0)
    s=ToolSuite(ProviderGateway(policy=policy,fixture=fixture,cache=DiskCache(policy,tmp_path),runner=InlineRunner()))
    a=s.get_financials("DEMO-ALPHA")
    b=s.get_financials("DEMO-ALPHA")
    # The original retrieval is unchanged, but claim the cache was accessed after the invocation ended.
    audit=b.output.audit.model_copy(update={"cache_accessed_at":b.output.audit.ended_at+timedelta(days=1)})
    transport=b.transports[0].model_copy(update={"audit":audit})
    new=ToolRecord.create(b.ordinal,s.dataset_sha256,b.tool,(transport,),b.output.model_copy(update={"audit":audit}))
    nodes,edges=graph(s.bundle,(a,new),())
    forged=RegistrySnapshot(dataset_sha256=s.dataset_sha256,tools=(a,new),alignments=(),nodes=nodes,edges=edges)
    with pytest.raises(ValueError,match="Misdated cache-use provenance"): verify(forged)
