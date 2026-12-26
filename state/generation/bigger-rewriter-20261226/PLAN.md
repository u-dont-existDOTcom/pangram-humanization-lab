# Is the direction right? Three questions, answered before any more rounds (26 December 2026)

Joel, 13:01 UTC: "There is no money limit on vast btw it auto recharges. The limit is simply whether the approach is working or whether we are going in a wrong direction."

[Run 2](../polished-pairs-20261226/RUN-2-LOG.md) ended with 8 of 15 short passages and 0 of 16 whole texts Human on Pangram 4.2. The 8 were the best of 32 tries; the 5 of 15 before them were one try each, so they don't show that the rounds helped.

**1. Did the rounds help on Pangram at all?** The rewriter before any round (number 20) against the one after the last (47): the same 61 passages of two or three paragraphs, 106 to 241 words, from 16 texts by six models; one try each, nothing chosen. About 135 credits a version.

- 47 passes at least 8 more of the 61 than 20 does (one-sided, about 5%): rounds work, and the next ones run against the bigger detector.
- Fewer: rounds against our small detectors bought better facts but no passes, and are over.

**2. Does the bigger detector (Qwen3-4B, trained on everything our rewriters wrote) pick what Pangram passes?** Number 47 again, the best of 32 tries by the bigger detector alone, among those of the right length. Compared with 47's one try. If it passes no more, that detector can't lead any training either.

**3. Is the 4B too small?** The same recipe and the same 8,003 pairs on Qwen3-14B-Base (Apache 2.0), without any round, against number 20: one try each on the same 61 passages, and the same strict claim check. Bigger wins if it passes at least 8 more, or as many with at least a third fewer claims different.

Pangram's readings decide between directions. They choose no training text and train nothing, as before.
