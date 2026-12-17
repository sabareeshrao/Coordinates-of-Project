"""Generate only authored fictional responses. No network, random seed or clock."""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import date, datetime, timedelta
from decimal import Decimal
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from data_contracts import DataBundle, MetricContext, Quantity, canonical_json, digest_text, stable_id

HERE = Path(__file__).parent
AS_OF = "2026-11-30T23:59:59Z"
CAPTURED = "2026-12-01T12:00:00Z"
# Authored values, not actual securities. Alpha's growth is exactly 20% each year.
ISSUERS = {
    "ALPHA": ("USD", 12, ["100", "120", "144", "172.8", "207.36"]),
    "BETA": ("USD", 12, ["80", "95", "100", "105", "110"]),
    "GAMMA": ("USD", 12, ["120", "110", "100", "90", "85"]),
    "DELTA": ("USD", 12, ["70", "75", "80"]),
    "ECHO": ("EUR", 6, ["60", "66", "72", "78", "84"]),
    "USONE": ("USD", 12, ["90", "100", "110", "120", "130"]),
    "USTWO": ("USD", 12, ["40", "50", "60", "70", "80"]),
    "USTHREE": ("USD", 12, ["50", "55", "60", "65", "70"]),
    "EUONE": ("EUR", 6, ["45", "50", "55", "60", "65"]),
    "EUTWO": ("EUR", 6, ["85", "90", "95", "100", "105"]),
    "EUTHREE": ("EUR", 6, ["30", "32", "34", "36", "38"]),
}
PRIMARY = ("ALPHA", "BETA", "GAMMA", "DELTA", "ECHO")
DATES = ("2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30", "2026-11-30")
FIN_METRICS = ("revenue", "gross_profit", "operating_income", "net_income", "ebitda")


def iso(ts):
    return datetime.fromisoformat(ts).isoformat()


def decimal_text(n):
    text = format(Decimal(n), "f")
    return text.rstrip("0").rstrip(".") if "." in text else text


def quantity(n, unit, currency=None, scale="one"):
    return Quantity(amount=Decimal(n), unit=unit, currency=currency, scale=scale).model_dump(mode="json")


def write_json(path, obj):
    path.write_text(canonical_json(obj) + "\n", encoding="utf-8")


def build(destination: Path):
    destination.mkdir(parents=True, exist_ok=True)
    bundle = dict(schema_version="1.0", mode="fictional", as_of=AS_OF, securities=[], sources=[],
                  payloads=[], provenance=[], observations=[], actions=[], news=[], businesses=[], calculations=[], evidence=[])
    security_ids = {}

    def security(name, currency, kind):
        exchange = "DEMO-US" if currency == "USD" else "DEMO-EU"
        sid = stable_id("sec", "fictional", exchange, "DEMO-" + name)
        security_ids[name] = sid
        bundle["securities"].append(dict(security_id=sid, mode="fictional", kind=kind, symbol="DEMO-" + name,
            exchange=exchange, display_name="Fictional " + name.title(), trading_currency=currency,
            reporting_currency=currency if kind == "issuer" else None, comparison_group="fictional-software-" + currency))
        return sid

    def capture(name, category, response, status="received", reason=None, captured=CAPTURED):
        locator = f"fixture://v1/DEMO-{name}/{category}"
        sid = stable_id("src", "fictional", "fixture", locator)
        bundle["sources"].append(dict(source_id=sid, mode="fictional", provider="fixture", locator=locator,
            rights="fictional_authored", attribution="Authored fictional benchmark v1; not market data."))
        fmt = "json" if status == "received" else "text" if status == "malformed" else None
        body = canonical_json(response) if status == "received" else response
        sha = digest_text(body) if body is not None else None
        pid = stable_id("raw", sid, status, fmt, sha, reason, iso(captured) if status == "failed" else None)
        bundle["payloads"].append(dict(payload_id=pid, source_id=sid, retrieved_at=captured, status=status,
                                      body_format=fmt, body=body, content_sha256=sha, reason=reason))
        prov = stable_id("prov", sid, pid, "fixture_authored", None, iso(captured))
        bundle["provenance"].append(dict(provenance_id=prov, source_id=sid, payload_id=pid,
                                    origin="fixture_authored", call_id=None, recorded_at=captured, source_retrieved_at=captured))
        return sid, pid, prov

    def approve(kind, record_id, excerpt=None):
        bundle["evidence"].append(dict(evidence_id=stable_id("ev", kind, record_id, excerpt), kind=kind,
                                       record_id=record_id, excerpt=excerpt))

    def observation(name, metric, basis, refs, available, pointer, value, unit, currency, scale="one",
                    adjustment="not_applicable", status="available", reason=None):
        src, payload, prov = refs
        context = MetricContext.model_validate_json(canonical_json(dict(security_id=security_ids[name], metric=metric,
                         basis=basis, adjustment=adjustment))).model_dump(mode="json")
        data = dict(context=context, source_id=src, payload_id=payload, available_at=available, source_pointer=pointer,
                    status=status, quantity=quantity(value,unit,currency,scale) if value is not None else None, reason=reason)
        fp = digest_text(canonical_json(data))
        oid = stable_id("obs", fp)
        bundle["observations"].append(dict(observation_id=oid, content_sha256=fp, provenance_id=prov, **data))
        if status == "available":
            approve("observation", oid)

    def financials(name, currency, month, revenues):
        periods = []
        for year, revenue in zip(range(2026-len(revenues), 2026), revenues, strict=True):
            end = date(year, month, 30 if month == 6 else 31)
            start = date(year-1,7,1) if month == 6 else date(year,1,1)
            r = Decimal(revenue)
            values = dict(revenue=revenue, gross_profit=decimal_text(r*Decimal(".6")), operating_income=decimal_text(r*Decimal(".2")),
                          net_income=decimal_text(r*Decimal(".1")), ebitda=decimal_text(r*Decimal(".25")))
            if name == "BETA" and year == 2023:
                values["net_income"] = None
            if name == "BETA" and year == 2025:
                values["operating_income"] = "0"
            if name == "GAMMA" and year == 2025:
                values.update(net_income="-5", ebitda="-2")
            if name == "EUTHREE" and year == 2025:
                values["ebitda"] = None
            periods.append(dict(start=start.isoformat(), end=end.isoformat(),
                filed_at=(end+timedelta(days=60)).isoformat()+"T15:00:00Z", values=values))
        latest = Decimal(revenues[-1])
        valuation = dict(market_cap=decimal_text(latest), enterprise_value=decimal_text(latest*Decimal("2.5")))
        description=f"Fictional {name.title()} operates an imaginary business-to-business software service."
        business_available=periods[-1]["filed_at"]
        refs = capture(name,"financials",dict(periods=periods, valuation=valuation, valuation_date=DATES[-1],
                                             business=dict(description=description,available_at=business_available)))
        bid=stable_id("business",security_ids[name],description,iso(business_available))
        bundle["businesses"].append(dict(business_id=bid,security_id=security_ids[name],description=description,
            available_at=business_available,provenance_id=refs[2],source_pointer="/business/description"))
        approve("business",bid)
        for i, p in enumerate(periods):
            basis = dict(kind="fiscal", frequency="annual", fiscal_year=int(p["end"][:4]), start=p["start"], end=p["end"])
            for metric in FIN_METRICS:
                value = p["values"][metric]
                observation(name, metric, basis, refs, p["filed_at"], f"/periods/{i}/values/{metric}",
                            value, "money",currency,"million",status="available" if value is not None else "missing",
                            reason=None if value is not None else "Fictional field explicitly absent.")
        for metric, value in valuation.items():
            observation(name,metric,dict(kind="point",on=DATES[-1]),refs,DATES[-1]+"T20:00:00Z",
                        f"/valuation/{metric}",value,"money",currency,"million")

    def prices(name,currency):
        adjusted = ["50","55","55","60","70"] if name=="ALPHA" else ["100","105","110","115","120"]
        close = ["100","110","55","60","70"] if name=="ALPHA" else adjusted
        rows = [dict(date=d,close=x, adjusted_close=y) for d,x,y in zip(DATES,close,adjusted,strict=True)]
        if name=="DELTA":
            rows[2]["close"] = rows[2]["adjusted_close"] = None
        actions=[]
        if name=="ALPHA":
            actions=[dict(kind="split", effective_on="2026-06-15", announced_at="2026-06-01T12:00:00Z", amount="2"),
                     dict(kind="dividend",effective_on="2026-09-15",announced_at="2026-09-01T12:00:00Z",amount="0.5")]
        refs=capture(name,"prices",dict(prices=rows, adjustment="split_adjusted",actions=actions))
        for i,row in enumerate(rows):
            for metric,adjustment in (("close","unadjusted"),("adjusted_close","split_adjusted")):
                value=row[metric]
                observation(name,metric,dict(kind="point",on=row["date"]),refs,row["date"]+"T20:00:00Z",
                    f"/prices/{i}/{metric}",value,"money_per_share",currency,adjustment=adjustment,
                    status="available" if value is not None else "missing",reason=None if value is not None else "Missing fictional quote.")
        for i,a in enumerate(actions):
            q=quantity(a["amount"],"ratio" if a["kind"]=="split" else "money_per_share",
                       None if a["kind"]=="split" else currency)
            pointer=f"/actions/{i}/amount"
            aid=stable_id("act",security_ids[name],a["kind"],a["effective_on"],iso(a["announced_at"]),q)
            bundle["actions"].append(dict(action_id=aid,security_id=security_ids[name],kind=a["kind"],
                effective_on=a["effective_on"],announced_at=a["announced_at"],quantity=q,provenance_id=refs[2],source_pointer=pointer))
            approve("corporate_action",aid)

    def news(name):
        articles=[] if name in ("BETA","DELTA") else [dict(publisher="Fictional Desk",title=f"Fictional {name.title()} historical operations update",
            excerpt=f"Fictional {name.title()} described historical software operations in its demonstration update.",
            locator=f"fixture://v1/DEMO-{name}/article-1",published_at="2026-11-15T16:00:00Z")]
        refs=capture(name,"news",dict(articles=articles))
        for i,a in enumerate(articles):
            nid=stable_id("news",security_ids[name],a["publisher"],a["locator"],iso(a["published_at"]),a["title"],a["excerpt"])
            bundle["news"].append(dict(news_id=nid,security_id=security_ids[name],provenance_id=refs[2],
                                       excerpt_pointer=f"/articles/{i}/excerpt",**a))
            approve("news",nid,a["excerpt"])

    for name,(currency,month,revenues) in ISSUERS.items():
        security(name,currency,"issuer")
        financials(name,currency,month,revenues)
        prices(name,currency)
        news(name)
    for name,currency in (("USINDEX","USD"),("EUINDEX","EUR")):
        security(name,currency,"benchmark")
        prices(name,currency)
    # Explicit failed, stale, unsupported and unverified observations retain no numeric value.
    cases = [
        ("malformed", "malformed", "{broken fictional JSON", "failed", "Malformed fictional provider response."),
        ("failed", "failed", None, "failed", "Fictional transport failure."),
        ("stale", "received", {"close":"42"}, "stale", "Fictional quote exceeds freshness policy."),
        ("unsupported", "received", {"close":None}, "unsupported", "Fictional provider does not support this metric."),
        ("unverified", "received", {"close":"999","available":"unknown"}, "unverified", "No verified observation publication time."),
    ]
    for category,raw_status,body,status,reason in cases:
        refs=capture("DELTA",category,body,raw_status,reason if raw_status!="received" else None)
        observation("DELTA","close",dict(kind="point",on="2026-10-01"),refs,None,None,None,"money_per_share","USD",
                    adjustment="unadjusted",status=status,reason=reason)
    # Future publication appears only in raw response, never in normalized/evidence view.
    capture("ALPHA","after-cutoff",{"published_at":"2026-12-01T08:00:00Z","close":"900"})
    validated=DataBundle.model_validate_json(canonical_json(bundle))
    canonical=validated.model_dump(mode="json")
    write_json(destination/"bundle.json",canonical)
    write_json(destination/"raw_responses.json",{"sources":canonical["sources"],"payloads":canonical["payloads"]})
    scenarios=[dict(target="DEMO-"+name, peers=["DEMO-"+p for p in (("USONE","USTWO","USTHREE") if ISSUERS[name][0]=="USD" else ("EUONE","EUTWO","EUTHREE"))],
                    benchmark="DEMO-"+("USINDEX" if ISSUERS[name][0]=="USD" else "EUINDEX")) for name in PRIMARY]
    write_json(destination/"scenarios.json",{"mode":"fictional","as_of":AS_OF,"scenarios":scenarios,
        "intentional_exceptions":{"BETA":"missing net income; zero operating income; empty news","GAMMA":"negative net income and EBITDA",
        "DELTA":"three annual periods, missing price, empty news, malformed/failed/stale/unsupported/unverified responses",
        "ECHO":"June fiscal end and EUR; incompatible with USD comparisons","EUTHREE":"missing EBITDA",
        "ALPHA":"split, dividend, future publication in raw only"}})
    counts={key:len(canonical[key]) for key in ("securities","sources","payloads","provenance","observations","actions","news","businesses","calculations","evidence")}
    counts.update(primary_issuers=len(PRIMARY),peer_issuers=len(ISSUERS)-len(PRIMARY),benchmarks=2,
                  observation_statuses=dict(sorted(Counter(o.status for o in validated.observations).items())))
    hashes={p.name:digest_text(p.read_text(encoding="utf-8")) for p in sorted(destination.glob("*.json"))}
    return dict(dataset_version="fictional-v1",schema_version="1.0",mode="fictional",as_of=AS_OF,captured_at=CAPTURED,
                provenance="Authored and code-reviewed by the implementing assistant; no independent human annotation or market sources.",
                counts=counts,files=hashes,expected_results_sha256=digest_text((HERE/"expected_results.json").read_text(encoding="utf-8")),
                generator_sha256=digest_text(Path(__file__).read_text(encoding="utf-8")))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    parser.add_argument("--record-manifest",action="store_true")
    args=parser.parse_args()
    if args.check and args.record_manifest:
        parser.error("choose one mode")
    manifest=HERE/"manifest.json"
    if args.check:
        with tempfile.TemporaryDirectory() as a,tempfile.TemporaryDirectory() as b:
            first=build(Path(a)); second=build(Path(b))
            assert first==second, "Two independent generations differ"
            assert manifest.read_text(encoding="utf-8")==canonical_json(first)+"\n", "Versioned manifest differs"
            for file in first["files"]:
                assert (Path(a)/file).read_bytes()==(Path(b)/file).read_bytes()
        print("Two fresh generations match versioned manifest byte-for-byte:",canonical_json(first))
    else:
        result=build(HERE/"generated")
        if args.record_manifest:
            write_json(manifest,result)
        elif manifest.read_text(encoding="utf-8")!=canonical_json(result)+"\n":
            raise SystemExit("Generated files differ from checked-in manifest")
        print(canonical_json(result))


if __name__=="__main__":
    main()
