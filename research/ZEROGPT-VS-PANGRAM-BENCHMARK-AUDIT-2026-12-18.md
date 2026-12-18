# ZeroGPT vs Pangram: audit of December 2026 benchmark claims

**Research date:** 2026-12-18  
**Status:** first-pass audit; benchmark-specific results are verified, general superiority is not established.  
**Scope:** detection of AI-generated text after AI-humanizer rewriting, with attention to false positives on genuine human writing.

## Executive finding

The narrow claim is true: **ZeroGPT beat Pangram on at least one large, same-output humanizer benchmark in December 2026.** HumanizerBench reports ZeroGPT caught 481/500 humanized AI outputs (96.2%), versus Pangram 335/500 (67.0%). The underlying public detector-score file was independently fetched and recounted; the totals reproduce. A paired comparison of the 500 outputs shows 85 cases caught by ZeroGPT but not Pangram, one caught by Pangram but not ZeroGPT, 214 caught by both, and 30 missed by both.

That is not evidence that ZeroGPT is the better general-purpose AI detector. HumanizerBench deliberately contains **only AI-generated text after humanization**. It has no genuine-human control group and cannot estimate false-positive rates, specificity, balanced accuracy, or overall accuracy. Its result is a humanized-AI catch rate.

A second December 2026 benchmark, HumanizerEval, also reports ZeroGPT slightly ahead of Pangram on its 1,150 humanizer rewrites: 807/1,150 (70.17%) non-human classifications for ZeroGPT versus 794/1,150 (69.04%) for Pangram. This is a 1.13 percentage-point difference, effectively a near tie. It also has no human-written control group.

Other evidence points the other way. A September 2026 same-text 160-document experiment published by DecEptioner reports Pangram 93.1% overall accuracy versus ZeroGPT 73.8%, with 1/78 human texts falsely flagged by Pangram versus 16/78 by ZeroGPT. This is a small commercial-site experiment, not an independent academic replication, and its corpus/threshold details limit generalisation. A peer-reviewed 2026 study tested Pangram but did not include ZeroGPT, so it cannot settle the head-to-head question.

**Conclusion:** ZeroGPT's December humanized-text advantage is real for the specific tested samples and scoring rule. Claims that this makes ZeroGPT categorically superior to Pangram, or more reliable in real-world authorship judgments, are not supported. The benchmarks answer different questions and none of the cited humanizer-only benchmarks measures false accusations against ordinary human writing.

## Reproducible benchmark findings

### HumanizerBench, December 2026

- Public cycle README and methodology: https://github.com/HumanizerBench/humanizerbench and https://humanizerbench.com/methodology/
- Detector-specific result: https://humanizerbench.com/detectors/zerogpt/
- Pangram comparison: https://humanizerbench.com/detectors/pangram/
- Public cycle: 500 humanizer outputs, 17 humanizers, 30 prompts per humanizer, six detectors.
- Same outputs were submitted to each detector. The benchmark's common score is human-likelihood, with a value below 0.50 counted as caught by the detector.
- Recount of the public detector-scores JSON: ZeroGPT 481/500 caught (96.2%); Pangram 335/500 (67.0%).
- Paired same-output breakdown: both caught 214; ZeroGPT only 85; Pangram only 1; neither caught 30. Exact two-sided McNemar test on discordant pairs is approximately 2.25e-24. This tests difference on this corpus only; it does not correct sampling or construct validity limitations.
- The cycle manifest states 30 source samples, 510 humanizer tests, 3,000 detector scores, 17 humanizers and seven detectors overall; the detector-specific public view includes six detectors for the reported 500-output panel. The cycle's scoring documentation describes the detector set and output scoring.
- The site's own explicit limitation: it tests only AI-written passages after a humanizer rewrites them, and therefore cannot say how often ZeroGPT flags human writing by mistake.
- Notable temporal instability: HumanizerBench reports ZeroGPT's catch rate was 17.3% in November (83/480) and 96.2% in December (481/500). It reports resubmitting some November texts and seeing the same texts now scored AI. This is consistent with a major detector-side change, not a stable property of ZeroGPT across time. The API's percentage and textual verdict sometimes contradicted one another, according to the benchmark operator.

### HumanizerEval, December 2026

- Methodology: https://www.humanizereval.com/methodology/
- Detector page: https://www.humanizereval.com/detectors/zerogpt/
- The benchmark reports 1,150 rewrites from 23 humanizers and 50 source texts.
- Its December aggregate: ZeroGPT 807/1,150 (70.17%) non-human; Pangram 794/1,150 (69.04%). Difference: 13/1,150 = 1.13 percentage points.
- This is not a clean universal ranking: it is a particular set of humanizers, source texts, vendor-managed detector versions and a specified verdict mapping. The methodology changed thresholds/weights across months and acknowledges that it does not measure false-positive rates on human writing.
- HumanizerEval is published by the StealthGPT team and includes StealthGPT among the humanizers evaluated. That is a direct commercial relationship requiring caution, even though the benchmark discloses its methodology.

### HumanizerEval October 2026 (important metric-direction correction)

- The October benchmark reported **bypass rates**, not catch rates: ZeroGPT allowed 82.9% of humanized outputs through (so its catch rate was 17.1%), while Pangram allowed 17.8% through (so its catch rate was 82.2%). The October result therefore favored Pangram, not ZeroGPT. This is the reverse of the interpretation in an earlier interim summary; that summary confused bypass rate with catch rate.
- Source: https://www.humanizereval.com/ai-detector-accuracy/ and https://www.humanizereval.com/methodology/
- The December 2026 HumanizerEval comparison is a different cycle, with a different set of humanizers and native-verdict rules. Its reported 70.17% versus 69.04% catch rates are a near tie, not evidence that the October pattern persisted.

### DecEptioner same-text experiment, September 2026

- https://deceptioner.site/blog/zerogpt-vs-pangram
- Reports 160 samples: 82 AI-written and 78 human-written.
- Pangram: 149/160 correct (93.1%); ZeroGPT: 118/160 (73.8%).
- Human controls: Pangram correctly recognized 77/78 (one false positive); ZeroGPT correctly recognized 62/78 (16 false positives).
- AI samples: Pangram missed 10/82; ZeroGPT missed 26/82.
- The article states both detectors were tested on the same 160 samples and a 50% cutoff was used. It does not provide the full independent replication standard expected of a preregistered academic study. The site is commercially oriented toward detector/humanizer comparisons, the detector model versions are not sufficiently pinned, and this single sample cannot establish durable rankings.
- This result directly contradicts the broad conclusion that ZeroGPT is generally better; it does not invalidate the December humanizer-only result because the populations and target task differ.

### Peer-reviewed 2026 Pangram study (not a ZeroGPT comparison)

- Van Vlasselaer et al., “Who wrote this? Evaluating the reliability of AI detection tools in higher education,” DOI: https://doi.org/10.1007/s40979-026-00226-w
- The preregistered controlled corpus included 160 English academic papers: 40 human-written, 40 AI-generated, 40 hybrid, and 40 hybrid with AI passages humanised by a single GPT-4o prompt.
- Pangram was compared with GPTZero, Copyleaks and Turnitin; ZeroGPT was not tested.
- On the prompt-humanised hybrid category, Pangram correctly estimated the known AI-content range in 37/40 cases (92.5% strict) versus GPTZero 1/40 (2.5%). This is not a direct ZeroGPT comparison and not a test of commercial humanizer products.
- Limitations include one humanisation prompt, one narrow academic-English corpus, detector versions not fully specified, and no direct ZeroGPT arm. The paper was corrected on 2026-10-06 to clarify the AI-generation model; the publisher says the data and conclusions were unchanged.
- The article itself emphasises that results are time-specific and may not generalise to newer tools.

## Why the benchmark rankings differ

1. **Different estimands.** Humanizer-only catch rate measures sensitivity to AI text after a rewriting tool. Overall accuracy also requires performance on genuine human text. A detector that labels nearly everything AI can score highly on a humanizer-only benchmark while being unusable because of false positives.
2. **Different samples and transformations.** Benchmarks vary in the AI source model, prompt, humanizer set, writing genre, text length, language, and amount of rewriting. A single GPT-4o paraphrase prompt is not interchangeable with commercial humanizer services.
3. **Different detector snapshots.** ZeroGPT appears to have changed sharply between November and December 2026. Vendor-managed services update without necessarily exposing stable model identifiers. Rankings can therefore be version- and date-specific.
4. **Different score/threshold mappings.** Some tests use native labels, some convert scores to a common 0.5 threshold, and some treat mixed/uncertain outputs differently. These are not necessarily equivalent operating points.
5. **Benchmark sponsorship and commercial incentives.** HumanizerEval is published by the StealthGPT team and evaluates StealthGPT. HumanizerBench includes WriteHuman, whose name is also associated with the benchmark's domain/brand; the site's stated no-affiliate/no-vendor-supplied-data policy is a disclosure, not independent verification. DecEptioner is also a commercial comparison site. These connections do not prove manipulation, but increase the importance of external reproduction and neutral control datasets.

## Community evidence

Reddit reports are useful as examples of how detector outputs behave in use, not prevalence estimates.

- r/archiveofourown thread (14–15 Dec 2026): https://www.reddit.com/r/archiveofourown/comments/1yksepo/as_someone_who_uses_ai_pangram_is_wildly/ — a poster described mixed human/AI writing being misattributed at paragraph level and reported humanizer rewrites scoring human; the thread also contains claims and counterclaims about Pangram, marketing, and community use. The reader retrieved 98 comments from a thread reporting 603 comments, so this is a partial read and not a representative survey.
- r/PangramAI thread (5–15 Dec 2026): https://www.reddit.com/r/PangramAI/comments/1yc3njk/text_98_human_and_2_ai/ — users reported false-positive snippets in human-authored long documents, scores changing between runs without edits, and genre-specific variation; a Pangram representative responded that light AI assistance and false positives were both possible explanations. These are anecdotal, unverified reports, not a measured false-positive rate.
- r/SuperHumanizer thread (4 Dec 2026): https://www.reddit.com/r/SuperHumanizer/comments/1ybn3wu/did_zerogpt_get_stricter_yes_what_changed_in_late/ — a humanizer vendor/operator claimed ZeroGPT became stricter between late November and early December and promoted its own bypass workflow. This is consistent with HumanizerBench's temporal discontinuity but is not independent evidence.

## Overall judgment

- **True:** ZeroGPT beat Pangram by a large margin on HumanizerBench's December 500-output humanized-AI sample.
- **Also true:** ZeroGPT was only marginally ahead of Pangram on HumanizerEval's 1,150 rewrites.
- **Not established:** ZeroGPT is generally more accurate or safer than Pangram on ordinary real-world authorship detection.
- **Counterevidence:** A same-text 160-document comparison reports Pangram substantially ahead overall and with fewer false positives; a peer-reviewed study finds Pangram robust against one prompt-humanisation condition but does not test ZeroGPT.
- **Most important missing experiment:** a preregistered, independently curated, multi-language dataset with (a) verified genuine-human controls, (b) untouched AI texts, (c) paired outputs from several current AI models and multiple commercial humanizers, (d) current and version-stamped detectors, (e) native thresholds plus ROC/PR curves, and (f) per-genre, per-length false-positive and false-negative rates. Report sensitivity at a fixed low false-positive rate and balanced accuracy, not catch rate alone.

No claim is made that either detector can prove authorship of an individual text. Detector outputs should not be treated as proof of misconduct.
