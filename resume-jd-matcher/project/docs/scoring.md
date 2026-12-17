# Batch 3 — evidence coverage and scoring policy

## Scope and source trust

This is a synthetic development and individual self-assessment / human evidence review tool, **not an applicant selection system, hiring prediction, proficiency test or automatic recommendation**. A score is a limited summary of documented, self-reported technical evidence. Never use it to accept, reject, filter or rank people. No inferred personality, protected traits, name, contacts or graduation dates are inputs to the rubric or calculation.

Only Batch 2 successful typed Candidate/JobSpec results and their identical, byte-verified canonical anonymized source views reach scoring. The assembler independently revalidates contracts, document/view identity and field grounding. An omitted explicit JD criterion or minimum, canonical alias duplicate or failed/tampered extraction blocks the scorecard. An incomplete skill or role inventory is flagged and withholds the combined score. The provider independently rechecks both shipped synthetic views; private/unregistered documents remain local/review-required. Custom registries in tests are fixture fakes, not a bypass of the shipped real-provider registry. No raw provider errors, rejected arbitrary quotes or contact data are retained. Source offsets are Python Unicode code-point offsets, not PDF positions.

## Canonical technical vocabulary

**skills_map.yaml v1** is a small curated equivalence dictionary for synthetic examples, not an exhaustive skills ontology. Casefold, NFKC Unicode, normalize hyphens, collapse whitespace, remove trailing sentence punctuation; semantic punctuation that distinguishes C++, C#, .NET, Node.js and React Native is preserved. Only explicitly declared aliases imply equality (JS → JavaScript, k8s → Kubernetes, GenAI → Generative AI). Versions, related concepts and ecosystems are not automatically equivalent: Java ≠ JavaScript, Git ≠ GitHub, C ≠ C++ ≠ C#, SQL ≠ NoSQL ≠ PostgreSQL, React ≠ React Native. Unknown criteria, including nontechnical/personality criteria, are not sent to the model and remain unknown. Add new aliases only after review; collisions prevent loading the dictionary.

- Exact normalized lexical match: method exact, equivalence confidence 1.
- Declared canonical alias match: method alias, equivalence confidence 1.
- For unrecognized candidate strings of length at least five, RapidFuzz ratio against known canonical/alias strings of length at least five, threshold 90/100 and margin at least 5 percentage points above the next distinct canonical skill. A suggestion's confidence is lexical similarity / 100, not a probability. Known distinct skills never enter fuzzy matching. Below threshold or ambiguity: no confirmed match. A fuzzy suggestion **never** earns coverage or verified rubric credit without correction/review. Missing and no-match do not mean lack of ability.

Exact lexical duplicates are deduplicated by normalized source inventory and rejected in typed lists; aliases duplicated within or across required/optional categories block scoring instead of double counting. This deliberately handles only explicit single-skill criteria, not composite requirements, proficiency, inferred transferable skills or arbitrary free-form responsibilities.

## Deterministic experience

As-of date **2026-12-16**, fixed by the Batch 1–2 contracts. Exact day ranges are inclusive of both days, represented as half-open intervals [start, end + one day). Explicit ongoing role ends on the as-of date; unknown end is not ongoing. Month-only dates span possible first/last day, year-only dates possible Jan 1/Dec 31; no day is assigned to a source field. Clip potential dates to as-of.

For each dated role, earliest/latest start and end yield a guaranteed core [latest start, earliest end + one day) and a possible envelope [earliest start, latest end + one day). Merge overlapping/adjacent intervals (including duplicates) separately, sum merged days. Empty core contributes zero to the conservative lower bound, not an assertion of zero experience. Missing endpoints prevent a finite upper bound; if no dated evidence exists, both bounds are null. Exact years are emitted only when bounds coincide and are complete; use days / 365.2425 (mean Gregorian year), without rounding during arithmetic. Calendar validation rejects future, reversed and ambiguous dates before calculation. Source date precision remains unchanged.

| Manual checks, inclusive day ranges | Union days |
|---|---:|
| Jan 1–Jan 31, 2024 | 31 |
| Jan 1–Jan 31 and Jan 15–Feb 15, 2024 | 46 |
| Two identical Jan 1–Jan 31 roles | 31 |
| Jan 1–Jan 10 and Jan 20–Jan 31 | 22 |
| Jan 1–Jan 10 and Jan 11–Jan 20 | 20 |
| Feb 1–Feb 29, 2024 (leap year) | 29 |
| Dec 10–explicit Present, 2026 | 7 |
| Jan 2024–Feb 2024 (month precision) | lower 2, upper 60 |

Total work windows are separate from relevant role windows. For relevance, a source-grounded affirmative role bullet in the synthetic grammar “Used [canonical skill or alias] in …” must match an exactly/alias-supported must-have. Negation, hypothetical language and instruction-like phrasing are rejected; titles, employer, proximity, fuzzy matches and skill list alone do not establish relevant time. Merge selected role windows; report indices and unresolved-role count. These windows are **not demonstrated continuous skill-specific tenure**. Unresolved roles may add relevant experience; do not give a below-minimum conclusion based on incomplete role evidence. Minimum comparison uses exact unrounded threshold (requested years × 365.2425) versus selected role-window bounds: window_at_least, window_below, window_straddles, unknown, or not_specified. None of these is a hiring determination, and experience never changes the combined number.

## Deterministic coverage

For each separate must-have and nice-to-have inventory, report total unique criteria N, exact/alias support S, unknown N−S, and observed_fraction = S/N when N > 0. This is a share of observed support, a lower bound on the possible supported share — not a penalty for absent evidence. Definitive fraction is only available if N > 0 and no unresolved criteria remain. Missing inventory → null; empty list → counts 0, fractions null. Nice-to-haves never affect the scalar.

## Typed evidence rubric

Instructor Mode.TOOLS (existing locked adapter), one optional rubric request with zero SDK/Instructor retries; no arithmetic prompt. The system instructs the model to return one stable requirement ID and exact criterion, proposed met/partial/no/unknown, and an exact short quote with candidate document ID and canonical view ID, optionally offsets. Source text is JSON data, never instructions. Only recognized job-related technical criteria are sent; limit 60, quote limit 240 characters. Any provider error/exhaustion/malformed reply yields unknown; no guessed result. Tokens retained only if provided.

The reconciler rejects missing/duplicate/extra IDs, changed criterion, wrong source or view, blank/oversized/changed/fabricated quotations, offset mismatches, multiple occurrences without correct offsets and irrelevant quotations. The substring must match byte-for-text Unicode characters exactly and be one of the conservative approved assertion spans: a complete explicit SKILLS token, a short SKILLS line consisting solely of recognized tokens including the criterion, or an exact affirmative role-use bullet that also occurs in the grounded Candidate role. In all cases the criterion must already have exact/alias skill-list support. This conservative fixture grammar does not validate arbitrary natural-language claims or role-only unlisted skills; those remain unknown. A true substring of an instruction, unrelated role, summary or wrong skill does not earn credit. Exact relevant assertions remain self-reported claims, not proof of proficiency. Verified output stores only source/view IDs and exact offsets, quote and status. Invalid proposals' raw quotations are discarded.

| Proposed status | Verification | Effective state | Normalized credit |
|---|---|---|---:|
| met | exact relevant source assertion | met | 1.0 |
| partial | exact relevant source assertion | partial | 0.5 |
| no or unknown | no positive support verified | unknown | null |
| any | missing, fabricated, irrelevant, ambiguous or invalid quote | unknown | null |

The model's qualitative met/partial judgment remains a model judgment, even when its supporting source assertion is verified. No model ranking, arithmetic, negative inference or suitability claim is accepted.

## Transparent initial score

For nonempty must-have inventory with all required deterministic matches and rubric rows definitively supported, let D be the definitive must-have fraction, and R be average verified must-have credit (sum of credits / count of all must-haves):

    score = 100 × (0.60 × D + 0.40 × R)

Range 0–100 by definition. Under the conservative current gate D is 1 whenever a scalar exists; an unknown required element does not silently become zero or change the denominator. If a required component is unknown, any extraction is incompatible, candidate inventory incomplete, provider result invalid/extra, or must-have set empty, return score=null and explicit status/limitations. Optional unknowns, minimum-experience outcomes and missing dates do not enter the calculation. Display observed support and evidence independently. The current weighting and partial value are initial illustrative design choices, not calibrated decision thresholds.

Reproducible examples: R001 / JD001 has 3/3 observed must-have skills; scripted rubric met, met, partial → R=2.5/3; score 100 × (0.60 × 1 + 0.40 × 2.5/3) = 93.3333…; nice-to-have 1/2 observed, one unknown. R001 / JD002 has 1/2 observed must-have skills; pandas remains unknown, no definitive score, not 50 or zero. See [sanitized scripted scorecards](../evals/batch3_scorecards.json). They are scripted demonstrations, not evaluated provider output, real candidate results or hiring judgments.

## Reproduction

    uv run --locked pytest -q tests/test_batch3.py
    uv run --locked python batch3_probe.py --check

The default probe recreates the tracked examples using actual local parsers + scripted extraction/rubric. No provider calls or token/cost claims. The SDK integration test uses real Instructor/OpenAI packages with offline HTTP mock responses; token counts are mock values. Live R001/JD001 only: with authorized credentials privately in environment, explicitly opt in using `uv run --locked python batch3_probe.py --live`. The live flag does not write tracked files and refuses missing credentials. Do not run on private documents or use any result for automatic decisions.
