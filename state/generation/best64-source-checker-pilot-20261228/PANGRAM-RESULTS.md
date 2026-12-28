# Frozen Pangram 4.2 comparison — 28 December 2026

Detector extension to [RESULTS.md](RESULTS.md). All 24 AI-generated texts were frozen, uploaded once as exact existing TXT files to an ordinary account with owner authorization. Manifest SHA-256: 1b7421c38b41d8119761ef8c2476afbaf6a544c8d2f4849605231cd58a730b67. Distinct filenames and report word counts bind the batch; provider-side text hashes were not independently established. No adaptive rewriting, supplementary scans, similarity checks, retries, or new generation.

## Direct report results
Pangram 4.2 human-classified share of text (not actual authorship). M = archived selected best-of-64 Mistral; D = direct DeepSeek; C = D with Claude CLI source-completeness check; G = D with ChatGPT source-completeness check. Dash indicates no result, not zero.

| Frozen topic | M | D | C | G |
|---|---:|---:|---:|---:|
| F01 | 0% | 0% | 0% | 0% |
| F03 | 0% | 0% | 0% | 0% |
| F05 | 95% | 0% | 0% | 0% |
| F09 | 54% | 0% | 0% | 0% |
| F10 | 16% | 0% | — | 0% |
| F11 | 0% | — | — | — |
| Four fully matched topics | 37.25% | 0% | 0% | 0% |
| All observed topics | 27.50% (6) | 0% (5) | 0% (4) | 0% (5) |

F05-M was 95% Human (historical 96%); F09-M 54%; F10-M 16% despite the broad AI label. All 17 other reports explicitly classified the entire text as AI. Five matched topics for M versus D or G: M 33%; D/G 0%. No inference on unscored documents, equal-compute causal claims, or population rates; samples small and credit-limited.

## Credit issue
Upload screen quoted 238 credits for 24 files, balance 348 before submission. Batch completed 20 documents, four failed for insufficient credit, balance 3. Completed rows list charges totaling 216; balance fell 345, hence 129 credits of the decrease cannot be reconciled from completed receipts. UI does not establish whether failed requests, concurrent account activity, or another billing reason caused this. No purchase or retry. Failed F10-C and F11-C/D/G, scores missing. Preserve evidence; reconcile with provider before further scanning if owner chooses.

## Interpretation
Earlier independent blind source-quality review found both checked DeepSeek arms source-relative ready (6/6 each vs 0/6 unchecked arms), with fewer serious source deviations. Detector scores are a different endpoint; do not establish quality, truth, actual authorship, or population false-positive rates. No detector-dependent deployment recommendation. The earlier report's statement that detector data was unavailable is superseded for these 20 outputs, historical observations preserved. See PANGRAM-OBSERVATIONS.json for report-level data.

No production changes or release.
