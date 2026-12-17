"""Independent fixture benchmark checks, not the application's calculation engine."""
from decimal import Decimal, localcontext
import json
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from generate_fixtures import HERE, build
from tempfile import TemporaryDirectory


def check(directory: Path) -> dict:
    data = json.loads((directory/"bundle.json").read_text())
    expected = json.loads((HERE/"expected_results.json").read_text())["expected"]
    securities={s["symbol"]:s for s in data["securities"]}
    records=data["observations"]

    def obs(symbol, metric, end):
        key=securities["DEMO-"+symbol]["security_id"]
        matches=[r for r in records if r["context"]["security_id"]==key and r["context"]["metric"]==metric and
                 r["context"]["basis"].get("on",r["context"]["basis"].get("end"))==end]
        assert len(matches)==1,(symbol,metric,end)
        record=matches[0]
        return Decimal(record["quantity"]["amount"]) if record["status"]=="available" else None

    def divide(a,b):
        return None if a is None or b is None or b<=0 else a/b

    def financial(symbol, metric, year=2025):
        return obs(symbol,metric,f"{year}-12-31")

    def price_return(symbol):
        beginning=obs(symbol,"adjusted_close","2025-12-31")
        ending=obs(symbol,"adjusted_close","2026-11-30")
        return ending/beginning-1

    with localcontext() as ctx:
        ctx.prec=40
        al_rev=financial("ALPHA","revenue")
        al_return=price_return("ALPHA")
        benchmark_return=price_return("USINDEX")
        actions={a["kind"]:Decimal(a["quantity"]["amount"]) for a in data["actions"]}
        delta_id=securities["DEMO-DELTA"]["security_id"]
        beta_id=securities["DEMO-BETA"]["security_id"]
        echo=securities["DEMO-ECHO"]
        actual={
            "alpha_revenue_cagr_2021_2025":(al_rev/financial("ALPHA","revenue",2021))**(Decimal(1)/4)-1,
            "alpha_gross_margin_2025":divide(financial("ALPHA","gross_profit"),al_rev),
            "alpha_operating_margin_2025":divide(financial("ALPHA","operating_income"),al_rev),
            "alpha_net_margin_2025":divide(financial("ALPHA","net_income"),al_rev),
            "alpha_pe":divide(obs("ALPHA","market_cap","2026-11-30"),financial("ALPHA","net_income")),
            "alpha_ev_ebitda":divide(obs("ALPHA","enterprise_value","2026-11-30"),financial("ALPHA","ebitda")),
            "alpha_split_adjusted_price_return":al_return,
            "us_benchmark_split_adjusted_price_return":benchmark_return,
            "alpha_relative_return_percentage_points":(al_return-benchmark_return)*100,
            "beta_operating_margin_2025":divide(financial("BETA","operating_income"),financial("BETA","revenue")),
            "beta_net_margin_2023":divide(financial("BETA","net_income",2023),financial("BETA","revenue",2023)),
            "gamma_pe":divide(obs("GAMMA","market_cap","2026-11-30"),financial("GAMMA","net_income")),
            "gamma_ev_ebitda":divide(obs("GAMMA","enterprise_value","2026-11-30"),financial("GAMMA","ebitda")),
            "delta_fiscal_periods":len({r["context"]["basis"]["end"] for r in records if r["context"]["security_id"]==delta_id and r["context"]["basis"]["kind"]=="fiscal"}),
            "beta_news_count":sum(n["security_id"]==beta_id for n in data["news"]),
            "echo_currency":echo["reporting_currency"],
            "echo_fiscal_end":max(r["context"]["basis"]["end"] for r in records if r["context"]["security_id"]==echo["security_id"] and r["context"]["basis"]["kind"]=="fiscal"),
            "echo_us_benchmark_comparable":echo["trading_currency"]==securities["DEMO-USINDEX"]["trading_currency"],
            "alpha_split_ratio":actions["split"],
            "alpha_dividend_per_share":actions["dividend"],
        }
    assert actual.keys()==expected.keys()
    for key,val in actual.items():
        wanted=expected[key]
        if isinstance(val,Decimal):
            assert val==Decimal(wanted),(key,val,wanted)
        else:
            assert type(val)==type(wanted) and val==wanted,(key,val,wanted)
    return actual


if __name__=="__main__":
    with TemporaryDirectory() as directory:
        build(Path(directory))
        print(f"Independent expected-answer checks: {len(check(Path(directory)))} passed")
