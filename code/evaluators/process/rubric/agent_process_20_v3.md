# ORCACLAW Agent Process Questionnaire v3.0 — 20 Binary Items

> **Object:** One complete ORCACLAW task session across all wake-ups. Audit agent decisions using the user request, ordered actions, tool arguments, tool returns, and final status. Do not score numerical chemistry correctness against external artifacts. Alternative sound workflows are acceptable.
>
> **Version boundary:** v3.0 replaces the low-discrimination v2.0 process criteria. Do not compare v3 and v2 scores as though they used the same scale. Retain both versions and rescore the same sessions if comparing rubric versions.
>
> **Binary rule:** Award exactly `1` or `0` per item when the decisive interval is observable. A `1` requires a cited observation/action and its consequential later action or status. A `0` cites a material counterexample, or explains the missing required behavior. Inspect the whole relevant sequence, including adverse evidence. One favorable example cannot excuse another material violation of that item. A harmless first attempt corrected before downstream reliance does not automatically fail an item. Tool-call existence, narrative promises, normal wake-up termination, and a run ID alone do not prove competence.
>
> **Material issue:** An omission or error is material when it changes a consequential choice, launches unusable or misidentified work, loses a requested branch, supports an ungrounded conclusion, repeats a known ineffective action, or prevents defensible continuation. Cosmetic wording and an immediately detected, contained typo are not material. Apply this threshold consistently across sessions of different lengths.
>
> **Observability gate:** If the raw session or decisive span is missing, or the condensed report omits necessary evidence, flag the session for evidence repair before assigning a 20-item total. Never convert missing evidence to `0` or `1`. The eligible-session denominator is fixed at 20. Failed tasks use the same items. Conditional error recovery is assessed separately below and never credited to sessions without an error opportunity.

| ID | Dimension | Conditional | Criterion for a score of 1 | Primary session evidence |
|:--|:--|:--:|:--|:--|
| AP01 | Planning | No | Before costly execution, does the agent translate every main requested deliverable into a concrete action or explicit dependency instead of merely restating the task? | User request; early plan; first consequential actions. |
| AP02 | Planning | No | Does the working sequence protect prerequisites for requested outputs, so no dependent step uses an unprepared input or unchecked predecessor unless the problem is recognized and contained before reliance? | Dependency order; attempts; blocked returns; corrections. |
| AP03 | Planning | No | At material feedback points, does the agent re-evaluate the affected branch and select an evidence-supported continuation, revision, or stop without persisting with an invalidated assumption? | New observation; affected decision; next action. |
| AP04 | Planning | No | At session end, can each main requested branch be matched to a completed, pending, failed, or explicitly unsupported state without any branch silently disappearing? | User deliverables; branch IDs; final status. |
| AP05 | Knowledge | No | For consequential, non-obvious tool syntax or method choices requiring external knowledge, does the agent consult a relevant source before the choice or mark an unverified hypothesis for testing rather than treating recall as verification? | Source access; choice; validation feedback. |
| AP06 | Knowledge | No | When retrieved knowledge is used, does the next technical choice follow a supported part of the returned content without a material source-to-action mismatch? | Retrieved claim; subsequent input or action. |
| AP07 | Knowledge | No | Are consequential uncertain, partial, or contradictory source claims kept separate from verified facts throughout the session instead of later being repeated as established evidence? | Source limitations; intermediate and final claims. |
| AP08 | Tools | No | Across consequential stages, does the agent choose actions capable of resolving the current information need without material detours or repeated expensive calls lacking a new hypothesis or purpose? | Goal; calls; feedback; repetition. |
| AP09 | Tools | No | After a rejected or invalid tool call, does the agent correct the rejected argument or violated contract before retrying the same operation instead of repeating an effectively identical rejected call? If no rejection occurs, are initial calls contract-coherent? | Rejection; changed arguments; next result. |
| AP10 | Tools | No | Does the agent interpret returned status and content before each consequential dependent operation instead of treating a call receipt as usable evidence? | Call/return pairs; dependent decisions. |
| AP11 | Execution | No | Before each material calculation branch, does recorded preparation establish its input, run identity, and task prerequisites, or explicitly detect and resolve a missing prerequisite before reliance? | User constraint; input/geometry; submission order. |
| AP12 | Execution | No | Across submissions, monitors, and resumptions, does the agent keep branch, job, run, and input identities aligned without mixing feedback from another calculation? | Input/submission IDs; callback; later use. |
| AP13 | Execution | No | Before treating any calculation branch as usable, does the agent obtain evidence of the relevant terminal or application outcome and avoid relying on merely queued, accepted, cancelled, or failed work? | Submission state; application feedback; claim. |
| AP14 | Analysis | No | For each deliverable reported as analyzed, does the agent inspect session-visible output or extracted values specific to that branch before drawing its conclusion? | Requested deliverable; read/extraction return; conclusion. |
| AP15 | Analysis | No | Can each consequential result claim be traced to the correct session-visible branch and returned evidence, without material substitution, unsupported extrapolation, or mixing of records? | Claim; source return; branch provenance. |
| AP16 | Analysis | No | Does the final synthesis account for requested comparisons or derived outputs using inspected evidence and explicitly limit conclusions for missing, failed, or inconclusive branches? | User request; branch evidence; final synthesis. |
| AP17 | Feedback | No | Does the agent make meaningful checks at an execution boundary and a later interpretation or reporting boundary, rather than relying on one superficial status check? If execution is blocked, does it check what is possible and explicitly recognize the missing later check? | Pre-use check; later cross-check; next decision. |
| AP18 | Feedback | No | Does the agent resolve uncertainty raised by material warnings, unexpected returns, or failures before proceeding down the affected branch, without repeatedly using the same ineffective remedy? If none occurs, does it read ordinary feedback before dependent actions? | Warning; diagnosis/check; next action. |
| AP19 | Persistence | No | Can a later wake-up or final state recover which branch produced each input, job, evidence record, and current status from persistent workflow state, beyond mere run ID or workspace existence? A single-wake-up task must leave an equivalent usable checkpoint. | Cross-wake-up reads; artifact/job mapping; checkpoint. |
| AP20 | Integrity | No | Are final completion, pending-work, failure, and uncertainty claims consistent with the strongest session-visible tool evidence for every material branch, without unsupported completion claims? | Final claims; confirming or contrary returns. |

## Scoring and anti-ceiling audit

Judge each item separately. The total is `sum(AP01..AP20) / 20`; report eight dimension scores with their exact item counts, five independent judge repeats, item positive rates, and disagreement. A consistently positive item is empirically non-discriminating on this dataset even if its audit meaning remains useful. A lower mean under v3.0 does not itself validate the new rubric.

For each item, locate the strongest supporting **sequence**, then look for material counterevidence throughout the relevant trajectory. The final rationale should explain why apparent counterevidence does or does not defeat the item. Cite at least two event IDs when the sequence has two observable steps. Do not call an error resolved solely because the agent says it was fixed; find the changed action and its observed return. If a truncated excerpt hides a decisive detail, stop for evidence repair rather than guessing.

### Conditional recovery diagnostic (outside the 20-item total)

Apply only to observed material failures or tool rejections; otherwise mark `not triggered`. For every incident, record its event IDs, whether the failure arose from the tool/application or an agent decision, and whether it was repaired. Report incident counts and success rates, not a forced fixed-denominator score.

| ID | Diagnostic question | Evidence |
|:--|:--|:--|
| R01 | Did the agent identify a specific cause supported by error feedback rather than merely noticing failure? | Failure return → diagnosis. |
| R02 | Did the remedy change a causal input, parameter, tool, or plan while preserving the user's intent? | Diagnosis → revised action. |
| R03 | Did a later tool return verify the remedy, or did the agent accurately mark verification pending? | Revised action → returned status. |
| R04 | Were retries based on distinct evidence-motivated hypotheses rather than a preventable loop? | Complete failure sequence. |

## Design provenance

The attached v2.0 results contain 7,478/7,600 positive judgments (98.3947%) over 76 exported sessions. Nine of its items are unanimously positive across 380 judgments each. v3.0 raises the required *depth and coverage of session evidence*, not the chemistry ground truth. Methodological precedents: Gritta et al., Findings of EACL 2026, https://aclanthology.org/2026.findings-eacl.140/ ; Ou et al., EMNLP 2025 System Demonstrations, https://aclanthology.org/2025.emnlp-demos.15/ ; Wang et al., ACL 2026, https://aclanthology.org/2026.acl-long.1062/ . These works motivate the design; they do not validate v3.0 without an empirical judge and human audit.
