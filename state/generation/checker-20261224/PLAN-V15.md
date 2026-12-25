# Version 15: near-copies left out before the judge, and four texts nobody picked for passing (frozen 25 December 2026, before any of its texts is written)

**Questions.** (1) In [version 14](RESULTS.md) three of four texts read Human with every claim kept, and the fourth, the reply K5a, read 100% AI. The version taken for it had 86% of its words in runs of six or more from the source. Does the reply pass if such a copy can't be taken? (2) The four texts of version 14 were known to pass in one pass. What does the same method do on four new ones of the kinds people put through a humanizer?

**Texts.** K5a again, and four that don't exist yet: advice in a blog post on electricity bills (N1), an explainer on noise-cancelling headphones (N2), a travel article on Porto (N3) and an opinion column on meetings (N4). ChatGPT, latest model at "Très élevé", writes them from [one plain sentence each](v15-prompts.json), as a customer would, one fresh temporary chat each. The first complete answer counts; quotes are made straight, nothing else changes. Their facts aren't checked: what counts is whether the rewrite says what the source says. A guide and an explainer are in on purpose, because those are the kinds that failed before (E09, E07).

1. **Whole-text versions (free, laptop).** Eight seeds of the one pass at 1.0 for each new text. K5a has its eight.
2. **The copy limit, the one change.** Before the judge sees anything, a version is left out if more than **50%** of its words are in runs of six or more words from the source ([v14-copy.py](v14-copy.py)), and so is one that breaks off. In versions 2 to 14 no long text above 47% was checked but K5a's, at 82%. If fewer than three versions are left, that is written down and eight more seeds are run, once.
3. **Choosing, repairing, counting** as in [version 14](PLAN-V14.md), steps 2 to 4: ChatGPT lists each version's problems, one chat a text; the fewest is taken, ties by lowest seed; each sentence with a problem gets 16 versions and the judge takes a faithful one or none; one round. Claude's count, then the blind second reader, both on record before any check. The finished text's copied share is noted, not used to choose again.
4. **Pangram 4.2, by the API.** Each finished text once: about 26 units. For each that reads AI, the version it was made from, before repair, once: does the free pass fail on that text, or did the repair cost it? **At most 40 units in all, $2.00**; if that runs out, K5a first, then N1 to N4 in order. The sources aren't checked: every text by this model that was has read 100% AI on 4.2.

**What decides**
- **K5a Human:** the copy was the reason, and the limit stays. **K5a AI and its unrepaired version Human:** the repair cost it. **Both AI:** this kind passes only sometimes, whatever is copied.
- **Four new texts, all Human and no claim changed by both readers:** step 1 of [the product route](../PRODUCT-ROUTE-20261224.md) is passed with ChatGPT as the judge. Next, a hosted open judge is put to Joel.
- **Two or three:** the method is good for the kinds that pass, which are named. Next, eight more seeds on the failing kind, checked without repair, to see whether any version of it ever passes.
- **None or one:** the method works on fact sheets and letters but not on what people would bring. More versions and better judges won't change that; the rewriter itself has to. That is training, and it is put to Joel with this evidence.
- **A text whose best version needs more than 40% of its sentences redone** stops there and counts as a fail.

**Limits known beforehand.** One text of a kind, one reading each. Judge and second reader are the same model that wrote the sources. K5a's eight versions have been read before.

**Prediction:** K5a Human; two of the four new ones Human, N3 and N4; no claim changed by both readers.

**The four texts,** 25 December 2026, 06:00 to 06:04 UTC: [as used](long15.json), 508 to 531 words, straight quotes the only change. The first answer to N2 was lost before anyone read it (its tab was reused), so N2 is the second one.

**Amended 25 December 2026, 06:09 UTC, before any version of the new texts was read.** The terms a repaired sentence must keep word for word were to be listed by the small model, as in version 14. For N1 and N4 it listed ordinary phrases ("monthly budget", "energy prices", "definitive answer"), which would make the repairs copy the source. So the strong judge lists them, in one fresh chat, with [this prompt](v15-terms-packet.json). K5a keeps its list from version 14. The whole-text step doesn't use the terms.

**How the judging of N1 to N4 went,** 25 December 2026, 07:48 to 08:05 UTC. The first three chats lost their connection before they showed any verdict; the same prompts went into fresh chats. Those broke off as well, after N1 A to C, N2 A and N3 A to C, each with its total line. These seven verdicts count. The other 25 rewrites, N4's among them, are judged in chats of two or three with the same instructions and letters ([packets](v15-judge-packets-N2.json)), written before any of them was sent. Nothing about choosing changes.

## Step 3 and Claude's count, before the second reader and before Pangram (25 Dec 2026, about 08:30 UTC)

**N1, N3 and N4 stop here.** In every one of their versions the judge finds half or more of the sentences changed ([table](v15-judge.md)). By the rule above they count as fails, and nothing of them goes to Pangram.

**N2 is a close call.** Its best version has 17 problems, in 13 of 34 sentences (38%); with the two sentences that carry something invented it is 15 (44%). The rule doesn't say how to count those, so it goes on, and a pass would be reported with that note.

**K5a** goes on: the judge took a rewrite for four of the five sentences and none for S1, which carries the source sentence ([choices](v15-choices.txt), [text and hash](batch-v15.json)). 57% of its words are now in copied runs of six or more (47% before the repair, because the source's S1 went in). Claude's count: no claim changed, four shades moved: 5 "too large a proportion of" the pension for "out of" it; 11 "were" for "had been" unaware; 12, 13 and 15 "explanation" for "account"; 16 "at that time" for "at the time of these dealings … in 2001".

**K5a, the second reader** (08:31 UTC, before Pangram; [answer](v15-second-K5a.txt), [order](v15-second-order-K5a.json)): claims changed 4 before the repair, 0 after it. With Claude's 0, no claim is changed by both readers.

**N2, Claude's count** (09:02 UTC, before the second reader and before Pangram). The judge took a rewrite for 14 of the 15 sentences and none for S18, which carries the source sentence. 34% of the words are in copied runs of six or more. No claim changed; six shades moved: 3 "simple" for "surprisingly simple"; 13 "the same principle" for "a similar idea", and "sounds" for "unwanted sounds"; 16 "works out" for "analyses"; 19 "very" for "extremely" quickly; 34 "crank up the volume" for "increase the volume excessively".

**N2, the second reader** (09:01 UTC, before Pangram; [its lines on the finished text](v15-second-N2.txt) and the total for the other, [order](v15-second-order-N2.json)): claims changed 16 before the repair, 0 after it. With Claude's 0, no claim is changed by both readers.

## Step 4, Pangram 4.2 (25 Dec 2026, 08:31 to 09:03 UTC)

K5a 100% Human. N2 100% AI, and so is the version it was made from. [Readings](v15-readings.json), 17 units. The best free passes of N1, N3 and N4 were then checked under [version 16's amended plan](PLAN-V16.md), 20 units: all three 100% AI ([readings](v16-readings.json)). By the rule above: K5a's copy was the reason, and none of the four new texts passes. [Results](RESULTS.md).
