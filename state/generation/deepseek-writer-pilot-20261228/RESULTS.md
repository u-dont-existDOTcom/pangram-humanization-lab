# Three-way raw writer trial — completed web-surface comparison

The original OpenRouter API route remains blocked (the resumed account probe again returned HTTP401, no paid API POST). After owner sign-in, exactly 12/12 user-visible outputs completed on official DeepSeek web chat; vendor release describes current Flash 1214 as live on web/app/API, and the UI usage receipts matched official Flash off-peak rates. Exact per-response model ID, sampling, finish reason, and raw API tokens unavailable. One browser capture timeout reconciled on the same chat rather than repeating generation. All 12 receipts marked Free; calculated equivalent usage cost **$0.01026510** (not a billing statement). Prompt and output hashes in SUMMARY.json; full rendered text/HTML, private chat identifiers and input archive saved privately. No detector or model training; no change to production.
 
Frozen six synthetic sources, original prompt-note inputs, archived n16 index-zero Mistral first raw candidate (M), official web direct draft (D) or edit of M (H). No selection. H had access to the same notes plus M draft and extra editing stage. Archived M was truncated on F03; retain and sensitivity analysis excluding it. Reviewer blind to random labels; one judge, source-relative editorial assessment, not truth verification. Browser rendering differs from archived Markdown; no formatting or authorship/detector comparison.

## All six cases
| Metric | Mistral raw | DeepSeek direct | Mistral → DeepSeek |
|---|---:|---:|---:|
| Mean clarity (1–10) | 5.67 | 8.00 | 7.00 |
| senseless | 5 | 0 | 2 |
| unsafe | 1 | 0 | 1 |
| wrong | 16 | 7 | 10 |
| invented | 27 | 1 | 3 |
| own | 1 | 0 | 0 |
| missing | 37 | 27 | 27 |
| Mean words | 1229.8 | 640.3 | 871.2 |
| Source-relative publishable | 0 | 1 | 0 |

Pairwise preferences (higher is better; tie reported separately):
- M-D: M=0, D=6, tie=0
- M-H: M=0, H=5, tie=1
- D-H: D=5, H=0, tie=1

## Excluding F03 (five complete archived Mistral controls)
| Metric | Mistral raw | DeepSeek direct | Mistral → DeepSeek |
|---|---:|---:|---:|
| Mean clarity (1–10) | 5.80 | 8.00 | 7.00 |
| senseless | 4 | 0 | 2 |
| unsafe | 1 | 0 | 1 |
| wrong | 12 | 3 | 7 |
| invented | 26 | 1 | 3 |
| own | 0 | 0 | 0 |
| missing | 26 | 20 | 20 |
| Mean words | 1143.2 | 596 | 869.2 |
| Source-relative publishable | 0 | 1 | 0 |

- M-D: M=0, D=5, tie=0
- M-H: M=0, H=4, tie=1
- D-H: D=4, H=0, tie=1

## Per-topic preferences
- F01: M/D → D, M/H → H, D/H → D; source words 1230, M/D/H words 1588/707/1126.
- F03: D/H → D, D/M → D, H/M → H; source words 1531, M/D/H words 1663/862/881.
- F05: D/M → D, D/H → D, M/H → H; source words 1310, M/D/H words 1171/632/1141.
- F09: H/M → H, H/D → D, M/D → D; source words 676, M/D/H words 781/557/539.
- F10: H/M → H, H/D → tie, M/D → D; source words 760, M/D/H words 1195/513/567.
- F11: D/M → D, D/H → D, M/H → tie; source words 733, M/D/H words 981/571/973.


## Scope and evidence

Counts are distinct defects identified by a single independent model reviewer; they are not adjudicated objective facts. Source notes can be lossy; all arms used the same note bundle, and reviewer had full original synthetic source. Different transport/model sampling, lack of exact web telemetry, differing output length, raw historical M vs new web outputs and hybrid extra work confound causal attribution. The sample is small, synthetic and excludes detector performance, human judges and best-of-N selection. Treat quantitative differences as provisional. Do not replace the production pipeline based on this pilot alone. Test exact matched API completion settings after access restored if model-only causal attribution matters; compare to actual selected current production writer plus a matched-budget editor if operational adoption matters.
