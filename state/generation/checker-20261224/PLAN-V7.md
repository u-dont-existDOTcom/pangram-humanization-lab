# Version 7: can the rewriter move these two texts at all? (frozen 24 December 2026, before anything is written)

**Question.** [Version 6](PLAN-V6.md) kept every claim in two unseen long texts, and both read 100% AI at High. Long texts passed before (K3a, K3b, K5b), but there three things were different at once: the small judge, which let more claims shift; the text so far, which was made of the versions actually taken, not of those nearest the source; and the source, written by other ChatGPT models without Joel's article rules. Before anything is fixed: does the rewriter, left entirely free, make E09 and E07 read Human?

**This is a diagnosis, not a candidate.** Nobody checks these versions for meaning and none of them is for use. Every fact still has to stay in anything that comes out of this lane.

**Two ways, each once on each text, both at temperature 1.0 (the authors' setting, their best):**
- **W:** the whole text in one pass, as published.
- **L:** sentence by sentence as in version 6, but each sentence takes the first version the plain-code rules let through, and the next one is written after it. No judge. Up to 16 tries, then the source sentence.

**Changed from version 6:** "clip-on kind" and "complete change of clothes" are off the list of fixed terms; they are ordinary words, and with them on it no rewording could pass. The rewriter gets 4,096 tokens of room, so the whole text fits.

**Script:** [v7.py](v7.py), run by [v7-quiet.sh](v7-quiet.sh) as unit `hip-v7` on Joel's laptop: capped at 12 GB, only while it is quiet, ends by itself after 10 hours.

**Pangram 4.2:** four texts, once each, about 7 credits a text, **30 credits at most**. A W text that breaks off or is under 400 words isn't sent and isn't written again.

**What decides**

| W | L | Then |
|---|---|---|
| both Human | both Human | The rewriter can do it; the choosing costs the pass. Next: the strong judge takes each sentence's version while the text is written, so the next sentence follows the one really taken. |
| both Human | not both | Going sentence by sentence costs it on long texts. Next: whole paragraphs at a time, the judge choosing among paragraph versions. |
| not both | either | These sources are out of this rewriter's reach even when it is free. No more judging work on them. Next: find out whether it is the source, with a text by an older model and one by Astra on the same facts. |

A text counts as Human only when Pangram's headline says so. One reading each, so two texts that disagree within a way count as "not both".

**Prediction:** W Human on both (7 in 10); L Human on one of the two.

**Written** 24 December 2026, 20:10 to 20:32 UTC (`v7-h.json`, sha256 `35c16f221fa01d49fca5a0a7c39dc35f547a8398e35c250233c93569710c350a`, saved as [v7-tries.json](v7-tries.json)). Texts: [batch-v7.json](batch-v7.json), pushed before the checks. Both W texts ended by themselves (706 and 619 words). L kept the source for one sentence in each text (E09-10, E07-29) and needed 67 and 69 tries. As expected with nobody judging, claims shift and some are invented ("best ridden at 60 PSI" in W-E09; "much slower than naive T cells" in L-E07). None of these texts is for use.
