# Version 12: the guide and the explainer, told through one named person (frozen 25 December 2026, before anything is written)

**Question.** [Version 11](PLAN-V11.md) had E09 (wet-weather bicycle) and E07 (vaccination) written anew from their claims, and one of four passes read Human. By its rule the next thing to try is the same claims, told as what one named person says or does, because that is what the reviews had and these two don't: every pass on a review read Human, eight of eight by this way.

**Sources.** GPT 6.3 Astra at "Très élevé" writes both, once each, in a fresh ordinary chat outside any project. The prompts are version 11's word for word, with the same facts, corrections and real pieces, except for the kind of text and one added paragraph on how it is told: E09 through Alex, the fictional commuter who is already in its facts, E07 through Marta Lindqvist, an invented immunology teacher speaking to an evening class. Each text has to say that its person is fictional, and nobody real is given words. [Prompts](v12-prompts.json), [script](v12-build.py). The first complete answer counts. The list after FACTS, titles and headings are taken out and quotes made straight, nothing else is changed. A missing, wrong or added fact is noted, not repaired.

**One way, W:** the whole text in one pass at 1.0, twice on each with two seeds. A diagnosis: nobody checks these for meaning and none is for use.

**Script:** [v12.py](v12.py), version 11's with other inputs and seeds, run by [v12-quiet.sh](v12-quiet.sh) as unit `hip-v12` on Joel's laptop: capped at 12 GB, only while it is quiet, ends by itself after 10 hours.

**Pangram 4.2:** the four versions, once each. The two sources, once each, **only if two or more versions read Human** and the credits left cover them. **47 credits at most,** which is all that is left. A text that breaks off or is under 500 words isn't sent and isn't written again. Nothing is bought: if the credits run out, the checks stop.

**What decides.** E09 carries the most weight, because it has read 100% AI every time, while E07 has moved with the seed (100%, 19%, 69% and 0% AI).
- **E09 Human twice:** the telling is what mattered. A long text for the rewriter then needs somebody in it, and the next step is a way to keep the claims, judged on the whole text.
- **E09 Human once:** a lead. Four more seeds on E09, told both ways, count it.
- **E09 never Human:** a person in the text doesn't help it, whatever E07 does. Stop working on these two texts. Next is a count instead of a cause: one pass on new long texts of several kinds, written from claims in wave 21's way, to learn what share passes at all and which kinds.
- E07 Human twice, with E09 never, is noted as a lead only.

**Limits known beforehand.** One subject of each kind. The person, the kind of text and more past tense come together. E07 can pass by chance.

**Prediction:** two of the four Human, both E07.

**Sent** 25 December 2026, GPT 6.3 Astra, "Très élevé", one fresh ordinary chat each, as text in the message box: E09 at 01:46 UTC (https://chatgpt.com/c/6b2dcaec-237c-83e8-9a6c-e34ca49ea7c8), E07 at 01:47 (https://chatgpt.com/c/6b2dcb0b-e880-83ea-8eae-04d38f06750b). Expected back within 20 minutes.

**Astra's texts,** first answers, back by 01:51 UTC: [as written](v12-astra-raw.json), [as used](long12.json) (640 and 708 words), matching the hashes taken in the page. Title and four headings are out of each and quotes straight. All 18 and 17 facts are there by the coordinator's reading, and both say the person is fictional. Telling it through Alex makes some general advice into things Alex did or recommends, for example choosing a supple rubber compound; no new number or event was added. They stay.

**Started** 25 December 2026, 01:52 UTC, as unit `hip-v12`, from commit 1695d1d. When `v12-h.log` in `~/claude-work/hip-test` ends in DONE, collect `v12-h.json`, push the texts, then check. Expected about 02:20 UTC; later if the laptop is busy.

**Amended** 25 December 2026, 02:01 UTC, before any check, after Joel wrote: "Telling the facts thru a named fictional person isn't necessary to bring it human." So nothing gets built on it. The run was already going and costs nothing, so it finishes and its four versions are checked as planned, as a diagnosis only. The rule above for "E09 Human twice" and the seeds for "E09 Human once" no longer apply. **Whatever the four read, version 13 is the count:** one pass on new long texts of several kinds, written from claims in wave 21's way, with nobody added who isn't in the facts.
