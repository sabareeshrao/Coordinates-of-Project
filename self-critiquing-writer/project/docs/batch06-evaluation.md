# Batch 06 — Experiment design, evidence and operations

## Design and run identity

The immutable typed ExperimentPlan pins the actual source modules, runner, audit,
acceptance tests, lock, rubric and benchmark files by SHA-256. Its full canonical
JSON digest binds the seed, all task fingerprints, budget, writer role plan,
independent judge model and budget, memory config, provider mode and optional
reviewed price basis. Slot identities are arm + task ID, with deterministic
counterbalanced order within task. Each RunManifest binds plan hash, slot,
ordinal, policy, snapshot digest when applicable, and exact live grant digest
when relevant. Every raw record validates round identity, judge case linkage,
selected-draft identity, separate ledger and memory isolation. Raw timings are
retained; the stable digest excludes only elapsed and wall-clock milliseconds.
Future source changes require a new manifest and deliberate benchmark rerun;
they must not masquerade as this historical source capture.

### Experiment 1: normal vs forced

Use the same 20 pinned tasks, same scripted model fixture, search corpus, role
plan and settings. Both policies use the real compiled LangGraph. Normal retains
the existing threshold of 8, gain less than 0.3 and cap of three revisions.
Forced ignores only score/plateau stops, requests the next actual revisor call
and still enforces cap, budget, evidence novelty, validated critique and all
provider constraints. A high-scoring critic can reasonably return no issues:
then forced records a visible failure (forced_no_grounded_issues), rather than
inventing an issue or running an invalid revisor. The dedicated benchmark fixture
supplies a grounded residual issue and scripted score trajectory in both arms;
later revisions use existing candidate evidence instead of fake new search
results. The first two rounds of both arms are exactly identical. Forced is a
benchmark, not the default application policy.

Judge every produced draft post-run with the independent protocol, one isolated
request at a time. The judge sees neither policy, round, critic score, selected
status nor memory condition. The critic still selects the best evaluated draft
(with earliest tie); judge scores never choose the returned answer. Acquisition
does not call the judge. The committed normal/forced results are fixture
arithmetic, not empirical model scores. Actual research/entailment not verified.

### Experiment 2: frozen memory ablation

Fresh isolated local namespace; acquisition runs T01–T10 exactly once with
grounded recurring-issue extraction and reviewed authored-fixture rules. Freeze
the resulting snapshot. Only use the established memory transport for both
held-out OFF and ON arms, with the same task, role configuration, budget,
initial evidence, normal stopping and independent judge. Counterbalance OFF/ON
order by seed. ON retrieves up to five rules from the exact frozen digest and
injects them into the actor; OFF performs no store read or embedding. Compare
store bytes before and after each held-out run, with no extraction/updates.
The independent audit checks acquisition-only contribution sources, same first
draft, different actor request fingerprints, and frozen digest continuity.
The fixture actor intentionally ignores lesson text in produced output; this
tests plumbing/isolation and permits the null result without a fabricated
quality gain. Live memory learning uses operator-reviewed rules, not the
fixture-review allowlist.

## Denominators and uncertainty

For each policy and scorer, report counts by reached, scored round; mean,
sample SD (n-1; null for fewer than two), min/max, and paired gains only where
the same run has both adjacent scores. Negative revisions count only observed
paired gains below zero. Report paired first-to-last-scored and first-to-
critic-selected lift; do not substitute last observed when selected is unscored.
No forward filling or interpolation across stopping. Observed later normal
cohorts may be selection-biased; forced is separate. Acceptance flags compare
the writer-selected draft to the threshold 8 for each scorer; count all attempted
tasks as the primary denominator, with a separate scored-only rate and score
coverage. Report any-scored-round acceptance separately. Criterion-level
critic/judge agreement uses Batch 05's audited paired arithmetic.

For memory first-draft lift use ON minus OFF within each held-out task (only
scoreable pairs). Report all task rows, missing pairs, positive/zero/negative
counts, sample SD and mean for critic and judge separately. Descriptive paired
percentile bootstrap: resample observed pair differences with replacement,
4,000 replicates, pinned seed, sorted floor indices at 2.5% and 97.5%.
Null interval for fewer than two pairs. Ten pairs and scripted scores are not
population inference. Never assume improvement.

## Usage and monetary semantics

Each writer ledger retains every attempted search, model and embedding request,
reported (scripted or provider) units, reservations, safe statuses, and client
elapsed milliseconds. Per-round usage is allocated by actual node attempt IDs;
pre-graph retrieval and post-graph extraction/embedding are listed separately.
The independent judge ledger is independent for each draft and cost is summed
once per case. Per-arm writer totals count each writer run once. Cost is taken
from the checked operator price book and reported units, with search/embedding
breakdown, never from an invented price rate or an invoice claim. Unknown
usage keeps a conservative reservation but configured cost is null; a missing
judge grant is unscored, not a zero-price success. Writer/combined cost per
accepted answer divides by observed accepted writer-selected cases (critic and
judge denominators distinguished); a zero denominator or missing cost yields
null. Normal-vs-forced cost/acceptance difference is null without both measures.
Offline scripted tokens/credits are separate; actual cost and live latency
remain null. The Matplotlib resource panel uses cumulative scripted model
tokens in offline mode, labelled as such. Actual local attempt and writer/judge
wall timings are retained in raw records and separate timing report, and omitted
from byte-stable digests. Live attempt latency is client-observed, not server
internal time.

## Reproduction

```bash
cd self-critiquing-writer/project
uv sync --locked
uv lock --check --offline
uv run --locked pytest -q
uv run --locked python tools/probe_batch06.py --results-dir /tmp/day06-eval
python tools/audit_batch06.py
uv run --locked python tools/probe_batch06.py --live-preflight
# Pending, exit 2 without operator-reviewed live plan + authorization.
gzip -dc results/batch06-raw.jsonl.gz | head -c 1000
```

For complete fresh audit write pytest XML to the same results directory and pass
--results-dir. CI checks the plan, frozen snapshot, stable raw index, schemas,
report and machine-readable summaries against committed bytes (gzip decoded for
index), regenerates charts, independently audits raw evidence, arithmetic,
timing and leakage, and re-runs all earlier regression artifacts. Timings and
raw compressed bytes naturally vary between executions. The charts are checked
for successful generation and valid PNG dimensions, not cross-platform byte
identity; the chart input data is verified byte-for-byte.

## Live operator path (not executed)

The offline runner and preflight impose a socket-denying audit hook and never
dispatch external calls. The application also provides a separate trusted
operator Python API in experiment_live.py: make_live_plan, ExperimentAuthorization,
live_preflight, LiveExperimentSession.execute_next. The plan must use an exact
reviewed model/price basis including embedding rates, a judge model different
from the critic, exact tasks and budgets. No keys are recorded in the manifest.
Supply the reviewed actual plan and grants to the non-contacting CLI:

```bash
uv run --locked python tools/probe_batch06.py --live-preflight \
  --plan runtime/live-plan.json --authorization runtime/live-grants.json
```

The preflight checks source identity, task/slot/price/budget/role hashes, cap,
safe provider environment and credential presence, reporting blockers without
printing credentials. Configuration-ready is not an authorization to dispatch.
Grant each arm separately; each separate judge grant binds actual blinded
fingerprint, round, exact model request digest and its own cap/budget. The
session checks aggregate declared cents before dispatch, consumes the complete
approved slot maximum (even on failure), rejects replay and unreviewed slots,
requires actual acquisition in one initially empty namespace and the exact
operator-reviewed frozen snapshot before held-out ON. The underlying gateway
still verifies each exact operation before dispatch, including embedding and
search. Dynamic downstream requests not preapproved fail visibly; no automatic
grant minting, no automatic spend after a failure, no generic approval inherited
from writer to judge. Unknown/unapproved judge drafts receive explicit admission
rejection rather than estimated scores. Real acquisition/prompt-dependent
grants and independent human review require the operator. The session is a
single trusted-process bounded executor, not a durable distributed spend lock
or provider invoice control; do not reuse grants across sessions. The actual
live path and calibration remain Pending. Tests simulate the live gateway and
priced accounting with dummy transports/keys only.
