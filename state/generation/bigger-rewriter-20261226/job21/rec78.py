R = '../repo/state/generation/bigger-rewriter-20261226/RESULTS.md'; s = open(R).read()
s = s.rstrip() + '''

## 11:40 UTC, 28 Dec: the learning round took the rows and half of the inventions away, and made the texts too long. Pangram is still signed out, so whether they pass is open

**What was done** (`job21/`). The bigger writer wrote 640 articles it had never met ten times each (6,400 texts). Both our detectors and the count of rows put the ten in order; gpt-oss-120b read 4,476 of them against the notes. That gave 944 pairs of a better and a worse try: 776 where the better one reads more like a person's points at equal clearness (8.4 and 8.5 of 10), 168 where it is the clearer and truer one. One round of preference learning on them, 37 minutes. On 48 pairs it had not learned from, it now prefers the better try in 88%. No Pangram reading went in.

**The same forty drafts before and after, 16 tries for each of two settings, nothing chosen:**

| | before | after | after, asked for 0.6 of the length |
|---|---|---|---|
| rows of bare items per 100 words | 1.21 | **0.41** | 0.49 |
| both own detectors like it | 2% | 11% | 8% |
| length against the draft | x1.18 | **x1.87** | x1.51 |
| finished within the limit | 96% | 86% | 91% |
| chat words and exclamation marks per 100 words | 0.06 | 0.05 | 0.05 |
| the word "I" and its kin per 100 words | 0.15 | 0.09 | 0.07 |

The detectors' liking is only a hint, since the writer was taught to please them.

**Claude Haiku as careful reader**, 48 texts of each kind, side by side in the same call, at random (`rate22.py`):

| per article | clear (of 10) | senseless | wrong | invented | left out | could go without loss | words |
|---|---|---|---|---|---|---|---|
| before | 6.6 | 1.1 | 1.0 | 2.3 | 2.8 | 4.7 | 924 |
| after | 5.8 | 1.1 | 1.2 | 1.5 | 3.1 | 7.4 | 1,374 |
| after, asked for 0.6 of the length | 6.4 | 0.8 | 1.0 | **1.2** | 3.2 | 5.7 | 1,173 |

**What it says**
- The writer now says what a thing is good for instead of naming it in a row. That is what Joel described at 07:07 on 27 Dec, and it learned it without being told.
- The forum voice of 26 Dec did not come back.
- It invents about half as much.
- The price is length. The better tries were only 7% longer than the worse ones (x1.05 and x0.98 of the length asked for), and the round made far more of that than it was worth. Asking for less helps only partly. Longer means more sentences that could go, and that is what makes the clearness drop.

**The remedy is ready and not run yet** (`job21/pairs22.py`): the same tries paired again so that the better one keeps to the length asked for and is the shorter one in every second pair at least. 774 pairs, better one x0.99, worse one x1.01, longer in 44%. It costs about $2 to run. It waits for Pangram: if the taught writer doesn't pass more often than before, the money is better spent elsewhere.

**Waiting for Pangram:** [`checks77.json`](checks77.json) and [`checks78.json`](checks78.json) (the best of 64 tries before the round, 40 drafts, 355 credits) and [`checks79.json`](checks79.json) (the taught writer alone, at random: the 12 fresh drafts and the same twelve hard old ones as at 06:32, 255 credits). To be compared with 5 and 3 of 12 for the fresh and 0 of 12 for the hard ones.

**Machine:** given back at 11:34, $7.96 for all of run 18 (detector, 2,560 tries, repairs, second look at the notes, learning round). The adapters `n21`, `n21-half` and `w16` are home and proved whole. No machine is rented now.
'''
open(R, 'w').write(s + '\n')
