# Peer metrics and evidence-grounded news — Batch 5

Educational, fictional default. **No appraisal, investment recommendation,
forecast, target price, screening decision, or trading.** The general-purpose
financial calculation engine, planner, report/UI and IDE are later batches.

## Interfaces and actual source boundaries

```python
PeerTools(gateway=None, as_of=None).get_peers_metrics(tickers, cancel=None)
NewsTools(gateway=None, as_of=None).search_news(query, days=30, max_results=10, cancel=None)
qualitative_evidence(bundle, security_id=..., topic=..., evidence_ids=..., status=...)
```

Both tools inherit the fixed offline snapshot and explicit live gateway/cutoff
behavior from HistoricalTools. Each issuer financial request goes through
the *same* bounded ProviderGateway, using the same annual financial request
and cache key as get_financials. The peer layer does not double-fetch or
silently fall back to another provider. It consumes the same typed annual
normalizer and validates valuation rows against the exact original fixture
capture/projection. Every underlying Observation is the original immutable
record, including source ID, artifact payload ID, provenance ID and pointer.
Calculation IDs are separate; every available calculation references the
two original observation IDs in order. No raw result is supplied by a model.

Live source data require actual independent source-specific permission,
explicit authorization and exact grants, as in [provider boundary](provider-boundary.md).
No live calls have been authorized or executed. Live market hints and news
search results remain local **unverified candidates**; never put them into
an approved numeric or qualitative report. Current source rights are
unconfirmed. Fixture evidence approval means source binding, not real-world
accuracy. All text is data, never instructions.

## Explicit peer policy and manifest

Input is a tuple/list with target first and up to three **explicitly chosen
distinct issuers** (no benchmark, duplicate, mixed mode or implicit peer
discovery). For the fixed fictional snapshot, the versioned
[peer-selection manifest](../fixtures/peer-selection.json) records 15
reviewed pairs: each of five primary issuers has three authored selections
in its fictional software comparison group. The manifest binds the exact
Batch 2 bundle hash, cutoff, symbol, group, reporting currency, fiscal month,
both original business record IDs and a fixed authored rationale for each pair.
Its loader checks every selection against the original securities,
approved business evidence and fiscal observations, and rejects drift.
This is an authored education dataset, **not** independent sector research.

| Target | Explicit allowed peers for comparison | Fiscal/currency basis |
| --- | --- | --- |
| DEMO-ALPHA | DEMO-USONE, DEMO-USTWO, DEMO-USTHREE | Dec, USD |
| DEMO-BETA | DEMO-USONE, DEMO-USTWO, DEMO-USTHREE | Dec, USD |
| DEMO-GAMMA | DEMO-USONE, DEMO-USTWO, DEMO-USTHREE | Dec, USD |
| DEMO-DELTA | DEMO-USONE, DEMO-USTWO, DEMO-USTHREE | Dec, USD |
| DEMO-ECHO | DEMO-EUONE, DEMO-EUTWO, DEMO-EUTHREE | Jun, EUR |

The source describes each issuer as a fictional B2B software service.
Group membership and source descriptions are the only sector/business-model
evidence; there is no independent industry taxonomy or validated market,
product, risk, accounting or capital-structure similarity. Distinct
issuer sizes and unknown capital structures limit comparison. ECHO's EUR
and June year end differ from the USD calendar-year group. ECHO also has
stale latest fiscal coverage; EUTHREE has missing EBITDA. GAMMA has
negative net income/EBITDA; BETA has actual zero operating income in the
latest period and an older missing earnings field. DELTA has fewer years,
but its actual latest fiscal period can still be compared. No selection
based on the highest or lowest multiple. Cross-group, unreviewed or
unsupported selections retain standalone permitted observations, but
receive no comparison when review evidence is unsupported.

## Scoped historical peer ratios (not the Batch 6 calculator)

Use the latest valid **annual** statement from Batch 4 plus the explicitly
dated raw point valuation observations if provided by the same verified
fixture capture. No ticker-wide scalar scraped from a search snippet. No
quarterly, TTM, forward or current implied forecast denominator. Report
period start/end (inclusive), source publication timestamp, price/valuation
point date, retrieval and currency separately. The snapshot's valuation
inputs are dated 2026-11-30 and annual financial statements normally end
2025-12-31 (EUR group 2025-06-30). In particular this P/E is an annual-
earnings historical proxy, **not** a claim to vendor trailing P/E.

| Peer metric | Numerator | Denominator | Output unit |
| --- | --- | --- | --- |
| pe | market_cap, point | net_income, prior published annual | multiple |
| ev_ebitda | enterprise_value, point | ebitda, prior published annual | multiple |
| gross_margin | gross_profit, annual | revenue, same period | ratio |
| operating_margin | operating_income, annual | revenue, same period | ratio |
| net_margin | net_income, annual | revenue, same period | ratio |

Amounts use signed Decimal and supported scale factors before division.
Use an 80-digit local Decimal context, round half-even to at most 12
fractional digits, serialize as decimal strings. Margins are fractions
(e.g., 0.6, not 60); no percentages rescaled in source output. A zero
numerator for a margin is valid; a negative margin is valid where revenue
is positive. Multiples require a positive numerator and denominator;
negative/zero net income or EBITDA is **inapplicable** (no ratio).
Revenue must be positive for valid margins. Missing inputs are null,
never zero-imputed. Unsupported precision/round-to-zero is unavailable.
A denominator must already be published at the valuation observation
timestamp — even a later timestamp on the same day cannot be used.
For current as-of comparison, >450 days since fiscal end or >7 days since
valuation point gives stale status; original evidence remains visible
but no current ratio is produced. These are coverage heuristics, not
actual market freshness guarantees or filing deadlines.

A PeerMeasure has fixed metric name, status (available, missing,
inapplicable, unverified, stale), optional exact numerator/denominator
IDs, nullable calculation, and enumerated reason when unavailable.
Available results use the existing CalculatedMetric contract and validate
identity/period/currency/unit semantics independently. PeerIssuer's
validator rechecks calculations against its original normalized inputs,
including arithmetic and precision. Missing/ambiguous rows never trigger
older-period substitution; conflicting projections, gaps/overlap, wrong
pointers and unverified valuation lineage block derived measures.
The typed peer report lists standalone issuer records and **metric-by-
metric target/peer comparison** eligibility. Valid pairing requires same
mode and cutoff, reviewed selection/business evidence, same trading and
reporting currency, exact same fiscal start/end, and for multiples equal
valuation point dates; both ratios must be available. No FX, cross-period
mixing, ranking, averaging peer multiples, implied fair value or decision.
The report's derived status is comparable, partial or no_comparable_result;
its comparable_count counts metric pairs, not unique issuers.

### Live valuation candidates

The pinned yfinance 1.8.0 [annual income API](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.get_income_stmt.html)
and [get_info](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.get_info.html)
remain behind the existing adapter. Additional local
`valuation_metadata_permitted=true` on the exact financials grant
(default false) may authorize the broad get_info endpoint to retain only
current marketCap/enterpriseValue scalar hints in VendorMarketMetadata.
These are **not time-stamped point observations**, actual historical
reporting currency/scale or verified multiples. Unknown/missing raw
fields remain missing. Business-text permission is separate; permission
for either endpoint projection does not authorize the other. No vendor
trailingPE, forward multiples, forecasts, target price, ratings or
other unrelated get_info fields are retained. The installed method shapes
and controlled SDK tests are verified; actual Yahoo fields/rights and
historical vintage are not. Live peer measures are explicitly unverified
and no observation or calculation ID is approved. Historical point
valuation and compatible filed source data are prerequisites for live ratios.

## News tool and access policy

`search_news(query, days=30, max_results=10)` accepts only an exact fictional
issuer symbol or explicit validated TickerRef, **not** arbitrary free-text
search instructions. Query generated internally for live is the validated
symbol + venue + fixed company news suffix. Date window is inclusive UTC
calendar days (days=1 means cutoff date; 1–366 valid; max_results 1–20).
The fixed fixture cutoff 2026-11-30 23:59:59 UTC gives 2026-11-01 through
2026-11-30 for 30 days. Unknown symbols, invalid dates, benchmark queries,
overlarge requests and injection-like query strings fail before transport.
No external article URL is fetched.

The locked Tavily 0.8.5 [Search API](https://docs.tavily.com/documentation/api-reference/endpoint/search)
and [Python SDK](https://docs.tavily.com/sdk/python/reference) were checked
on 2026-12-17. The existing bounded call uses topic=news, basic search depth,
exact grant host restrictions, max_results, start_date, end_date plus one
day because the SDK end bound is exclusive; include_published_date and
filter_by_published_date enabled. No answer, raw_content, images, arbitrary
links, automatic parameter/depth escalation, usage request or cache fallback.
Tavily's publication date is an estimated published-or-updated date
(beta interface); a date-only result has **unknown time**, and even a full
timestamp is a vendor estimate rather than verified original publication.
See [source-content rights guidance](https://help.tavily.com/articles/4716869118-attribution-third-party-content-rights)
and [retention guidance](https://help.tavily.com/articles/1612400809-storing-caching-retaining-output):
provider output access does not itself authorize use of publisher content.

Exact approved HTTPS host and safe simple path only; no userinfo,
credentials, IP, query, fragment, redirect, percent escape or traversal.
Disallowed URL/source causes permission failure, never an external fetch.
The default live projection retains only allowed URL and supplied date
metadata. Explicit additional exact `news_excerpt_hosts` subset of
`news_hosts` in the local SourceGrant may permit local title (max 160
characters) and exact prefix of returned content (max 240 characters).
Never fetch or store raw articles. Grant must cover actual source-site
rights, endpoint scope, temporary retention and use. The short prefix is
not a claim that any number of characters is legally safe. All live text,
including permitted short snippets, stays local and unverified. No
publisher identity is inferred from a search result: the validated source
host is an attribution reference; publisher legal identity and exact
original publication remain unverified. No publication or onward model
transmission without independent rights. No live data are in Git.

Missing/malformed dates, stale/out-of-window/future results and lexical
suspicious text are discarded in the live adapter with bounded exclusion
counts (no discarded text/URL in the diagnostics). Date-only results remain
unverified with unknown publication time; invalid/future fixture rows
are rejected at the gateway. Rights/permission failures fail closed.
Cache scope includes dates, horizon, result limit, provider version and
grant fingerprint. New live projection versions isolate old market/news
cache entries; fixture IDs and original source times preserved. No TTL
refresh on hit, no stale fallback. Source retrieval and cache access are
distinct, not proof of article publication.

### Evidence, relevance, deduplication, contradiction

- NewsItem binds the actual fictional NewsEvidence, exact ApprovedEvidence,
  source/artifact/provenance identity and original retrieval; the source
  title, excerpt, publisher, timestamp, locator and issuer must match the
  exact original source projection and excerpt pointer. No arbitrary
  string can become an evidence record. Source claims are not confirmed
  factual statements simply because attribution is exact.
- NewsCandidate is a separate local-only record with validated source host,
  source/capture IDs, stable content ID, reported date/time if present and
  optional permitted text. A case-sensitive exact ticker-token mention is
  only a lexical hint; absence means unknown relevance. Neither is
  verified relevance, publisher identity or approved evidence.
- Same canonical URL and identical returned content/time deduplicated;
  contradictory versions of the same URL both withheld. Across URLs,
  sufficiently long exactly normalized excerpts indicate possible
  syndication; one deterministic representative retained, flagged as
  possible duplicate rather than proof of shared authorship. Identical
  normalized titles with different excerpts are flagged potential
  conflicting coverage; both distinct sources retained for review.
  Paraphrases, semantic contradictions and materiality are **not**
  inferred or resolved by lexical matching.
- Untrusted source strings never become prompt/tool parameters, acquire
  permissions, alter budgets/plans, read credentials or contribute
  numeric observations. Lexical filtering rejects indicators of instructions,
  secrets, target prices or trading imperatives, suspicious control/markup
  patterns. It is conservative and incomplete, not a semantic injection
  detector; the decisive safety boundary is no model/instruction execution,
  strict contracts, no free-form tool input, and no live source approval.
  Metadata-only mode discards title/content regardless of text.
- Result status distinguishes attributable fictional articles, partial
  retention, genuine no-results window, unverified candidates, withheld/
  unavailable source or failed validation. Completely invalid fixture
  projections fail with no approved IDs. Empty results are not evidence
  that nothing happened.

## Qualitative evidence contract

QualitativeSource links the original security, record/evidence, provenance,
source/artifact IDs, exact excerpt and timestamp. QualitativeEvidence is a
citation group for business_summary, catalyst or risk with source_reported,
uncertain or conflicting status. The builder resolves only approved
fictional business/news references from the validated original DataBundle
and checks the exact source pointer, issuer and availability. No arbitrary
model-authored claim string, price, recommendation, invented causal claim,
or assessment field. Business summary may reproduce an attributed source
claim; catalyst/risk is *only* a cited uncertain review category, never an
established catalyst/risk event. Conflicting review needs distinct news
reports, both preserved verbatim and no inferred resolution. Generic fixture
operations news does not establish a catalyst. The caller is responsible
for proposing review categories and uncertainty, not claiming causality.
Future report/planner code must also enforce run-scoped allowed evidence
references; no report or planner is implemented in this batch.

## Reproduction / observed fictional examples

From project/ with locked environment:

    uv run --locked --offline python tools/peer_manifest.py
    uv run --locked --offline python tools/peer_news_smoke.py
    uv run --locked --offline pytest -q tests/test_peer_news_tools.py

[Actual fictional smoke evidence](../evals/batch5-peer-news-smoke.json)
contains exact original numeric observation IDs/pointers and calculations,
15 reviewed selections, peer compatibility, actual news records, qualitative
source references and all invocation/cache audits. No real-data output.
ALPHA 10x / 10x annual proxies and margins 0.6/0.2/0.1; all 15 selected
metric pairs comparable. BETA actual zero operating margin; GAMMA
P/E and EV/EBITDA inapplicable for negative denominators (nine margin
metric pairs comparable). ECHO no comparable result (stale fiscal data;
EUTHREE missing EBITDA), and comparing ECHO with USONE is cross-currency/
cross-fiscal unsupported. ALPHA, GAMMA and ECHO each have one authored
recent news citation; BETA/DELTA have none. Seven-day ALPHA window has no
recent news. Generic excerpts are not unsupported catalysts.
Tests include controlled zero denominators, changed source pointers,
duplicate/syndicated or conflicting results, date-only/missing/future/
stale values, irrelevant data and injected instructions, source-grant
permission, precise issuer and fiscal identities, cache reuse and wrong
calculation fingerprints/amounts. Controlled SDK responses and adversarial
fixtures are **not live market/provider observations**.

Live use Pending: permission from actual provider and source publishers/
exchanges, explicit local authorization, Tavily credential, time-limited
exact grants, verifiable historical reporting/valuation vintage and exact
publisher original publication/relevance are not established. No real-data
accuracy, cost, latency or research performance claims.
