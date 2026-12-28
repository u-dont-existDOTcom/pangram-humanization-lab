# Would a latent prediction model help AskRigor?

**Hypothesis, not tested here:** more plausible benefit in research planning and evidence-gap triage than in verifying an answer against a source.

AskRigor already has a planning seam (`apps/research-mcp/src/research-planner.ts`, release record `docs/audits/2026-11-13-research-planner-production-release.md`), advice-only draft review (`research-reviewer.ts`, 2026-11-13 review release), mandatory rule checks in `finalize_research`, and a caller-owned reading route (2026-11-15 release). The 2026-12-07 account-ceilings plan distinguishes configured planner modes and keeps spending/production settings owner-controlled. These are actual architecture seams, not claims that the model is currently deployed or that a specific mode is live.

## Smallest meaningful experiment

Use consented, archived question-by-question research records, exact source excerpts/receipts, existing task menus, and independently built answer keys that identify important benefits, harms, alternatives (including doing nothing), and restrictions. Never give an answer-key item to the planner for a validation question. Train on other question families; hold out whole questions and closely related treatments/outcomes. No raw private answers published; respect access and contribution flags.

Compare three arms with the same candidate search tasks, time/search budget, and source access:

1. Existing planner/ranker and completion checks.
2. Existing planner plus frozen pretrained semantic retrieval: identify obligations and candidate evidence with ordinary similarity, not just keywords.
3. Same as 2, plus a learned predictive head for the next evidence state given current accumulated evidence and a proposed research action. Rank actions by expected reduction in *unresolved* exact obligations (not raw semantic change); train targets on actual subsequent search results and evidence independently accepted against the answer key. Penalize redundancy, retain difficult or contrary evidence, and never let confidence skip a mandatory obligation.

First replay recorded search paths (counterfactual limits: only compare actions whose outcomes were actually captured). If adequate, follow with a small matched, owner-approved prospective run where all arms have equivalent search budgets. Measure recall of answer-key items with traceable primary-source evidence, critical omissions separately (harms, alternatives, funding, population and denominator), wrong or unsupported claims, false satisfied/stop decisions, and time/tool calls. Judge blind; test against a simple retrieval-only baseline and an exact rule-based gap list. Treat missing source access as unresolved, not negative evidence. A model is retained only if it increases verified coverage at fixed effort with no increase in critical misses/false completion. Keep rule checks unchanged in all arms.

The existing `evaluation/planted-errors/` design (`docs/audits/2026-10-21-planted-error-test.md`) is an apt negative control: the source may differ by a swapped arm, number, table row, supplement, or instruction. A high semantic similarity cannot prove any of these right. Do not permit latent estimates to replace literal evidence reading, quantitative recalculation, causal methodology, funding review, access receipts, or exact completion gates. Do not train on private runs without the applicable permission. No AskRigor runs or product changes were made for this suggestion.
