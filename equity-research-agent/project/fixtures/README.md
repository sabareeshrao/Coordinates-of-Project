# Fictional benchmark — v1

**All issuers, symbols, venues, quotes, financial statements, corporate actions,
business descriptions and news are authored fictional data.** No scrape, real
ticker aliases, provider API requests, real articles, or historical market data.
Authored and code-reviewed by the implementing assistant; no independent human
annotation. The fixed point-in-time cutoff is 2026-11-30 23:59:59 UTC, with
fictional source capture 2026-12-01 12:00 UTC. The latter is not an actual
provider call. Annual filing timestamps are deliberately 60 days after year end.

| Primary issuer | Peers | Benchmark | Designed cases |
| --- | --- | --- | --- |
| DEMO-ALPHA | DEMO-USONE, DEMO-USTWO, DEMO-USTHREE | DEMO-USINDEX | Five-year growth, explicit split/dividend, future raw response excluded from observations |
| DEMO-BETA | same fictional USD peers | DEMO-USINDEX | Missing earnings, genuine zero operating income, empty news |
| DEMO-GAMMA | same fictional USD peers | DEMO-USINDEX | Negative earnings and EBITDA |
| DEMO-DELTA | same fictional USD peers | DEMO-USINDEX | Three-year history, absent quote, empty news, malformed, failed, stale, unsupported, unverified inputs |
| DEMO-ECHO | DEMO-EUONE, DEMO-EUTWO, DEMO-EUTHREE | DEMO-EUINDEX | EUR June year end; deliberately incompatible with USD calendar comparisons; EUTHREE missing EBITDA |

Ten complete-history issuers have five annual periods (2021–2025); DELTA has
three (2023–2025). Five raw money metrics are captured per fiscal period, plus
point valuation inputs, separate unadjusted/split-adjusted price series, source
business descriptions and authored news. Some fields are explicitly absent.
USD and EUR fictional groups are compatible for the intended within-group
comparisons, subject to missing fields. Price dates are fixed in the generator;
no forward data beyond the cutoff is approved. Source response artifacts capture
malformed JSON, failed call, stale/unsupported/unverified records and future raw
payload explicitly; these do not supply numeric evidence.

## Reproduce

From project/:

    uv run --locked --offline python fixtures/generate_fixtures.py
    uv run --locked --offline python fixtures/generate_fixtures.py --check
    uv run --locked --offline python fixtures/check_expected.py

The generator reads only its authored constants and the expected-results file
for manifest hashing. It builds schema-validated canonical JSON locally under
ignored fixtures/generated/: bundle.json (normalized observations and exact
source/artifact/provenance/evidence links), raw_responses.json (raw artifact
inventory), scenarios.json (stable target/peer/benchmark references). The
versioned [manifest](manifest.json) records SHA-256 of all three generated files,
generator and independent expected answers, counts and cutoffs. Check creates
two fresh temporary directories, compares bytes and verifies the stored manifest.
The `--record-manifest` maintainer option changes the versioned manifest only
when deliberate fixture/schema changes are reviewed.

[Expected answers](expected_results.json) were specified from authored literals
before independent checking. Example: Alpha revenues 100, 120, 144, 172.8,
207.36 million USD; four annual intervals, CAGR 20%; 60% gross margin, 20%
operating margin, 10% net margin; market cap 207.36 and net income 20.736 give
10x, enterprise value 518.4 and EBITDA 51.84 give 10x. Split-adjusted price
50 to 70 = 40%, benchmark 100 to 120 = 20%, difference 20 percentage points.
Dividend 0.5 USD/share is not reinvested. The checker independently reads the
generated bundle, calculates with Decimal and checks all 20 literal expected
answers; it is **not** the future application's financial calculator or an
accuracy benchmark for a model. Fixture approval means schema/source binding,
not real market verification. Raw generated files are intentionally untracked;
recreate them with the commands above.
