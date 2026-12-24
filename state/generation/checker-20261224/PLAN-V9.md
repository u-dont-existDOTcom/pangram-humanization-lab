# Version 9: the same two reviews, written by Astra (frozen 24 December 2026, before anything is written)

**Question.** The rewriter's free run fails on E09 and E07 (0 of 4 Human, version 7) and passes on K3a and K3b (4 of 4, [version 8](RESULTS.md)). E09 and E07 differ from the reviews in who wrote them, under which rules, and in subject. This changes the writer and keeps the subject, the facts and the brief.

**Sources.** GPT 6.3 Astra writes K3a and K3b, once each, in a fresh temporary ChatGPT chat without personalization, from [wave 21's prompts](../locked-test-wave21-20261223/prompts.json) word for word, with the same two published reviews filled in for each (addresses in its [targets](../locked-test-wave21-20261223/targets.json); their text isn't saved here). Effort: "Très élevé" if Astra offers it, otherwise the highest it offers; what ran is written below. The first complete answer counts. The list after FACTS is cut off, quotes and apostrophes are made straight, nothing else is changed. A missing or wrong fact is noted, not repaired.

**Two ways, each once on each text, as in versions 7 and 8:** W, the whole text in one pass at 1.0; L, sentence by sentence at 1.0, taking the first version the plain-code rules let through. Fixed terms: version 8's lists. A diagnosis: nobody checks these for meaning and none is for use.

**Script:** [v9.py](v9.py), version 8's with another input and new seeds, run by [v9-quiet.sh](v9-quiet.sh) as unit `hip-v9` on Joel's laptop: capped at 12 GB, only while it is quiet, ends by itself after 10 hours.

**Pangram 4.2:** the four versions, once each. The two sources, once each, **only if three or four versions read Human**: a pass means nothing if Astra's own text already reads Human. **56 credits at most** (183 left). A W text that breaks off or is under 500 words isn't sent and isn't written again.

**What decides**
- **Three or four Human, and the sources read AI:** Astra as the writer isn't the reason. It is Joel's article rules or the subject. Next: Astra writes K3a and K3b under the rules of [wave 27's brief](../emulate-wave27-20261223/WRITER-BRIEF.md), same two ways.
- **None or one Human:** Astra's writing is what this rewriter can't move, at least here. Next, the other direction: the model of wave 21 writes E09 and E07 from their claims, same two ways. If those pass, the route for a long text is a source by that model, then the rewriter with the strong judge.
- **Two Human:** mixed. If W and L split cleanly, the next run uses the way that passed; otherwise one more pair of subjects from wave 21 by Astra before any conclusion.

**Limits known beforehand.** Two subjects of one kind, one run and one reading each. The effort setting can differ from wave 21's.

**Prediction:** one of the four Human (an L).

**Amended before anything was written, 24 December 2026:** ChatGPT offers GPT 6.3 Astra in ordinary chats only; a temporary chat has just the newest model, GPT-6.2, GPT-6 and GPT-5.6 Luna. So each text gets a fresh ordinary chat outside any project, Astra at "Très élevé". Saved memory and custom instructions are on for the account and stay so; the prompt's first line tells the writer not to use them. Wave 27's Astra texts came from an ordinary chat too, wave 21's from temporary ones.

**Astra's texts,** 24 December 2026, 21:47 to 21:50 UTC, GPT 6.3 Astra, "Très élevé", one fresh ordinary chat each, first answers: [as written](v9-astra-raw.json), [as used](long9.json) (731 and 725 words). All 17 and 18 facts are there with their conditions, by the coordinator's reading. K3a came with a title and five headings. The text by the earlier model had none, and the rewriter goes sentence by sentence, so they are taken out, before the run; nothing else is changed but the quotes.

**Started** 24 December 2026, 21:50 UTC, as unit `hip-v9`, from commit 067b5d0. When `v9-h.log` in `~/claude-work/hip-test` ends in DONE, collect `v9-h.json`, push the texts, then check. Expected about 22:30 UTC; later if the laptop is busy.

**Collected** 24 December 2026, 23:41 UTC: the run finished at 22:23. [Every try](v9-tries.json), [the four texts as sent](batch-v9.json): 754, 709, 788 and 738 words, none broken off.
