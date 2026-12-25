# Version 11: the guide and the explainer, written by Astra from their claims (frozen 25 December 2026, before anything is written)

**Question.** The whole text in one pass (W) read Human on two reviews eight times of eight, whoever wrote them and under whatever rules ([versions 8 to 10](RESULTS.md)), and AI on E09 (wet-weather bicycle) and E07 (vaccination) four times of four. What is left is the subject or kind of text, or those two texts themselves. This keeps the two subjects and every claim and has them written anew, as [version 10's plan](PLAN-V10.md) fixed: does any source on them pass?

**Sources.** GPT 6.3 Astra at "Très élevé" writes E09 and E07, once each, in a fresh ordinary chat outside any project, as in version 9. The prompt is [wave 21's](../locked-test-wave21-20261223/prompts.json) with the claims of the two texts in place of the facts, 18 for E09 and 17 for E07, taken by the coordinator from [v6in.json](v6in.json): [prompts](v11-prompts.json), [script](v11-build.py). The first complete answer counts. The list after FACTS, titles and headings are taken out and quotes made straight, nothing else is changed. A missing or wrong fact is noted, not repaired.

**The two real pieces each prompt shows** ([v11-real.json](v11-real.json), works of the United States government): for E09 the EPA's steps for a compost pile and for a worm bin (https://www.epa.gov/recycle/composting-home); for E07 the National Park Service on solution caves (https://www.nps.gov/subjects/caves/solution-caves.htm) and the USGS on groundwater (https://www.usgs.gov/special-topics/water-science-school/science/groundwater-flow-and-water-cycle), all read 25 December 2026.

**One way, W:** the whole text in one pass at 1.0, twice on each with two seeds. A diagnosis: nobody checks these for meaning and none is for use.

**Script:** [v11.py](v11.py), version 10's with other inputs and seeds, run by [v11-quiet.sh](v11-quiet.sh) as unit `hip-v11` on Joel's laptop: capped at 12 GB, only while it is quiet, ends by itself after 10 hours.

**Pangram 4.2:** the four versions, once each. The two sources, once each, **only if two or more versions read Human.** **48 credits at most** (76 left). A text that breaks off or is under 500 words isn't sent and isn't written again.

**What decides**
- **Three or four Human, and the sources read AI:** the subjects can pass, so it was how those two texts were written. The article rules didn't stop the reviews, so it is the two together. The route for a long text is then: write it from its claims in wave 21's way, one pass, and next a way to keep the claims, judged on the whole text.
- **None or one Human:** the rewriter can't move this kind of text, one that explains or instructs without people, names or figures. Next: the same claims, told as what one named source or person says or does, to see whether that is what the reviews had.
- **Two Human:** if one text passes twice and the other never, it is the text or subject; the next run takes one more guide and one more explainer. Otherwise it is chance from run to run, and four more seeds on each count it.

**Limits known beforehand.** One subject of each kind. The writer, the prompt and the example pieces change together against wave 27's texts. Seeds matter: E07 went from 100% to 19% AI with another one.

**Prediction:** one of the four Human, an E07.

**Sent** 25 December 2026, GPT 6.3 Astra, "Très élevé", one fresh ordinary chat each: E09 at 00:51 UTC (https://chatgpt.com/c/6b2dbe11-5dc0-83ea-8dc3-7e0c17de536e), E07 at 00:52 (https://chatgpt.com/c/6b2dbe48-c780-83e8-9cab-14253b6cc703). Expected back within 20 minutes. A first send of E09 failed in the page before it reached the model ("Exceeded maximum HTTP header buffer size": a long address after `#` stays attached to the page's own requests). So carry texts to ChatGPT that way only as far as localStorage, then open a clean page.

**Astra's texts,** first answers, back by 00:55 UTC: [as written](v11-astra-raw.json), [as used](long11.json) (601 and 706 words). Title and headings are out (six in E09, five in E07) and quotes straight. All 18 and 17 facts are there by the coordinator's reading. E07 adds a little that wasn't in the facts: "one round of mutation after another" is the claim, but "weakened" and "Some vaccines contain ... Others contain instructions" are its own explanations. They stay.

**Started** 25 December 2026, 00:56 UTC, as unit `hip-v11`, from commit b992a7d. When `v11-h.log` in `~/claude-work/hip-test` ends in DONE, collect `v11-h.json`, push the texts, then check. Expected about 01:20 UTC; later if the laptop is busy.

**Collected** 25 December 2026, 01:40 UTC: the run finished at 01:16. [Every try](v11-tries.json), [the four texts as sent](batch-v11.json): 658, 769, 674 and 660 words, none broken off. Checked 01:41 to 01:43 UTC: [results](RESULTS.md).
