# Batch 3 — safe provider transport and cache

This is a transport implementation, not a research agent, point-in-time live
database, financial calculator, report or trading service. The public default is
the verified **fictional fixture adapter** from Batch 2. No provider call was
authorized or made during this batch. No public real-data artifacts are permitted.

## Interface and control flow

    ProviderRequest (strict bounded normalized arguments)
      -> ProviderGateway (mode, cutoff, identity, rights, credential preflight)
      -> DiskCache.get (same request/version/grant key)
         cache hit -> validate capture again -> RequestAudit + original Capture
         miss/expired/invalid -> bounded ProcessRunner attempt
            FixtureAdapter OR LiveAdapter (never substituted)
            -> validated Capture / enumerated failure
            -> allowed retry/backoff, or terminal result
            -> permitted cache transaction -> RequestAudit + optional Capture

- `provider_contracts.py`: ProviderRequest, RuntimePolicy, SourceGrant,
  TransportRow, Capture. ProviderRequest accepts symbol, MIC/fictional venue,
  ISO currency, operation, inclusive dates, UTC as-of, cadence, adjustment,
  bounded result count. ASCII trim/uppercase only; injection, extra fields,
  URLs, paths, free-text queries, provider endpoints and credential arguments
  rejected. Request source locator is constructed, not supplied.
- `provider_adapters.py`: FixtureAdapter uses the exact versioned Batch 2 bundle
  regenerated and hash-checked in temporary storage; sparse authored quotes,
  financials, business, corporate actions and news are projected without
  financial calculation or invented dates. Only the benchmark's fixed cutoff,
  authored annual periods, sparse 1d quote series with authored unadjusted or
  split-adjusted convention, and bounded news windows are supported. No
  fabricated daily prices, aggregation, missing-value fill or live fallback.
- LiveAdapter uses only the pinned SDK methods listed below. Its direct
  `fetch` entry rechecks authorization; internal SDK methods are private.
  Supported initial live market identity mapping is XNAS/NMS, NGM, NCM;
  XNYS/NYQ; XASE/ASE with USD. Exact vendor symbol, exchange code and trading
  currency metadata must match; other venues/currency combinations fail
  unsupported rather than guessing suffixes or conversion. Expected exchange
  codes are conservative mappings verified in controlled shapes, not by a live
  provider trial. News query is generated solely from validated symbol/venue.
- Capture contains request hash, vendor/version, SourceRef, status, original
  retrieval time, verified returned symbol/exchange-code/trading-currency tuple for market responses, bounded typed row projection, source-artifact IDs/hash for
  the fixture and stable content-derived capture ID. Fixture row pointers
  refer to the original unchanged Batch 2 artifact. `Capture.raw_payload()`
  is a new canonical **projection**, not the original vendor HTTP body or a
  Batch 2 observation; any later observation lineage must identify the correct
  artifact and source scalar. Financial row values have no inferred unit/scale,
  no inferred reporting-currency or fiscal start. Transport preserves up to 18
  fractional decimal digits from SDK scalar spelling; Batch 2 Quantity uses
  at most 12, so later normalization must explicitly handle precision.
- `provider_gateway.py`: execute returns ProviderResult(capture, audit).
  RequestAudit records safe request parameters/tool, provider/version,
  source locator/ID, times, status, cache dispositions, capture ID, stable
  invocation provenance ID and every AttemptEvent (ordinal, date/time, result,
  retry delay, SDK-session attempts started when known). Caller may supply the
  unique Batch 2 call ID, otherwise a unique call ID is generated. Separate
  request/attempt/capture/source identities; a repeat invocation has a new
  audit ID, a cache hit has NO attempt and retains the capture's original
  retrieval time. Actual SDK session-request starts are counted inside the
  worker, not inferred from logical attempts; unknown on killed live workers.
  These are not remote-server receipts or SDK-internal retry/network metrics.
  Fixture attempts have zero SDK requests. Model call is a separately reserved
  event kind rejected by this gateway; no LLM calls implemented.
- Returned audit is the auditable record for each admitted invocation, including
  failures, cancellations and denied requests; it contains no response body,
  exception message, token, secret, or user-provided URL. Invalid untyped
  arguments are rejected before admission and not logged. Future orchestration
  must retain returned audits in its local run manifest; gateway does not
  automatically create a public log or persist unapproved live metadata.
  Do not serialize a live ProviderResult to public storage; capture is local-only.

## Verified API shapes and limits

Reviewed 2026-12-17, installed lock unchanged, yfinance **1.8.0** and
tavily-python **0.8.5**. Verified installed signatures and official references:

| Adapter | Verified API / decision |
| --- | --- |
| yfinance history | [PriceHistory.history](https://ranaroussi.github.io/yfinance/reference/yfinance.price_history.html): inclusive start, exclusive end; gateway converts inclusive end to next date. Pass interval, timeout, raise_errors=True, auto_adjust=False, back_adjust=False, repair=False, actions=False in Batch 3; Batch 4 requests actions only under its additional explicit corporate-action grant, prepost=False; Batch 4 also explicitly uses keepna=True and rounding=False. Only vendor Close split-adjusted convention in live mode; do not claim raw exchange close or verified historical vintage. |
| yfinance statements | [Ticker.get_income_stmt](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.get_income_stmt.html): yearly/quarterly freq, as_dict=False, pretty=False. [Ticker.get_history_metadata](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.get_history_metadata.html) checks returned symbol/venue/currency. Broad get_info not invoked by Batch 3; Batch 4 permits it under an additional explicit endpoint grant for business metadata; Batch 5 also permits it under a separate valuation metadata grant. Each permission retains only its own projection (current marketCap/enterpriseValue hints if authorized). No current business/currency/valuation hint becomes historical evidence. No filed dates, reporting-currency attestation, exact fiscal starts or original revision metadata available from this statement method. |
| Tavily | [Search endpoint](https://docs.tavily.com/documentation/api-reference/endpoint/search), [Python SDK reference](https://docs.tavily.com/sdk/python/reference): search with topic=news, basic depth, inclusive application date bounds (end converted to next date for API before-date semantics), max_results, restrict exact approved domains; include_published_date/filter_by_published_date beta parameters via SDK kwargs. Provider's published date may be an estimated last update, so it is not verified vintage. ISO and RFC 2822 UTC timestamps supported, date-only remains unknown time. No raw article, answer, images, usage or extraction request. Default: only authorized HTTPS source URL and estimated date survive projection. Batch 5 permits bounded local title/excerpt only with an additional exact-host excerpt grant; raw content and other fields discarded. Date exclusions diagnosed without retaining rejected data. |

No external article URL is fetched. News rejects unknown or unauthorized hosts,
userinfo, IP addresses, non-HTTPS, query/fragment, traversal, ports and
credential-looking paths. Fixed query and URL generation prevents arbitrary
user URL requests and SSRF through the tool argument surface. yfinance child
permits HTTPS Yahoo hosts only and no automatic redirects; Tavily permits only
its exact HTTPS search endpoint/POST, no redirects. SDK proxies disabled from
ambient environment in these sessions. Some SDK consent/redirect behavior may
therefore fail closed; actual live compatibility remains untested. Provider
request scopes are limited to the specified methods. SDK methods may fetch
broader endpoint data internally (e.g., full statement table or history metadata);
the local grant must explicitly authorize that **endpoint scope**, independently
of the narrower retained date window. Never authorize a method if its ordinary
upstream retrieval exceeds actual rights.

A nonempty live capture is **unverified**, even when the SDK returns a valid
shape: current point-in-time retrieval does not establish historical revision,
publication/vintage, actual reporting currency or full adjustment convention.
A future row or known availability after cutoff is rejected; unsupported or
malformed response is terminal, and an otherwise well-formed historical response
with no matching rows is no_results. No available/approved financial facts from
live transport; Batch 4 historical normalization retains live candidates as unverified and binds only the pinned fictional dataset to approved observations. See [historical tools](historical-tools.md).
No current permission to invoke provider or retain/transmit data. Provider
query limits and denial cannot be bypassed.

## Authorization and operational limits

`config/defaults.toml` is versioned; default offline and no live grant.
`RuntimePolicy.from_config()` checks explicit environment flags
`EQUITY_MODE=live` AND `EQUITY_LIVE_AUTHORIZED=true`. An operator also
needs exact local SourceGrant for provider, operation, symbol, venue, currency,
permitted date range, reviewed UTC date, expiry, local terms-review reference,
fetch and full SDK endpoint-scope attestation, retention seconds, and exact
authorized publisher hosts for news. No grants in repository; the trusted local
fixed file `private/provider-grants.json` is an array of SourceGrant objects
(strict JSON). Use private file permissions (POSIX 0600); symlink/nonregular,
oversized or invalid grant file rejected without displaying contents. No keys
inside grants. An explicit Tavily API key is required from local environment;
no keyless fallback. A generic flag or grant is an **operator attestation**,
not evidence of actual legal permission. Confirm actual applicable terms,
license, provider/account and source-specific entitlements separately as in
[data policy](data-policy.md). Never send grant or raw provider data to a model.
Live preflight checks only booleans, installed API versions and presence of
current attestations; does not prove entitlement. A provider grant cannot
authorize fictional substitution, other provider/venue/operation or time range.

| Runtime policy default | Bound |
| --- | --- |
| Per isolated attempt / overall deadline | 15s / 45s |
| Max attempts / SDK session-request starts per attempt | 3 / 12 |
| Retry classes | timeout, rate_limit, transient only (configurable subset) |
| Exponential backoff / ceiling | 0.5s / 5s |
| Bounded serialized capture / row count | 500,000 bytes / 2,000 |
| News results / date span | max 20, one year |
| General request window | six years max |

Network/provider work in a spawned isolated subprocess; wall deadline and
cancellation terminate/kill/reap the child, including while waiting for response
bytes. SDK timeout and bounded HTTP session-count are additional defenses.
Tavily streamed HTTP response bytes capped before SDK JSON load; yfinance
curl SDK materializes response before size check, so worker memory is capped
at 4 GiB address space on supported POSIX systems and checked result/frame
sizes. This is **not** a streaming wire-byte cap for yfinance, nor a portable
hard OS memory bound on all platforms; no actual live request until these
operational limits are independently accepted. Temporary SDK timezone/cookie
storage is dismissed with attempt scratch directory; Python response pipe
uses bounded JSON bytes, does not deserialize provider-controlled pickle.
Worker output/logging suppressed. No raw provider exceptions/body in events.
The overall deadline bounds provider/backoff waits; local cache/setup,
termination and scheduler overhead may add small delay. Tests on Linux only.

Maximum attempts finite, backoff interruptible, numeric Retry-After honored
only if it fits backoff ceiling and remaining deadline, never retry earlier
than requested. Rate quota without known safe retry (Tavily), auth, permission,
unsupported, no_results, malformed, oversized, identity mismatch, look-ahead,
cancellation, unknown internal error: terminal. Auth/grant rechecked on
each attempt and hit. No provider maintenance, model call or hidden fallback.

## Cache

SQLite in fixed ignored project `cache/provider-v1/captures.sqlite3`, JSON
only, no pickle. Root can be injected by trusted host application/tests, never
from request. Reject symlink/nonregular cache paths; local private directory
and file modes on POSIX. Transactions (BEGIN IMMEDIATE, replace + prune),
integrity SHA-256 and Pydantic + request/source/period/rights revalidation on
read/write, corruption invalidated. Digest detects accidental corruption, not
a malicious local user able to rewrite DB and digest; use trusted private
single-user storage. Bound 128 entries/8,000,000 logical bytes by eviction
(oldest store first), SQLite max_page_count cap with metadata overhead and
temporary rollback journal; short bounded DB lock wait. Cache failure is
reported in audit, not silently presented as hit. Does not cache failed
retrievals, cancellations or unauthorized requests. Current live capture
retention only if explicit grant allows it; absence, zero retention or expiry
disables access. Unverified capture stays unverified on cache hit.

Default TTL: fixture 24h (since cache store; original fictional capture fixed),
market 1h and news 15min (from original retrieval), shortened to explicit
grant retention and grant expiry; **no refresh on hit**. Cache keys include
provider + pinned version, operation, symbol, exchange, currency, interval,
window, adjustment, cutoff, max results and authorization fingerprint. Batch 4 adds a market projection key version and separate default-deny metadata/action grant flags. Batch 5 uses historical-market-v3 and news-projection-v2 for live entries; new valuation and exact-host excerpt grant scope is included in the fingerprint.
Never use expired data or stale-on-error fallback, including offline mode:
offline reconstructs only fictional fixtures. Purge expired on operations,
clear/purge commands fixed to this cache, not arbitrary directories. Eviction
and expiry are logical deletion with SQLite secure_delete; no claim of forensic
erasure, continuous background retention enforcement or deletion of backups.
If source terms require stronger deletion controls or prohibit storage, use
retention_seconds=0; operator must perform timely local purge where required.

From project/ (offline):

    uv run --locked --offline python tools/provider_smoke.py
    uv run --locked --offline python tools/provider_smoke.py --preflight
    uv run --locked --offline python tools/provider_smoke.py --purge-expired
    uv run --locked --offline python tools/provider_smoke.py --clear-cache

Smoke uses temporary cache and prints sanitized fictional audit only, including
an explicit blocked live request and unsupported fixture; no actual provider
request. `--preflight` is no-fetch in all modes. Clear deletes only this cache's
rows, never unrelated files. Use a normal Python script with `if __name__ ==
"__main__"` for spawned workers, not an interactive stdin session.
No live benchmark or API pricing/token/runtime claim. Later batches consume
the same boundary; no financial interpretation, agent orchestration or report
implementation in this batch.

## Batch 5 extensions

See [peer/news contracts and source policy](peer-news-tools.md).
Historical financial requests and cache reuse are unchanged for fixtures.
Live SourceGrant adds default-disabled valuation_metadata_permitted and
default-empty news_excerpt_hosts (exact subset of news_hosts); separate
rights review is required before those projections. Current valuation
hints are unverified VendorMarketMetadata, not point-in-time rows.
Tavily projected rows can carry only authorized bounded title/excerpt
alongside safe source URL, and no original publisher-page retrieval.
Missing/malformed/stale/future publication or suspicious text can be
dropped with typed exclusion counts; permission errors remain terminal.
Exact duplicates and ambiguous source versions are handled by peer/news
normalizers; unverified responses cannot create approved evidence.
No actual live source access has been authorized.
