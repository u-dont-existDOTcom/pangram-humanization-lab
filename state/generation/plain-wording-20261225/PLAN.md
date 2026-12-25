# What do the tools that pass 4.2 do to a sentence that ours doesn't? (25 December 2026)

Joel, 20:14 UTC: "no, you're going wrong, none of this is required, check my rules". Joel, 20:15 UTC: "phrasly also is able to beat pangram 4.2 pretty rliably it never asks you to add something". So the direction "the user gives points of their own" is withdrawn, and the question is what the writing does wrong.

**Read for this:** five texts models wrote from a bare subject (HumanizerEval's December inputs 001, 007, 019, 026, 044), each beside WriteHuman's rewrite, all five 100% Human on 4.2 ([wave 27](../emulate-wave27-20261223/RESULTS-AB.md)). The bicycle one also beside our own two versions that read AI. The site's texts aren't copied here.

**What WriteHuman does, in all five:** it keeps the subject, the points and nearly always their order, and adds next to nothing. It says each point again in plain, everyday words. The figures of speech go ("like sandpaper", "transparent glass", "a force, not a destiny"), and so do the packed noun phrases ("mechanical peace of mind"), the slogans at paragraph ends and the evened-out lists. Ours keep those phrases: "supple rubber compound", "like sandpaper", "a grinding paste", headlights that "sweep across" an intersection. It pays for this with details: the glass on the road, where the lights go, the electronics that short-circuit.

**The try, on one passage at a time (his rule for a new strategy):** N1, the electricity bill, 100% AI in every version so far. Paragraphs 3 and 4 together, and paragraph 5, said again in plain words by Claude with every fact kept and nothing added. `S` is ChatGPT's paragraph by itself, `P` the plain one. One check each, 4.2, web app.

**Predictions:** S34 and S5 AI. P34 Human, 3 in 10. P5 Human, 3 in 10. General models have passed 1 of 30 so far, so a pass would be news and a miss would not.

## Added 20:34 UTC: the same rewriter on short passages

Variant A turned one 120-word passage of N1 Human and failed on two others, so length is the next thing to look at. N1 to N4, two paragraphs at a time, one try each at 1.0, nothing chosen, then put back together. Checked: each passage alone and each whole text. `short.py` lost paragraphs 5 and 6 of N1 and N4 through a mistake with a list; `short2.py` wrote them, same setting and seed.

**Predictions, before the checks:** 5 of 16 passages Human, none of the four whole texts Human from end to end.
