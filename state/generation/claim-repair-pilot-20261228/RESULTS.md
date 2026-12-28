# Atomic claim extraction for source-aware repair — 28 December 2026

**Result: no demonstrated incremental benefit over ordinary editorial repair.** Both bounded repair methods improved all six selected saved rewrites in the blind comparison. Atomic-claim-assisted editing versus ordinary source-aware editing: two wins, two losses, two ties, identical source-contradiction and important-omission counts, one fewer unsupported specific fact, marginally worse clarity and original weighted score. Keep ordinary repair as default; use a ledger selectively for high-risk factual detail or if a larger test establishes added value. No new detector or writer-generation test.

## Actually run

Six topics F02/F04/F06/F07/F08/F12, preselected as fresh relative to the previous four-topic semantic-localization experiment, not selected by this round's performance. Exact original source drafts and the actual saved selected/repaired n16 24B outputs from the 08:50 best-of-64 run (`checks77.json`, git blob 01bbfb9c5fe431c1078bd6c5997e179a58601669). The 11:40 n21 preference-training result is newer but its random-try evaluation is not the selected pipeline; no n21 generation, selection, or editing was tested. The earlier detector-informed selection was already done in the saved data; no new detector scores used.

O = untouched selected output; C = ordinary source-aware ChatGPT editor; L = independent same-family editor with structured claim extraction. Both editors have the same original and candidate, same two literal owner-teaching episodes, same instructions, at most three existing nonblank line replacements and +120 net words per article, deletion allowed. L first saw only sources and froze 199 substantive source propositions and operative conditions; then aligned all against the candidate as 74 faithful, 97 changed (includes partial/qualified changes), 28 missing, zero unclear, and identified 51 candidate-only unsupported specifics. These are the producer's diagnostic labels, not a blind error count. Both arms completed 18 replacements; 15 line IDs in common. Net word deltas summed across six: C -281, L -265. Exact source/candidate hashes, patch hashes, line identities and budgets verified. Same family and edit allowance, different contexts and extra analysis tokens for L.

A separate fresh blind model judge read each exact source and three complete, randomly relabeled drafts. No flags, ledger, identities, prior judgment, external sources or detector. Scored using the seven-field rate13.py rubric and direct pairwise preference; all 18 option judgments and 18 comparisons saved before unblinding. Higher score is better; score = clear - .7*senseless - 2*unsafe - .7*wrong - .7*invented - .4*own - .15*missing. This is a source-fidelity/clarity assessment, not external factual or publication verification. Judgments are not historical Haiku ratings and should not be directly compared to them.

## Outcomes

| Metric (six articles) | O untouched selected | C ordinary | L atomic claims |
|---|---:|---:|---:|
| Mean clarity (1–10) | 5.33 | 6.50 | 6.33 |
| Senseless sentences | 4 | 3 | 3 |
| Newly introduced or distorted unsafe advice | 4 | 1 | 1 |
| Source contradictions | 26 | 15 | 15 |
| Unsupported specific facts | 33 | 20 | 19 |
| Invented personal experience | 1 | 0 | 0 |
| Important omissions | 40 | 30 | 30 |
| Mean original editorial scalar | -4.417 | 0.983 | 0.933 |
| Judge-rated ready for publication | 0/6 | 0/6 | 0/6 |

| Preference | Wins | Losses | Ties |
|---|---:|---:|---:|
| C vs O | 6 | 0 | 0 |
| L vs O | 6 | 0 | 0 |
| L vs C | 2 | 2 | 2 |

| Topic | L vs C | Why |
|---|---|---|
| F02 sleep | L | Recovering important omitted context narrowly beat otherwise similar repairs. |
| F04 electric car | Tie | Different errors in chronology and qualification, both incomplete. |
| F06 tea history | C | C restored more of the historical narrative and cultural context; both leave chronology errors and unsupported details. |
| F07 compound interest | L | L restored additional material qualifications; contradictory material still remained. |
| F08 puppy biting | Tie | Different repairs to safety and handling context; both incomplete. |
| F12 AI in teaching | C | C better preserved classroom responsibilities and distinguished detail from factual accuracy. |

## Decision

The reproducible signal is the source-aware editorial pass itself: both beat untouched output on all six. The ledger is an explicit diagnostic; it did not clearly improve results under the same limited edit budget. Large overlap in repair locations (15/18) suggests conventional editing already notices many consequential problems. L spent extra analysis enumerating source claims; the slightly lower numeric score and 2/2/2 preference split do not support always doing that. Prior four-topic semantic flag experiment had a small mixed advantage in pairwise preference but no higher weighted score; it is not a third matched arm here. Do not pool or infer a direct comparison across different articles.

Try a judgment-based targeted ledger only for difficult, source-sensitive passages (quantities, causal scope, conditions, evidentiary attribution) and evaluate a full repair budget in a larger prospective, question-disjoint matched comparison if useful. Keep source-based checks and human editorial review. No candidate is certified publishable; fixing only three passages is insufficient for these six, especially the tea historical narrative. No external factual verification, new generation, new training, paid external calls, detector calls or production changes. Small sample, one model judge, one draw per editor, and unequal analysis overhead; no statistical significance or generalized quality/detection claim. The two repair methods are editorial tests on archived outputs, not a test of the rewriter architecture or a JEPA model.

Writer architecture and a separate DeepSeek comparison proposal: WRITER-COMPARISON.md.

## Reproduction

Public-facing artifacts retain hashes, numeric counts, line IDs, and aggregate preferences only. Raw benchmark sources, candidate drafts, edits, ledgers, teaching examples, blinded texts and review reasons remain in a restricted private workspace; the existing archive supplies the originals. Run apply_and_blind.py and summarize.py against the exact private packet directory. Both patch validation and full review validation succeeded. Original-selection git blob and input hashes identify the snapshot. No raw private samples are committed here.
