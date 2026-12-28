# Completed fixed-output Pangram comparison, 2026-12-28

All 24 pre-frozen AI-generated documents now have Pangram 4.2 observations. The four earlier insufficient-credit failures were submitted unchanged as one authorized ordinary-account batch. No generation, editing, selection, or detector feedback loop was added. This supplements (does not overwrite) PANGRAM-RESULTS.md and PANGRAM-CREDIT-RECONCILIATION.md.

## Four remaining observations

| File | Report words | Report credits | Human-classified | AI-classified |
|---|---:|---:|---:|---:|
| F10-C.txt | 756 | 8 | 0% | 100% |
| F11-C.txt | 770 | 8 | 0% | 100% |
| F11-D.txt | 584 | 6 | 0% | 100% |
| F11-G.txt | 691 | 7 | 0% | 100% |

## Complete matched scorecard

Human-classified share (%), not actual authorship. M = existing selected best-of-64; D = direct DeepSeek; C = DeepSeek + Claude full-source checker; G = DeepSeek + GPT full-source checker.

| Case | M | D | C | G |
|---|---:|---:|---:|---:|
| F01 | 0 | 0 | 0 | 0 |
| F03 | 0 | 0 | 0 | 0 |
| F05 | 95 | 0 | 0 | 0 |
| F09 | 54 | 0 | 0 | 0 |
| F10 | 16 | 0 | 0 | 0 |
| F11 | 0 | 0 | 0 | 0 |
| Mean | 27.5 | 0 | 0 | 0 |

21/24 outputs were 100% AI-classified. The other three were AI-generated as well. In the independent source-relative grading reported in RESULTS.md, both full-source checker arms were ready on 6/6 cases versus 0/6 for both direct DeepSeek and the existing best-of-64. Detector classification and source completeness measure different properties; this small pilot is neither validated detector accuracy nor evidence of human authorship.

## Receipts and limitations

Four report charges total 29 credits, matching the quote. The authorized account dashboard showed 2,786 before, 2,741 on the first post-click observation, and 2,712 after completion. The whole-window drop was 74, of which 45 is not accounted for by these four reports. Saved check history increased from 19 to 29, including six other records; we cannot attribute their individual charges. No additional check or purchase was made in this trial.

All four detail reports were inspected once, and all showed Pangram 4.2 and 100% AI. Both local and authorized laptop file hashes matched the frozen manifest; the provider did not expose a text hash. Initial quote word counts (737/760/571/679) differed from report counts (756/770/584/691). Earlier 20 and later four observations are from the same reported detector version but different ordinary accounts and times, so batch/account effects are not excluded. No untested output was counted, no missing scores imputed, and no causal/general population conclusion is warranted. No production change.
