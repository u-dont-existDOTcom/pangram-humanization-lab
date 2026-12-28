# JEPA-style editorial prediction pilot — 2026-12-28
**Disposition: provisional; do not integrate into the production writer.** First pilot and one explicitly exploratory refinement, both executed locally on CPU; no paid inference, detector calls, detector scores, model generation, article changes, or commercial training.

## Why this test
The lab's December 28 bigger-writer RESULTS (06:00 and 06:32) reports accepted clarity improvement from 14B to 24B and about three invented details per text. Its full-text pass lead shrank to 5/12 vs 4/12 when additional readings arrived. The 04:15/06:00 note-editing experiment's 570/960 usable plans show that moving the conceptual order is itself hard. The article repository's rules/TREE.md and actual owner corrections emphasize connecting thoughts, retaining claims, getting to payoff, avoiding unexplained references and repetitive wrap-up. The lab's retrieval-first protocol distinguishes owner reauthoring from aligned same-thought edits. A context predictor might help assess flow; the experiment should not reward authorship classification or use a detector to learn.

## Method and data
Read both repositories via GitHub and pinned the source blobs in SOURCES.json. The lab's bigger-rewriter/joel-pairs.json is itself mined from the article repository's answer/decision records. 251 correction pairs; 66 too short (<30 words or <3 segmented sentences on either side), one duplicate; 184 eligible in nine article lanes. The label is the recorded owner preference (his revision vs prior wording), not verified semantic equivalence. A separate collection of 15 strong regression cases and two confirmed slop cases yielded 15 eligible (two excluded). Six regression texts also overlap the main data in the same lanes; this is not an independent test. All examples from the held-out lane were kept out of training, including in inner-fold feature calculation. No detector fields in training or outcomes. The 90 high-overlap pairs (original recorded similarity >=0.70) are only a rough subset, not a proof of fidelity.

Both predictors use word TF-IDF and 64-dimensional SVD trained only on training-lane owner revisions. Inputs are mean of previous <=3 sentence vectors; fixed target arm predicts next vector by ridge; trainable arm learns a shared linear online encoder plus predictor and EMA target, anchored to its initial projection, with target effective rank ~30.4–31.0 out of 32 (not collapsed). Neither is a full pretrained semantic JEPA. Conventional classifier: pairwise logistic regression on lexical features and length/continuity features. Add six prediction features for the augmented arm. Inner leave-lane-out cross-fitting and outer leave-lane-out evaluation; ties count half. This is an inexpensive test of incremental editorial signal, not a head-to-head against the lab's live GPT/Claude judge or writer.

## Results
| Held-out endpoint | n | Conventional baseline | + raw latent prediction | + predictive gain (exploratory) |
|---|---:|---:|---:|---:|
| Owner preferred revision | 184 | 79.1% | 72.6% | 77.4% |
| High overlap | 90 | 75.0% | 67.2% | 72.8% |
| Regression/slop subset | 15 | 66.7% | 66.7% | 53.3% |
| Original instead of shuffled sentence order | 184 | 48.4% | 43.5% | 49.5% |
| Clean instead of duplicate final sentence | 184 | 84.8% | 93.5% | 90.8% |

Paired pooled primary differences: raw -6.5 pp, descriptive lane-bootstrap 95% interval [-9.2,-1.6]; gain -1.6 pp, interval [-3.8,0.0]. Only nine uneven, correlated topic groups; not population inference. Raw lane-macro baseline 77.0%, augmented 75.0%; high-overlap macro actually increases 66.1 to 73.3 despite pooled decline. No claim of universal harm.

Unsupervised raw fixed-target predictor alone beats adjacent semantic cosine on owner edits (67.9% vs 62.0%), and regression subset (12/15 vs 8/15). Trainable target alone: 62.0% main, 10/15 regression. Raw fixed and joint predictability prefer the literally duplicated ending 73.9% and 94.6% of time. That is the wrong behavior for an editor.

After seeing raw results we defined an explicitly exploratory extension, replacing squared prediction error with the gain over simply copying context (see EXTENSION.md). Fixed-gain prefers clean vs duplicate in 184/184, joint-gain in 181/184. But preference accuracy declines and neither added-feature arm beats the baseline. No untouched confirmation set for this refinement.

External diagnostic: 16 real recent 14B/24B outputs have exact saved text and matched archived clarity/senseless/wrong/invented/missing ratings (checks73–75 + rate13). The original conventional rank correlates with clarity Spearman 0.64, augmented raw 0.52, augmented gain 0.64 (not a significant comparison); raw fixed and joint scores correlate positively with inventions (0.52, 0.63), undesirable. This selected convenience set is small, grouped by task and judged by a noisy prior LLM, not fresh independent editorial review; no conclusion about factual protection.

## Interpretation / next decision
1. No evidence from this experiment that adding this JEPA-style predictor improves the baseline. Preserve as provisional negative evidence, not a rejection of the architecture.
2. Prediction of the expected next sentence alone rewards redundant continuation. A reader may need new information, an explanation of a specific uncertainty, or a stopping point. Gain over context copying handles the synthetic duplicate but does not solve editorial preference.
3. A materially different next experiment would use pretrained semantic/discourse representations conditioned on the original source and a representation of what the reader already knows. Freeze a fresh set of candidate rewrites from the current rewriter; get blind, paired quality and claim-preservation judgments using the current strong editorial judge; compare that same judge against judge + representation signal. Include real owner-approved same-thought fixes and negatives with missing or invented claims, unresolved references, and pointless repetition. Treat factual preservation as a separate gate, not embedding distance. Do not launch a 24B model training run until the signal adds measurable value against this stronger baseline.
4. Any result here is exploratory and not a measured improvement in generation, article quality after editing, or commercial product performance. No Pangram evaluation performed; do not infer detector outcomes.

Independent code audit: nested split verified, no exact cross-lane normalized duplicates and no >=25% 8-word-shingle containment among the 184 cases; regression cases overlap within lanes; no material coding error apparent. The critique identified no standalone fixed-only vs joint-only classifier ablation, so the negative additive result cannot distinguish their individual effects. Report and reproducibility source are scoped to this pilot only.
