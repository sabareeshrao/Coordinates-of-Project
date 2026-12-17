"""Exercise all five real offline tools, persist and independently replay typed artifacts."""
from __future__ import annotations
import argparse
from datetime import date
from pathlib import Path
import sys
import tempfile

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from data_contracts import DateWindow, MetricContext, Observation, canonical_json, parse_canonical_json
from historical_tools import PriceWindow
from numeric_calc import CalcRequest
from numeric_verify import verify
from provider_adapters import FixtureAdapter
from provider_cache import DiskCache
from provider_contracts import RuntimePolicy
from provider_gateway import ProviderGateway
from tool_registry import RegistrySnapshot, ToolSuite, values_from


def observation(record,metric,day=None,security_id=None):
    matches=[o for o in values_from(record.output).values() if isinstance(o,Observation) and o.context.metric==metric
             and (security_id is None or o.context.security_id==security_id) and
             (day is None or getattr(o.context.basis,"end",getattr(o.context.basis,"on",None))==day)]
    if len(matches)!=1: raise ValueError("Select one exact observation")
    return matches[0]

def request(metric,a,b,left,right=None,*,basis=None,alignment=None,security_id=None):
    right=right or left
    left_id=getattr(a,"observation_id",getattr(a,"calculation_id",None))
    right_id=getattr(b,"observation_id",getattr(b,"calculation_id",None))
    return CalcRequest(expression=f"{metric}({left_id},{right_id})",
        context=MetricContext(security_id=security_id or a.context.security_id,metric=metric,
            basis=basis or a.context.basis,adjustment=a.context.adjustment),
        input_tool_ids=(left.tool_id,right.tool_id),alignment_id=alignment)

def exercise(suite):
    year=date(2025,12,31); start=date(2021,12,31)
    window=PriceWindow(start=year,end=date(2026,11,30))
    a=suite.get_financials("DEMO-ALPHA")
    b=suite.get_financials("DEMO-BETA")
    d=suite.get_financials("DEMO-DELTA")
    prices=suite.get_price_history("DEMO-ALPHA",window)
    bprices=suite.get_price_history("DEMO-BETA",window)
    bench=suite.get_price_history("DEMO-USINDEX",window)
    peers=suite.get_peers_metrics(("DEMO-ALPHA","DEMO-USONE","DEMO-USTWO","DEMO-USTHREE"))
    gpeers=suite.get_peers_metrics(("DEMO-GAMMA","DEMO-USONE"))
    suite.search_news("DEMO-ALPHA")
    suite.search_news("DEMO-BETA")
    suite.get_financials("DEMO-ALPHA") # actual cache hit
    suite.get_price_history("DEMO-ALPHA",window)
    results={}
    def calc(label,req):
        result=suite.python_calc(req)
        results[label]=result
        return result
    target_id=a.output.ticker.security_id
    for metric,numerator in (("gross_margin","gross_profit"),("operating_margin","operating_income"),("net_margin","net_income")):
        calc("alpha_"+metric,request(metric,observation(a,numerator,year),observation(a,"revenue",year),a))
    for metric,numerator,denom in (("pe","market_cap","net_income"),("ev_ebitda","enterprise_value","ebitda")):
        calc("alpha_"+metric,request(metric,observation(peers,numerator,security_id=target_id),
            observation(peers,denom,security_id=target_id),peers))
    calc("alpha_historical_margin",request("gross_margin",observation(a,"gross_profit",start),observation(a,"revenue",start),a))
    calc("alpha_cagr",request("revenue_cagr",observation(a,"revenue",start),observation(a,"revenue",year),a,
        basis=DateWindow(start=start,end=year)))
    calc("delta_cagr",request("revenue_cagr",observation(d,"revenue",date(2023,12,31)),observation(d,"revenue",year),d,
        basis=DateWindow(start=date(2023,12,31),end=year)))
    calc("beta_zero",request("operating_margin",observation(b,"operating_income",year),observation(b,"revenue",year),b))
    calc("beta_missing",request("net_margin",observation(b,"net_income",date(2023,12,31)),
        observation(b,"revenue",date(2023,12,31)),b))
    gamma_id=gpeers.output.target.ticker.security_id
    calc("gamma_pe",request("pe",observation(gpeers,"market_cap",security_id=gamma_id),
        observation(gpeers,"net_income",security_id=gamma_id),gpeers))
    alignment=suite.create_alignment(prices.tool_id,bench.tool_id)
    dates=alignment.result.pairs
    basis=DateWindow(start=dates[0].on,end=dates[-1].on)
    ar=calc("alpha_return",request("price_return",observation(prices,"adjusted_close",basis.start),
        observation(prices,"adjusted_close",basis.end),prices,basis=basis,alignment=alignment.alignment_id))
    br=calc("benchmark_return",request("benchmark_return",observation(bench,"adjusted_close",basis.start),
        observation(bench,"adjusted_close",basis.end),bench,basis=basis,alignment=alignment.alignment_id))
    calc("alpha_relative",request("relative_return",ar.output.calculation,br.output.calculation,ar,br,
        basis=basis,alignment=alignment.alignment_id))
    balign=suite.create_alignment(bprices.tool_id,bench.tool_id)
    if balign.result.status=="comparable":
        days=balign.result.pairs
        bb=DateWindow(start=days[0].on,end=days[-1].on)
        calc("beta_return",request("price_return",observation(bprices,"adjusted_close",bb.start),
            observation(bprices,"adjusted_close",bb.end),bprices,basis=bb,alignment=balign.alignment_id))
    calc("wrong_issuer",request("gross_margin",observation(a,"gross_profit",year),observation(b,"revenue",year),a,b))
    calc("malicious","__import__('os').system('id')")
    return results

def run():
    fixture=FixtureAdapter.from_generated()
    policy=RuntimePolicy()
    with tempfile.TemporaryDirectory() as tmp:
        suite=ToolSuite(ProviderGateway(policy=policy,cache=DiskCache(policy,Path(tmp)),fixture=fixture))
        results=exercise(suite)
        snapshot=suite.snapshot()
        checks=verify(snapshot)
        return dict(scope="Actually executed fictional fixtures; no live source or model calls",
            checks=checks,examples={label:dict(tool_id=r.tool_id,status=r.output.status,reason=r.output.reason,
                quantity=r.output.calculation.quantity.model_dump(mode="json") if r.output.calculation else None)
                for label,r in results.items()},snapshot=snapshot.model_dump(mode="json"))

def replay(path):
    text=path.read_text(encoding="utf-8")
    artifact=parse_canonical_json(text.rstrip("\n"))
    require_text=canonical_json(artifact)+"\n"
    if text!=require_text: raise ValueError("Artifact is not canonical")
    snapshot=RegistrySnapshot.model_validate_json(canonical_json(artifact["snapshot"]))
    if canonical_json(snapshot.model_dump(mode="json"))!=canonical_json(artifact["snapshot"]):
        raise ValueError("Snapshot round trip mismatch")
    checks=verify(snapshot)
    if checks!=artifact["checks"]: raise ValueError("Verification metrics differ")
    by_tool={r.tool_id:r for r in snapshot.tools}
    for example in artifact["examples"].values():
        out=by_tool[example["tool_id"]].output
        if (out.status,out.reason,out.calculation.quantity.model_dump(mode="json") if out.calculation else None)!=(
            example["status"],example["reason"],example["quantity"]):
            raise ValueError("Example output differs from ledger")
    return checks

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path)
    parser.add_argument("--verify",type=Path)
    args=parser.parse_args()
    if bool(args.output)==bool(args.verify): parser.error("Specify exactly one of --output or --verify")
    if args.verify:
        print(canonical_json(replay(args.verify)))
    else:
        result=run()
        args.output.write_text(canonical_json(result)+"\n",encoding="utf-8")
        print(canonical_json({"checks":result["checks"],"examples":result["examples"]}))
