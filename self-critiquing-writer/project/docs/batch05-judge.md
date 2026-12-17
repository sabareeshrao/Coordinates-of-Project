# Batch 05 — Independent judge architecture and operating guide

## Evaluation boundary

1. Run the actual LangGraph writer, retaining every draft, critique, evidence
   registry entry, round history, selection, stop reason and writer usage.
2. For a selected draft, prepare a case from the completed, gateway-validated
   result. Structural equality permits a Pydantic-revalidated result wrapper,
   but modified results are rejected. Enforce original case word limits,
   source identities, exact citation spans and evidence availability as of
   that draft's round.
3. Canonicalize only the question, audience, must-cover requirements, word
   budget, draft title/claims and sorted cited evidence. Round is normalized
   to zero for evaluation; original round and task/split IDs are not serialized
   in the judge's user message. Hash the canonical payload (SHA-256); the seeded
   opaque case ID and private operator mapping retain original identities.
4. Use the independent protocol with a separate configurable model (default
   scripted-independent-judge-v1), fresh gateway and independent budget/ledger.
   The judge-only gateway binds the exact request digest and disallows other
   roles, search and embedding. The ordinary writer gateway rejects independent
   judge calls. Live mode requires a different model from the writer's critic,
   reviewed settings/pricing and explicit exact-request approval; there is no
   inherited authorization from a writer run.
5. Validate a fixed rubric version and hash, five integer scores and five
   ordered criterion notes. Each note includes rationale, an exact quote or
   an exact missing requirement, cited evidence IDs and support status. The
   mean is computed, never taken from an unchecked model overall. A citation
   match proves text grounding, not truth or entailment.
6. Store the rating, safe status, raw validated criterion scores/notes, model
   spec, case/request/configuration/rubric fingerprints, provenance and
   independent usage. Bad schema, grounding, admission or budget outcomes are
   visible and unscored; untrusted invalid response text is not persisted.
   These outputs never return to the writer route, selected draft, reviewer
   memory or lesson extractor.

The probe creates twenty cases from actual offline graphs for T11–T20. Before
any scoring, select T11 round 0, T12 round 1 and so on, one case per task with
alternating rounds. Shuffle with the recorded seed. Independent single-draft
requests avoid showing other drafts, critic scores or labels to the judge.
For the ten worksheet cases compare the primary pass, a repeat in the same
relative order and a reverse-order schedule. The effect tested is schedule
order and repeatability; not position inside a multi-draft prompt.

## Human protocol

Open the shared [rubric](../rubric.md) and [blinded worksheet](../results/batch05-human-worksheet.md).
Do **not** inspect the private mapping, primary judge ratings or comparison first.
The source mapping in this public synthetic repository supports operator audit
rather than cryptographic secrecy. Use an independent reviewer and record only
a pseudonymous ID. Exact case ID and SHA-256 fingerprint must match the worksheet.

```bash
cd self-critiquing-writer/project
mkdir -p runtime
cp results/batch05-human-labels-template.json runtime/human-labels.json
# Human reviewer completes runtime/human-labels.json independently.
uv run --locked python tools/calibrate_batch05.py --labels runtime/human-labels.json
```

For each row, use the existing immutable identity fields, a reviewer ID matching
R- plus 6–16 uppercase alphanumeric characters, an ISO-8601 timestamp with
timezone, and true for independent_review only if accurate. Enter five integers
from 1 to 10 and complete the five notes. Exactly untouched template rows remain
unlabeled; partial entries, duplicate/unknown cases, invalid rubric hashes and
invented quotation/evidence references fail. See the generated
[JSON schema](../results/batch05-human-label-schema.json). Real ratings are
supplied separately through --ratings (JSONL of JudgeRecord or JudgeRating);
the CLI uses only worksheet case IDs and validates identity and notes.
Keep real reviewer data local in ignored runtime paths.

Attestation records a human's claim; the software cannot establish identity by
itself. Calibration is Complete only with ten validated independent human
labels paired with ten successful provider-reported results from the same
judge configuration. Scripted fixtures can test the arithmetic, never qualify
as calibrated human judgments. Partial inputs or absent live scores remain
Pending with null final calibration metrics.

## Metrics and denominators

For paired case i, five criterion scores are C(i,k) and J(i,k). On N scoreable
pairs, criterion MAE = sum of absolute errors / (5N); per-criterion MAE divides
each criterion's errors by N. Exact and within-one rates respectively count
errors equal to zero and at most one, divided by 5N. Overall MAE is the mean
absolute difference between the two five-criterion means. Spearman is Pearson
correlation of overall average ranks, using arithmetic average ranks for ties.
Return null for fewer than three pairs or zero rank variance. These are
descriptive metrics, not evidence of causality, significance or population
precision.

Each draft also retains the signed judge-minus-critic mean and separate
acceptance flags (mean >= 8). Missing/unscored ratings are not accepted and
are not included in paired agreement. Writer cost is counted once per writer
run, not repeated for each of its drafts; independent judge cost is summed
separately. Cost per judge-accepted draft is null when cost is missing or the
acceptance denominator is zero. Offline fixture usage is not a real invoice.
Live reported tokens and configured price estimates are separate from actual
billed costs. Deterministic capture removes elapsed time, not operational
ledger timing.

## Local checks

```bash
uv lock --check --offline
uv run --locked pytest -q tests/test_batch05_judge.py
uv run --locked pytest -q
uv run --locked python tools/probe_batch05.py --results-dir /tmp/day06-b5
python tools/audit_batch05.py
uv run --locked python tools/calibrate_batch05.py
```

The committed records are explicit provider-free synthetic regression evidence.
The network-denying probe, independent arithmetic/provenance audit, and
locked test suite validate processing and isolation; mock SDK tests verify live
request shape/admission without sending an external request. The CI regenerates
the artifacts and checks bytes as well as all previous batch probes. The real
experiment runner and measured live quality/cost remain Batch 06 scope.
