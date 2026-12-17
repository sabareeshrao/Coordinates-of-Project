# Day 06 Batch 05 — Independent judge and human calibration

**Local acceptance: PASS for Tasks 33–40 (offline implementation gate).**
All eight tasks implemented and verified. Actual human labels and real provider
scores are **Pending**; this is not a claim of completed empirical calibration.

| Task | Status | Implementation and acceptance evidence |
|---|---|---|
| 33 Independent role, prompt and configurable model | Pass | [judge.py](project/src/technical_writer/judge.py), [prompts.py](project/src/technical_writer/prompts.py), [providers.py](project/src/technical_writer/providers.py): evaluate a completed writer run via a fresh request-bound judge-only gateway, distinct default model, explicit live config/admission and separate ledger. The writer and extractor cannot invoke the independent protocol. Mocked actual SDK verifies structured judge request under exact approval. |
| 34 Same five criteria and grounded rationale | Pass | [judge_contracts.py](project/src/technical_writer/judge_contracts.py): five strict integer 1–10 scores, calculated mean, ordered criterion notes with rationale, verbatim draft quote or exact omitted requirement and cited-evidence references/status. No automatic entailment or factual verification claimed. |
| 35 Blinded raw scores, validation and provenance | Pass | [cases](project/results/batch05-cases.jsonl), [records](project/results/batch05-judge-primary.jsonl) and [operator mapping](project/results/batch05-blind-mapping.jsonl): seed-shuffled opaque IDs, immutable canonical payload and fingerprints, distinct raw criterion scores/notes and rubric/config/request identity, explicit outcome and provenance. Only evidence cited and available at the original draft is supplied. Invalid replies are excluded from scoring; safe failure metadata retained without unsafe raw text. |
| 36 Ten-draft human worksheet and input schema | Pass for worksheet/schema, real labels Pending | [worksheet](project/results/batch05-human-worksheet.md), [blank template](project/results/batch05-human-labels-template.json), [schema](project/results/batch05-human-label-schema.json), [calibration.py](project/src/technical_writer/calibration.py): one draft per held-out task, declared alternating initial/revised choice and blinded shuffle before judging; exact case/rubric identity, reviewer pseudonym, timezone timestamp, explicit independent attestation, five scores and grounded notes. Partial/invalid rows fail; exact blank rows count as no label. |
| 37 Agreement metrics | Pass | Strict paired arithmetic: criterion/per-criterion MAE, exact and within-one counts/rates, overall MAE, Spearman with tie-average ranks and undefined correlation for tiny or constant samples. [Tests](project/tests/test_batch05_judge.py) include hand-computable metrics, ties and null handling. |
| 38 Critic/judge discrepancy and cost | Pass offline | [judge_metrics.py](project/src/technical_writer/judge_metrics.py) preserves raw pairs, signed gap and independent threshold flags; counts unique writer runs once, separate judge costs and null-safe cost per judge-accepted draft. No feedback to graph, stop reason, selected draft or lesson store. Actual costs remain null. |
| 39 Repeatability, scheduling order and holdout | Pass offline | Ten matched repeated calls and ten reverse-scheduled calls, comparing exact request/configuration identity and score drift. Each request is single-draft and isolated. No evaluation labels, critic scores, round IDs or mapping enter writer/extractor or judge prompts; ten held-out tasks are not acquisition tasks. These tests do not claim pairwise prompt-position or live model bias measurement. |
| 40 Tests, reproducibility, absent-human status | Pass | [78 new tests](project/tests/test_batch05_judge.py), [414 total passing](project/results/batch05-pytest.xml), [independent audit](project/results/batch05-audit.json), [calibration report](project/results/batch05-calibration.json), and CI regenerating and comparing 12 deterministic artifacts plus all earlier probes. |

## Executed results

- 10 completed held-out writer graphs, 20 independently scored draft cases.
- 40 scripted writer model attempts and 40 scripted searches; 20 primary,
  10 repeated and 10 reverse-order scripted judge attempts.
- Scripted critic threshold: 3/20; independent scripted judge threshold: 0/20.
  Criterion MAE 1.05 across 100 scores; 27/100 exact, 71/100 within one point;
  overall MAE 0.85. These are fixture arithmetic checks, not writing-quality evidence.
- Repeat and reverse-schedule comparisons both 50/50 exact (10 cases x 5
  criteria), zero drift. Deterministic fixture behavior is expected; this
  does not establish live-model repeatability.
- 414 pytest passes (336 inherited + 78 new), independent stdlib audit PASS.
  No dependency or lock changes.
- Zero real provider calls; zero human labels, zero genuine calibration pairs;
  live cost and empirical calibration metrics null.

## Next steps and limitations

The human reviewer should read the [rubric](project/rubric.md) and worksheet
without opening the ratings or source mapping. Complete a local, ignored copy
of the blank template with genuine independent judgments. The mapping is
separate for workflow blinding, **not cryptographically secret** in this public
synthetic repository. Human attestation can be validated structurally but cannot
prove a person's identity or independent behavior. No human scores are invented.

Live judging requires distinct reviewed model configuration and exact request
authorization with a separate ledger. Actual live human–judge agreement is
reported only when ten attested human labels and ten provider-reported ratings
from one configuration are available. A mocked transport test is not live evidence.
No provider credentials or actual expenditures assumed.

See [detailed architecture, formulas, and reproduction](project/docs/batch05-judge.md).
The project catalog, baseline, rubric, locks, prior evidence and other projects
remain unchanged. Next: **Batch 06 Tasks 41–48 — Evaluation and measurement.**
