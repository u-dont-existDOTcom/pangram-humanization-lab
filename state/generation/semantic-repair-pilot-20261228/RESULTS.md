# Semantic-localized practical repair of the 24B rewriter (2026-12-28)

**Provisional discovery.** Both bounded editorial repairs beat untouched saved rewrites. Semantic localization won 3/4 direct blind preferences against ordinary repair, but conventional repair was marginally better on the numeric fidelity-weighted score. Test ordinary semantic flags further; no deployment decision.

## Experiment actually run

Four predefined fresh topics F01/F05/F09/F11, editorial-only selections from the prior pretrained pilot, PR #315. Saved n16 24B rewriter outputs, exact original drafts, no detector data as inputs. Frozen all-MiniLM-L6-v2 int8 encoder gives nearest source-to-candidate and candidate-to-source sentence matches; low matches are leads, not error diagnoses. Both same-family ChatGPT editors read full candidate, source and two aligned literal owner-teaching episodes (Nora and Norwick); one saw similarity flags. At most three nonempty existing candidate line replacements, +120 maximum net words, no unsupported new factual content. Separate model contexts: ordinary editor reviewed the earlier separate reranking study; assisted editor had fresh context. Same family, not identical sampling or repeated runs. Repairs were ChatGPT editorial passes, **not newly executed n16 generation**.

All eight passed mechanical edit budgets and candidate identity checks: 12 replacements per arm, eight common line IDs, one distinct line per article. Flagged candidate line IDs matched 6/12 ordinary choices and 8/12 assisted choices. Not a flag-accuracy test.

A third fresh evaluator saw only original source and three articles under shuffled labels; no flags, method, historic scores or producer judgments. Current rate13.py rubric and pairwise preference, source-only; no external fact-check and no owner judgment.

## Results

| Decision | Wins | Losses | Ties |
|---|---:|---:|---:|
| Ordinary repair vs original | 4 | 0 | 0 |
| Semantic-assisted repair vs original | 4 | 0 | 0 |
| Semantic-assisted vs ordinary repair | 3 | 1 | 0 |

| Across four articles | Original | Ordinary | Semantic-assisted |
|---|---:|---:|---:|
| Mean clarity (1–10) | 5.75 | 7.25 | 7.25 |
| Senseless sentences | 4 | 3 | 3 |
| Introduced/distorted unsafe advice | 1 | 0 | 0 |
| Source contradictions | 5 | 1 | 2 |
| Unsupported specific facts | 5 | 2 | 2 |
| Invented personal experience | 0 | 0 | 0 |
| Important omissions | 30 | 20 | 19 |
| Mean original rate13.py scalar on new blind counts | 1.675 | 5.450 | 5.313 |

| Topic | Preferred repair | Tradeoff |
|---|---|---|
| Balcony gardening | Semantic, narrow | Restored specific source examples and details; ordinary more precise on container depths. |
| Job interview | Semantic, narrow | Restored pitch guidance; ordinary fixed recruiter-role confusion. |
| Adult language learning | Ordinary, narrow | More cultural and personal-growth substance; assisted recovered the adult-learner opening. |
| Restaurant food waste | Semantic, narrow | Clearer opening and operational details; ordinary better qualified savings/donation claims. |

Both alternatives left meaningful flaws; none certified ready for publication. The extra contradiction under semantic assistance is a reason not to treat lower embedding distance as proof of truth.

## Interpretation

Strongest finding: a bounded source-aware editorial pass helps actual saved rewriter outputs. Incremental flag benefit modest: three narrow preferences versus one, one fewer omission but one more contradiction, equal clarity and slightly worse scalar. Four articles cannot separate flags from stochastic variation between model contexts. No new 24B generation, detector tests, external fact-check, owner judgment, paid API calls, production or active training changes. No detector-score or production claim.

Next candidate: show low-match spans as *optional diagnostic leads* alongside exact source, verify meaning especially quantities, conditions, negation and contradictions. Investigate precise source-fact/condition extraction, and test larger matched sample with the same editor engine and independent reader.

Public evidence excludes raw drafts, patches and review texts. AGGREGATE.json preserves hashes, line IDs, counts and unblinded preferences. Raw local artifacts retained in session workspace; inputs remain in saved rewriter archive. Protocol committed before blinded assessment. Portable scripts take explicit paths.
