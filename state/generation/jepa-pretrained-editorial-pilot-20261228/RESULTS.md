# Pretrained semantic representations × current 24B rewriter — 2026-12-28

**Provisional discovery: do not deploy JEPA selection.** Ordinary pretrained semantic coverage deserves a larger test. The learned predictive head contributed no demonstrated incremental editorial benefit, and absolute target prediction was poor. Follows draft PR #314 (lexical/SVD pilot).

## What ran

Actual saved 24B Mistral rewriter `n16.json` (completed run 13). Existing fresh source drafts `drafts-all.json`, existing Haiku editorial ratings `rate13.json`. The full existing pick rule includes a detector term; this experiment isolates its editorial score and uses only randomly rated candidates. 72 eligible, six per topic; top four by existing editorial score per topic = 48 candidates. No new rewrites; this is selection A/B/C on real outputs.

Frozen pretrained `sentence-transformers/all-MiniLM-L6-v2`, quantized AVX2 ONNX, 384-dimensional mean-pooled embeddings, 5,850 unique sentences embedded. Trained on 184 of 251 owner before/after revisions from `joel-pairs.json` (git blob e543fe2edc883bbb7dc1cb10488850e28e579af5); 66 too short, one duplicate, zero exact shared source sentences of at least ten words. Source-conditioned linear ridge predictor, 1,395 next-sentence transitions. No trained joint encoder, no JEPA-pretrained language model, no rewriter fine-tuning: a cheap JEPA-style latent-prediction approximation.

Isolated laptop folder `/mnt/hdd/home/joel/jepa-pretrained-pilot-20261228`, one thread, nice 15, observed ~310 MB resident memory. Tokenizers 1.0.1 incompatible; pinned 0.21.4 and completed. No detector values used, no detector calls or paid model API calls, no production/training changes. Input file and model SHA-256s in selection.json, no article text in committed results.

## Results

| Selector | Same as editorial baseline | Overall blind preferences vs baseline (wins / losses / unchanged) |
|---|---:|---:|
| B0: archived editorial score | 12/12 | – |
| B1: B0 + simple semantic coverage | 10/12 | 2 / 0 / 10 |
| B2: B0 + coverage + predictive gain | 11/12 | 1 / 0 / 11 |

B2 vs B1: **0 wins, 1 loss, 11 unchanged**. Weights fixed before computation (PROTOCOL). A separate reviewer saw original draft and shuffled alternatives only, without selection method, historical scores or semantic features. Unchanged choices are identical, not independent audit wins. Only two changed topics; 2/2 preferences are not statistically reliable.

| Topic | B0 | B1 | B2 | Blind choice | Why |
|---|---|---|---|---|---|
| F03 remote onboarding | A | B | B | B | 2 fewer wrong statements, 1 fewer senseless statement, clearer by 1 point; both omit 10 important points. |
| F10 Istanbul itinerary | A | B | A | B | 5 fewer omissions, especially practical tips; B had 1 more wrong, 1 more invented specific, 1 more senseless sentence. |

F03 is a cleaner editorial improvement. F10 is a tradeoff, not a clean win; neither is ready to publish. Applying the existing rate13.py scalar to new blind counts, F03 B beats A by 3.10; F10 B loses by 1.35 despite the overall preference for B. One model review, not independent owner/human judgments. Counts are distinct editorial issues relative to source, not external fact checking.

### Does prediction itself work?

All 48 shortlisted rewrites:
- Mean predicted next-sentence cosine 0.3081 vs copy-the-context cosine 0.4459.
- Mean predictive gain (copy error minus learned prediction error in squared unit-vector distance) **−0.2758**; range −0.7256 to −0.0096; positive on **0/48**.
- Agreement with archived editorial score across non-tied, within-topic candidate pairs: coverage 36/71 (50.7%), gain 43/71 (60.6%), raw predictive cosine 38/71 (53.5%), copying cosine 31/71 (43.7%). Descriptive selected-sample relationships, not independent outcomes; relative ranking could contain a weak signal despite poor prediction.
- Historical mean editor score: B0 4.942, B1 4.758, B2 4.850. Expected from B0 maximization, not an outcome.

## Decision

Do not integrate this head or train the rewriter with its score. Prioritize ordinary semantic coverage to highlight source points that need repair—not a score to maximize at the expense of facts—and test on more fresh drafts and owner-blinded judgments. A stronger predictive head would need far more independent source→revision transitions. Keep literal checks for numbers, names, contradiction, altered meaning and unsupported first-person experience.

Limitations: saved outputs, editorial component rather than entire detector-aware pipeline, two changed topics, one model reviewer, no full JEPA training, source itself may be inaccurate, approximate overlap check and sentence segmentation. No inference about detector outcomes or improved generation itself. See ASKRIGOR.md for separate untested research-planning hypothesis.
