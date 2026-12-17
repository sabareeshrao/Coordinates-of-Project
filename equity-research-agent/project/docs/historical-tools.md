# Historical statement and price tools — Batch 4

**Educational, fictional data by default.** The tool layer is not a research
agent, financial calculator, recommendation or forecast. Original upstream
baseline and Batch 2 dataset contracts are unchanged.

## Actual interfaces and source boundaries

`HistoricalTools(gateway=None, as_of=None)` defaults explicitly to the offline
fixture service at the frozen cutoff **2026-11-30T23:59:59Z**. A fixture ticker
can be a canonical symbol (e.g. DEMO-ALPHA); unknown symbols fail validation.
Live input requires an explicit `TickerRef` (mode, exact symbol, exchange MIC,
trading currency, issuer/benchmark and equity/index/ETF classification),
a separately configured live gateway and UTC cutoff. An issuer's trading
currency is not evidence of its reporting currency. Only the existing
narrow USD venue/SDK routing is supported live; unsupported index symbols
(e.g. caret-prefixed vendor symbols) fail rather than being reinterpreted.

```
HistoricalTools.get_financials(ticker, cancel=None) -> FinancialHistory
HistoricalTools.get_price_history(ticker, period="1y",
                                  adjustment="split_adjusted", cancel=None) -> PriceHistory
align_price_history(target: PriceHistory, benchmark: PriceHistory) -> PriceAlignment
```

Both tools call the existing ProviderGateway (grant, deadline, bounded retry,
source identity, size, cache, cancellation and terminal audit). Only then do
they normalize. No direct network, LLM requests or live-to-fixture fallback
from these historical tools. A received fixture projection is checked against
the exact regenerated original artifact (original payload ID, SHA-256,
retrieval timestamp, request-scoped rows). Source-pointer records are then
bound to the validated DataBundle with the matching security, metric, period,
currency, availability timestamp, provenance and approved evidence ID.
No new observation ID is synthesized. The local projection check is not a
provider request or cache bypass. The original Batch 2 bundle and manifest
remain byte-identical; its unrelated valuation/news rows never become
historical-tool outputs.

Current SDK captures are deliberately **unverified candidates**, even when
they are syntactically valid. Raw projected vendor fields and permitted
business metadata in `unverified_rows` / `vendor_metadata` are local only;
they cannot become approved report evidence or arithmetic inputs. No data are
sent to a model. Terms/source access remain unverified for actual live use.
The cache retains live data only within an explicit time-limited grant; use
zero retention when prohibited. Local cache access timestamp is separate from
original source retrieval time, and neither timestamp proves filing date.

### Verified API surface

Checked on the locked yfinance **1.8.0** distribution, using installed method
signatures and official references, on 2026-12-17:
- [Ticker.get_income_stmt](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.get_income_stmt.html):
  `as_dict=False, pretty=False, freq="yearly"`. No quarterly/TTM fallback by
  the historical tool; the SDK's returned column dates alone do not establish
  fiscal starts, period length, filings, statement revision or point-in-time
  historical availability.
- [Ticker.get_history_metadata](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.get_history_metadata.html):
  returned symbol, exchangeName and trading currency are checked against
  requested identity; exchangeTimezoneName and instrumentType retained as
  current, unverified metadata when valid.
- [Ticker.get_info](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.get_info.html):
  **only** when a separate local business or valuation metadata grant explicitly covers the full endpoint. Business description/currency hint requires `business_metadata_permitted=true`; the independent Batch 5 valuation hint has its own permission.
  Keep only matching symbol/currency check, supported current financialCurrency
  hint and bounded (2,000-character) longBusinessSummary. The current hint
  is not historical reporting-currency proof; the description is unverified
  and not published. Forecasts, ratings and targets returned by the broad endpoint are discarded. Batch 5 separately gates optional current marketCap/enterpriseValue hints; those do not become historical observations or verified ratios. If no grant,
  business_status=not_authorized; missing/oversized values are explicit.
- [PriceHistory.history](https://ranaroussi.github.io/yfinance/reference/yfinance.price_history.html):
  `interval="1d", auto_adjust=False, back_adjust=False, repair=False,
  prepost=False, keepna=True, rounding=False, raise_errors=True, timeout=...`. Start inclusive, SDK end
  exclusive (inclusive tool end plus one day). Request actions only with the
  additional `corporate_actions_permitted=true` grant covering that source
  access; otherwise actions=False and metadata explicitly incomplete.
  Controlled tests verify calls and returned shape, **not** actual SDK server
  results. Network and SDK failure paths are still governed by Batch 3.
- [Yahoo adjusted close explanation](https://help.yahoo.com/kb/SLN28256.html):
  dividend and split adjustments distinguish adjusted close from ordinary
  vendor Close. The tool accepts live vendor Close as a *candidate*
  split-adjusted price, never approved raw exchange close, dividend-reinvested
  total-return series or point-in-time vintage. Adj Close is not retained.

Additional grant booleans default false, apply only to their exact yfinance
operation, and are included in the authorization/cache fingerprint. The
market-cache key version was bumped in Batch 4 (historical-market-v2), then Batch 5 (historical-market-v3) so older live
entries cannot be mistaken for captures with new metadata/action semantics.
Fictional original source/capture IDs and cache scope remain compatible.

## Financial statements

The bounded annual query starts January 1 of cutoff.year - 5, ends at the
cutoff date, and selects up to five latest distinct source fiscal ends.
A fiscal period is inclusive start through end, labelled with end.year,
and supported annual length is 350–380 days (52/53-week accepted if
explicit). No fabricated start, fiscal periods, filings or currency.
Five years is a requested target, not a promise that the source provides
five. If more than five defensible returned annual periods, the result
flags omission; exactly five or fewer are retained. The five raw ingredients
are mapped only from exact source keys:

| Fictional canonical field | Exact yfinance pretty=False field | Meaning |
| --- | --- | --- |
| revenue | TotalRevenue | historical annual total reported revenue |
| gross_profit | GrossProfit | historical annual gross profit |
| operating_income | OperatingIncome | historical annual operating income |
| net_income | NetIncome | historical annual net income |
| ebitda | EBITDA | historical annual EBITDA as reported; not derived |

No substitution of NetIncomeCommonStockholders, OperatingRevenue, EBIT,
NormalizedEBITDA, trailing/quarterly values, or differently defined metrics.
Vendor values remain unverified decimal strings (or null) in their original
field namespace with a local canonical candidate mapping
(`unverified_financial_fields`); no assumed currency or unit/scale.
Fictional normalized observations are signed exact Decimals serialized as
decimal strings in reporting currency, unit money, scale million. Negative
income and actual zero are carried without alteration. Missing fields remain
the original missing observations with null value/reason. The historical tools calculate no margins, CAGR or valuation. Batch 5's separate peer layer calculates scoped annual margin/valuation ratios; the general engine remains later. Gross/operating/net
margin ingredients therefore refer to the same issuer and exact fiscal period.

Rows sorted by fiscal end; exact repeated source rows deduplicated and
flagged. Conflicting rows for one fiscal end are rejected as ambiguous
(potential restatement/duplicate, not evidence that a restatement occurred).
A wrong pointer, omitted row, unavailable original artifact or nonannual
interval cannot yield credit. Gap/overlap of annual periods and 450+ calendar
days between latest fiscal end and cutoff are explicit coverage warnings,
not claims of overdue filings. Source filing timestamps are separately
recorded and must be no later than the as-of and source retrieval; historical
revision comparison is not available from the live SDK statement method.
A current SDK response cannot verify that a statement was available at
historical cutoff, so **no live numeric observations are approved**.

## Prices and benchmark alignment

`PriceWindow` specifies inclusive start/end; supported named periods are
1mo, 3mo, 6mo, 1y, 5y (calendar-month subtraction from as-of date, clamp day
to month end). Windows must be within the existing six-year bound and cutoff.
Only daily source date labels are supported in this layer — no resampling.
The fixed demonstration has five sparse authored dates from 2025-12-31
through 2026-11-30, not simulated full daily coverage. Request this explicit
window for comparison. Within a wider named period, a late first quote
will be flagged. Dates sorted/deduplicated; conflicting quotes rejected.
Exact source pointer + original observation ID retained. The fixture uses
date labels with authored 20:00 UTC availability; no exchange timezone
is invented for its fictional exchanges. In live history, timezone-aware
index labels are converted to the verified metadata exchange zone before
extracting trading date; missing/naive timezone remains unknown.
Live action rows have effective date only, no invented announcement timestamp.

A fixture unadjusted close uses its distinct exact source field; it may cross
splits and is unsafe for relative-price comparison. Split-adjusted excludes
dividend reinvestment, hence price-only, **not total return**. Split + dividend
adjusted total-return proxies are unsupported. ALPHA's authored two-for-one
split and separate 0.5 USD/share dividend are preserved as exact corporate
actions (with announcement dates); no double-adjustment, synthetic prices,
or math on missing observations. Live current adjustment vintage and action
availability are unverified; invalid/nonpositive values are explicit issues.
A missing quote remains a missing observation, never 0 or interpolated.

The tool flags weekend endpoints rather than treating them as missing
trading observations, rejects unexpected weekend source rows, and warns
on gaps >3 calendar days between valid observations, first/last valid
quote >7 days from requested boundaries, or fewer than two valid quotes.
These conservative heuristics are **not an exchange session/holiday
calendar**: sparse demo labels, weekends and holidays are not counted
as exact missing trading days. A late last observation is a stale-coverage
warning, not a live quote-age measurement.

`align_price_history` requires one issuer and a distinct index/ETF benchmark,
same source mode, trading currency, requested window, cut-off and convention.
Only split-adjusted is eligible; no FX, raw-split or total-return comparison.
Intersection of available original dates yields explicit target and benchmark
observation ID pairs and separate unmatched valid dates. At least two
common dates, sound source provenance and common endpoints within seven
days are necessary for comparable status; unresolved conflicting or
unverified source/action rows and stale endpoints block comparison.
Sparse internal gaps and explicit missing quotes remain visible. A
"comparable" result only means the listed common dates can feed later
historical price change calculations, **not** dense daily coverage or
valid investment analysis. No return arithmetic yet.

## Output status and evidence

- complete: verified fictional inventory of five full annual periods and
  business evidence (financial) or at least two requested-scope daily quotes
  without warnings (price).
- partial: verified fictional facts coexist with incomplete coverage or
  extraction warnings; each original observation retains its own status.
- unverified: local live SDK candidates, explicitly not evidence.
- unavailable: unsupported, empty or no usable source facts.
- failed: transport/identity/provenance validation failure; no invented fallback.

`allowed_observation_ids` enumerates only actual available fictional
observations in each normalized output. Individual partial-series observations
can retain source evidence; alignment/financial coverage eligibility must be
checked before later calculations. `RequestAudit` retains actual call, capture
and attempt events, source retrieval, and cache hit identity. The historical
response does not mark current business metadata or unverified rows as approved.

## Reproduction and observed fictional examples

From project/ after locked setup:

    uv run --locked --offline python tools/historical_smoke.py
    uv run --locked --offline pytest -q tests/test_historical_tools.py

The smoke uses the real local spawned gateway and temporary SQLite cache,
not mocked provider results. See [sanitized recorded output](../evals/batch4-historical-smoke.json)
for actual financial/price fields, source pointers/IDs, actions, alignment
pairs and request audits. Artifacts contain only authored fictional data.
Examples independently checked by tests:

| Fictional issuer | Available annual periods / status | Relevant source evidence |
| --- | --- | --- |
| DEMO-ALPHA | 5, complete | 100, 120, 144, 172.8, 207.36 million USD revenue |
| DEMO-GAMMA | 5, complete | 120, 110, 100, 90, 85 million USD revenue; last net -5 and EBITDA -2 |
| DEMO-BETA | 5, partial | 2023 net income absent, 2025 operating income exactly zero |
| DEMO-DELTA | 3, partial | unavailable older fiscal periods; June quote absent |
| DEMO-ECHO | 5, partial | June fiscal close, EUR, stale fiscal coverage |

ALPHA split-adjusted prices [50,55,55,60,70] against USINDEX
[100,105,110,115,120] retain five common dates. ALPHA raw
[100,110,55,60,70] cannot be used for split-adjusted comparison.
DELTA aligns four valid dates with USINDEX, not five; ECHO and USINDEX
are incompatible currency identities. ECHO/EUINDEX align five. All
series are intentionally sparse; no performance or return estimate is
reported. No real market response, model request, production latency,
investment advice or baseline comparison.

## Remaining limitations / next boundary

Actual yfinance historical data and corporate action scale/timezone semantics,
publisher rights and exchange-specific data licenses require separately
authorized live source use. A trustworthy point-in-time source with actual
filings, annual boundaries, reporting currency and restatement/vintage
history is required before live statements can become approved evidence.
Reliable adjusted price convention and announcement availability must also
be verified. Vendor broad endpoints may require more permissions than
the selected fields. No unauthorized fetch, retention, redistribution
or real-data substitution. No trading, forecast, recommendation or
investment-level financial inference. Batch 5 adds a separate [peer/news tool layer](peer-news-tools.md); the general calculation engine, planning, reports/UI and IDE remain later.
