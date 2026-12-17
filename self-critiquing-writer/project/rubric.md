# Day 06 shared technical-writing rubric (version 1)

One rubric for the in-loop Critic, the independent Judge, and independent human reviewers. Score each criterion separately as an integer from 1–10. The five criteria have equal weight. Overall = sum / 5 (one decimal, increments of 0.2), calculated by code, not accepted as a model's unverifiable claim. Record both the per-criterion reason and the exact quote/span or absent requirement. Do not infer that an answer is correct simply because a citation exists.

| Criterion | 3 — weak | 6 — adequate | 9 — excellent |
|---|---|---|---|
| Correctness | Materially false or misleading core claims; key technical conditions missing. | Core concept broadly correct; one meaningful qualification or edge case remains inaccurate or ambiguous. | Core facts, conditions, version/scope and trade-offs accurate against relevant evidence; no material error identified. |
| Completeness | Several explicit must-cover requirements absent or only named. | Most requirements covered substantively; one important requirement incomplete or missing. | Every must-cover item addressed substantively, including practical trade-offs and evaluation where requested. |
| Clarity | Jargon or structure prevents the specified audience following the explanation. | Understandable main idea with some unexplained terms, unclear sequence, or weak examples. | Well-organized, audience-appropriate explanation; defines necessary terms, gives a concrete useful example and distinguishes similar concepts. |
| Evidence / citations | Major assertions lack credible support, citation IDs are invented, or citations do not support the claim. | Most key claims have relevant attributable evidence, but some links or claim-to-source mappings are incomplete. | Material factual claims are grounded in relevant credible primary docs; citation IDs and references resolve to retrieved evidence and uncertainty is explicit. |
| Concision | Repetitive, tangential or far over the length budget; essential message hard to locate. | Generally focused but some repetition, filler or unnecessary technical detail. | Within length limit, necessary detail retained, no significant repetition or irrelevant material. |

Interpolation: 1–2 = worse than anchor 3; 4–5 = between 3 and 6; 7–8 = between 6 and 9; 10 = all requirements of 9 met and no identifiable substantive improvement under the requested audience and budget. Use 10 sparingly; no automatic uplift from later round number, more words, more references, or more confident language. A correct absence/uncertainty is not a hallucination. Mark missing or unassessable evidence explicitly; if judge output is unavailable, report evaluation failed/Pending rather than inventing a numeric score. Any actual known fabricated citation or material factual error is documented and must be excluded from the final eligible-draft selector when the graph is implemented. No score overrides the validity of a citation or a privacy/budget guard.

## Critique and stopping rules

- Critic uses same anchors but a distinct role prompt from the Actor; every issue cites a verbatim span of the draft (for omissions, quote the nearest relevant passage and name the omitted must-cover item). Do not invent quotes.
- Each issue identifies its criterion, affected requirement or claim, and concrete proposed fix. Searches target gaps, not unspecific requests for improvement.
- Draft body maximum 700 words; reference list excluded only when it is a separate verified references list. A successful draft must not rely on fabricated references.
- Round 0 initial draft; up to three revisions (1–3). Quality threshold 8.0 on the critic's calculated mean. If a prior critique exists and current minus previous mean is below 0.3, terminate for diminishing returns (includes negative). The next quality check uses priority: valid quality threshold, diminishing returns, cap; separate hard failure/budget guard can stop at any stage. The best eligible draft is preserved with its actual round and the stop reason.
- Independent Judge uses the same rubric after a run; never writes lessons, drives revisions, controls stop conditions, or sees critic scores, revision index, memory arm, or expected outcomes. Present drafts in blinded randomized order and retain a mapping separately. Calibration/evaluation failures are distinct from writer failure.
- Score reporting: accepted-by-loop uses critic threshold; accepted-by-independent-judge is its own threshold and denominator. A missing score is null, not 0 or a pass.

## Human calibration protocol (planned for Batch 05)

1. Select ten distinct drafts without reading Judge ratings; sample a diversity of topics, lengths and actual quality, predeclare selection and anonymize arm/round.
2. Give a human reviewer the original task, audience, must-cover requirements and attributable evidence plus this exact rubric. Record 5 integer scores, per-criterion notes, draft fingerprint, rubric version, reviewer pseudonymous ID and timestamp; no personal details in public files.
3. Have the independent Judge score the same blinded drafts separately. Freeze prompts, models and rubric; record exact configurations and genuine raw outputs. Do not tune and evaluate on the same labels without labeling that exploratory.
4. Report number valid paired ratings, mean absolute error (MAE) across paired criterion scores, exact agreement and within-one-point agreement with denominator 5 × valid complete pairs; overall-score MAE separately. Rank correlation only where sufficient variation and valid pairs exist; document ties and small sample uncertainty. No single inflated agreement percentage.
5. If ten actual human-scored drafts are not available, mark calibration **Pending**; scripted test labels can validate calculations only, never represent human agreement. No human labels generated by the assistant.

Evaluation protocol version, pricing source, model versions, corpus snapshot, failures and sample counts must accompany later claims.
