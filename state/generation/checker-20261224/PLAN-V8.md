# Version 8: the control for version 7 (frozen 24 December 2026, before anything is written)

**Question.** Left entirely free, the rewriter didn't make E09 or E07 read Human ([version 7](RESULTS.md)). Version 7's rule says: find out whether it is the source, with a text by an older model and one by Astra on the same facts. First comes the older model's side: do K3a and K3b, two reviews of about 800 words from [wave 21](../locked-test-wave21-20261223/RESULTS.md), still pass when they go through exactly version 7's two ways? They passed before, but by version 2's way, with a judge and other settings. If they fail now, the way is at fault and a text by Astra on the same facts would tell nothing.

**Nothing new is asked of a writer.** Sources: [long.json](long.json), both 100% AI on 4.2, straight apostrophes. Wave 21's facts and briefs for both are saved, so Astra can write the same pieces next.

**Two ways, each once on each text, as in version 7:** W, the whole text in one pass at 1.0; L, sentence by sentence at 1.0, taking the first version the plain-code rules let through. Fixed terms as in version 2. A diagnosis: nobody checks these for meaning and none is for use.

**Script:** [v8.py](v8.py), run by [v8-quiet.sh](v8-quiet.sh) as unit `hip-v8` on Joel's laptop: capped at 12 GB, only while it is quiet, ends by itself after 10 hours.

**Pangram 4.2:** four texts, once each, about 9 credits a text, **40 credits at most**. A W text that breaks off or is under 500 words isn't sent and isn't written again.

**What decides**
- **All four Human, or three of four:** the way works on these sources, so it is what E07 and E09 are: written by Astra under Joel's rules, or their subject. Next: Astra writes K3a and K3b from the same facts and briefs, and both go through the same way.
- **Only L Human on both:** the whole pass fails on long texts whatever the source. Next: Astra's K3a and K3b, by L only.
- **Two or fewer Human in any other pattern:** the earlier passes on long texts were partly luck or due to version 2's tries at lower temperatures with a judge. Next: version 2's way once more on K3b with new seeds, before any new idea.

**Prediction:** L Human on both; W Human on one of the two.

**Started** 24 December 2026, 20:35 UTC, as unit `hip-v8`, from commit 3d8431f. When `v8-h.log` in `~/claude-work/hip-test` ends in DONE, collect `v8-h.json`, push the texts, then check. Expected about 21:10 UTC; later if the laptop is busy.

**Written** 24 December 2026, 20:36 to 21:08 UTC (`v8-h.json`, sha256 `bb688a4b0d0af76567c52164061430425654d4c7a7af46c11f6d3d6ab4f006d2`, saved as [v8-tries.json](v8-tries.json)). Texts: [batch-v8.json](batch-v8.json), pushed before the checks. Both W texts ended by themselves (824 and 685 words); L kept no source sentence (779 and 805 words). None of these texts is for use.
