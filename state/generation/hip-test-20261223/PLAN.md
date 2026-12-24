# Test of a published trained rewriter (HIP) on Pangram 4.2: plan, before any output

Joel, 23 December 2026, 23:26 UTC: "yes", to downloading the released 4B model to his laptop and testing it on his ten sections. This is a test of somebody else's model, not training. Why this model: [what was tried and what exists](../TRAINED-REWRITER-LEADS-20261223.md).

- **Model:** Qwen/Qwen3-4B-Base at 906bfd4b with YixuanEvenXu/Qwen3-4B-Base-HIP-adapter at cb903e69 (both Apache 2.0), run with llama.cpp on the processor, base at 8 bits. The paper ran it at 16 bits.
- **Input:** the ten sections of [wave 29](../pairs-wave29-20261223/RESULTS.md) as they stand (T17 to T26), each 100% AI by itself on 4.2.
- **Settings:** the authors' own prompt, temperature 1.0, top-p 0.95, five rounds, each round fed the last one's output, one sample a round with a fixed seed. No picking among samples.
- **Checks:** every section after rounds 1, 3 and 5, at most 60 credits. A pass is Human Written with every window High; Human with lower windows is reported apart.
- **Meaning:** every claim of the original compared with the text of each checked round, by hand.
- **What the result decides:** 7 or more of 10 Human at some round with most claims kept is evidence that a trained model of our own could pass 4.2. 2 or fewer says this recipe doesn't, and HALO is the next thing to test. In between: which part fails, detection or meaning.
- **Not for use in his articles:** the authors ask that the adapters not be used to evade authorship checks in the real world.

**Prediction:** Human (any confidence) for 4 of 10 after round 1, 5 after round 3, 6 after round 5; all High in 1, 2 and 2; about 3 claims in 4 kept after round 1 and half after round 5.

## Amendment, 24 December 2026, 00:23 UTC (after round 1's checks, before any text it covers)

Round 1 read Human in 10 of 10 on 4.2, so rounds 3 and 5 aren't needed: they could only lose more meaning. They are dropped, unchecked. The open question is meaning. In the same laptop time the model writes five more one-pass versions of each section (`run2.py`: three at temperature 1.0, two at 0.6). Then, for each section:
1. Claude picks the most faithful of the six by comparing every claim, before any check of the new ones.
2. That pick is checked as it is.
3. Where it still changes a claim, only that clause is repaired, with the original's own words where they fit, and the repaired text is checked.

At most 43 more credits, inside the 60. **Prediction:** the picks read Human in 9 of 10; about 9 claims in 10 kept before repair; repaired, all claims kept, and 6 of 10 still Human, since one clause of a model's sank whole paragraphs in wave 29.

## Second amendment, 24 December 2026, 00:32 UTC

Joel, 00:28 UTC: "instead of just trying to get lucky and then fix it afterwards what about diagnosing the issue ... what does the model need? can we takewhat's working and figure out how to reduce the drift even if it means using it to build with a smarter larger model? brainstorm it". So picking the best of six is dropped, and the drift gets diagnosed. First cause to test: temperature. The first sample at 0.6 of all ten sections (`batch-r2t06.json`) is checked whole, none chosen. **Prediction:** Human in 5 of 10, since the texts stay much closer to the source; claims kept about 95 in 100, against about 70 at 1.0.

Third batch, 00:50 UTC: all ten sections at 0.8, and the first sample at 0.6 of three sections whose sentences Claude had spelled out first (T126, T120, T118 are T26, T20, T18 spelled out, `inputs3.json`). None chosen. **Prediction:** at 0.8, Human in 9 of 10, six all High; spelled out, 2 of 3 Human.

Fourth batch, 01:02 UTC: two sections written one sentence at a time (0.8). The small model offered two to five versions of each sentence, Claude took a version that kept the claims, and the model went on from there. Claude wrote none of the words. T26 and T23 were taken because they had drifted most at 0.8. **Prediction:** both Human, no claim changed.
