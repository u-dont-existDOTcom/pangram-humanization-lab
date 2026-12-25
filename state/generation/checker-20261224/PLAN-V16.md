# Version 16: the same pass, less random, on ordinary ChatGPT prose (frozen 25 December 2026, before the rewriter runs)

**Question.** The method keeps every claim and reads Human on four texts written from a list of facts ([versions 14 and 15](RESULTS.md)). On four texts written from one plain sentence, the kind people bring, the free pass at temperature 1.0 changes half to all of the sentences, so there is nothing to repair. On Joel's ten short sections, less randomness cut the changed claims from about 18 of 60 at 1.0 to 9 at 0.8 and 3 at 0.6, and still 10, 10 and 9 of 10 read Human ([first test](../hip-test-20261223/RESULTS.md)). Does that hold for a whole text of about 520 words?

**Texts.** The four of version 15: electricity bills (N1), headphones (N2), Porto (N3), meetings (N4). [Sources](long15.json).

1. **Whole-text versions (free, laptop).** Four seeds at 0.8 and four at 0.6 for each. Everything else is as in version 15.
2. **The copy limit** of version 15: a version with more than 50% of its words in runs of six or more from the source is left out, and so is one that breaks off.
3. **The judge** as in version 15, in chats of four versions at most, because the connection breaks off on long answers. The two temperatures are mixed at random and the judge isn't told. The version with the fewest problems is taken, ties by lower temperature, then lowest seed.
4. **Repair, counts and second reader** as in version 15, for each text whose best version needs 40% of its sentences redone or fewer. A sentence that carries something invented counts as one to redo.
5. **Pangram 4.2, by the API.** Each finished text once. For a text that reads AI, the version it was made from, once. For a text that stops at step 4, its best version once, because that tells whether this rewriter can pass on it at all. **At most 45 units, $2.25.**

**What decides**
- **Three or four of the four finished, Human, and no claim changed by both readers:** step 1 of [the product route](../PRODUCT-ROUTE-20261224.md) is passed with ChatGPT as the judge. A hosted open judge is put to Joel, with the running cost.
- **Two:** the same on four more texts before anything else.
- **None or one, because the claims still move:** a 4B rewriter trained on news, encyclopedias, abstracts and books doesn't carry this kind of prose at any setting. The rewriter itself has to change. That is training, and it is put to Joel with this evidence.
- **None or one, because the faithful ones read AI:** faithfulness and passing pull against each other in this rewriter. The answer is the same, training, but the pairs then have to teach both at once, and the note to Joel says so.

**Limits known beforehand.** Four texts by one model, one of each kind, one reading each. Judge, second reader and writer are the same model in different chats.

**Prediction:** at 0.6 the best versions have a third as many problems as at 1.0; two of the four finished texts Human.

**Amended 25 December 2026, 09:05 UTC, before any version of this run exists.** Version 15's headphones text (N2) reads 100% AI after its repair, and so does the version it was made from, at 1.0 and with 16 claims changed. In the first test the share of Human never rose as the randomness fell. So the first question is whether the free pass at 1.0 passes on the other three at all. **Before the laptop run:** the version the judge found best at 1.0 for N1 (seed 2), N3 (seed 7) and N4 (seed 5) goes to Pangram 4.2 once, as it is, about 20 units, out of the 45.
- **None Human:** the run is called off. At no setting does this rewriter pass on this kind of text, and that is what goes to Joel.
- **One or more Human:** the run goes ahead, on those texts only.

Prediction: N3 Human, the other two AI.

**Called off, 25 December 2026, 09:04 UTC.** All three read 100% AI, High in every word but 13. The laptop run never started and its unit is stopped.
