# Plan, frozen before anything is written: our way on the texts Phrasly was tested on

30 December 2026, 19:53 UTC. The goal is to compete with the best commercial tool. HumanizerEval (run by StealthGPT Labs, a maker of such a tool) has put its 50 AI texts of November and the scores of 17 tools for each of them on [GitHub](https://github.com/StealthGPT-Labs/humanizer-benchmark/tree/main/reports/2026-11-26-humanizer-comparison). Phrasly Ultra: 50 of 50 on Pangram 4.1, quality 70.8 of 100. Its texts are withheld, and we don't run it; only its published scores are used.

**Inputs** (`inputs190.json`, ids and hashes; the texts stay on the laptop, are test inputs only and never training data): 15 of the 50, three from each of the five models that wrote them, all ten genres (rule: genre number 2m, 2m+3, 2m+7 for model m). About 700 words each, ids N01 to N49. Several are kinds we never tried: personal statements, workplace reports, reflective essays of invented people.

**The way**, as it stands since tonight, nothing chosen by hand:
1. Notes, writer n23, eight tries, editor who sees the rest, three rounds (as M01 to M12). Whole texts read on Pangram **4.2**.
2. Marked sections anew, up to three rounds. 3. Marked places alone anew, up to two. 4. Small changes, up to three rounds. Always from the best version.
5. The last reader, two rounds (`mend180.py`), read again; where a text turns, the changes in the marked paragraphs go back, twice at most. The dog-text step is left out, it changed nothing for M.

**What counts, passing** (fully Human, "Human Written", on 4.2, after step 5; a text whose mended version turns counts as passed only if the version that is delivered passes):
- 14 or 15 of 15: level with the best. (Phrasly 50 of 50 is a 4.1 figure. The only published 4.2 figure for the field is StealthGPT Super, 47 of 50 on other texts.)
- 11 or fewer: clearly behind.
- 12 or 13: undecided.

**What counts, quality:** the public judging prompt of HumanizerEval (`docs/community-judge.txt`, eight marks, their weights), judged by GPT-6.2 Sol and Claude Opus 5.5, two of their three judges, each apart, the average reported with both. Their November scores come from an unpublished prompt, so the two can't be put side by side to the point. **Only a difference of 10 points or more is called one**, until our judges have been checked against texts they scored. Told besides: our own reader (places a text), made-up statements, credits, machine, length.

**Limits:** 15 texts; other detectors aren't looked at (for now only Pangram counts); at most 700 of the 951 credits.

**Stopped after round 1 of step 2, 20:58 UTC** (4 of 15 fully Human, 696 credits left): 12 can't be reached with any likelihood, 14 not at all. It counts as *clearly behind* on these texts. Quality is still judged on the best versions.

**Why do they fail? Frozen before the readings** (`voice195.py`, `checks195.json`). Explainers and essays get through, the personal statement, both reports, the case study and the reflective essays don't. All 15 were written with `voice: none`, also those told by an "I", and the note maker turns the subject into the most formal request there is ("Write a statement of purpose for a grad school application ..."). Neither has ever been varied. Eight failing texts (N15, N16, N24, N32, N38, N40, N47, N49), the first writing only, no editor, the first try of the right length:
- *raw*: as they were written tonight
- *voice*: the same request and notes, voice *own* for those with an "I" (N24, N47, N49), *light* for the others
- *blog*: the same with a blog post asked for in place of the formal kind

An arm helps if its mean is 30 points or more above *raw*, or three or more texts more are fully Human. If *raw* is already far above the readings after the editor (0, 19, 0, 0, 68, 0, 47, 39), the editor takes it away, and that is the thing to change. About 200 credits.
