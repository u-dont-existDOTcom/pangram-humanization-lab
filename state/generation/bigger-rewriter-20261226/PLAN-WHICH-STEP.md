# Plan, frozen before anything is read: does our writer fail on the hard texts, or does the editing turn them?

31 December 2026, 06:40 UTC. After [PLAN-LENGTH.md](PLAN-LENGTH.md) C five of twelve texts don't pass: N13 (best 38), N14 (47), N19 (37), N25 (0), N50 (0). N13, N25 and N50 failed in run 260 too, in every version that was read. But what was read there and here was always the text **after** two steps with GPT: the loop of editor and writer, then the repair of the facts. What the writer wrote himself was never read.

**Counted, no credits** (share of words that stay, from the writer's own text to the one that was read): N50 0.51, N13 0.58, N39 0.66, N44 0.73, N25 0.77, N02 0.78, N33 0.79, N27 0.80, N14 0.82, N19 0.83, N22 0.83, N08 0.90. The two most rewritten ones never passed. But N14 and N19 read 0 with 0.82 and 0.83, and N27 and N33 100 with 0.80 and 0.79, so this alone doesn't settle it.

## A. The writer's own text of the five (`state280.json`), one reading each, about 37 credits (checks 284)

Edited, first reading (checks 281): N13 37, N14 0, N19 0, N25 0, N50 0; mean 7.

- **At least 3 of 5 higher by 30 points or more: the editing turns them.** Then the way changes: go from the writer's own text, bring the author's points home one at a time, and a repair only stays if the text doesn't fall.
- **None or 1 of 5:** the editing isn't it, the writer can't do these texts from these points. Then the next step is about the writer (what he is given, or what he learned).
- 2 of 5: differs by text; B only for those two.

## B. Only where A rose by 30 or more: the text after the loop, before the repair of the facts (`plain280.json`), one reading each

Says which of the two steps did it: whichever one the reading falls at by more than half of the whole fall.

**What it doesn't say:** the writer's own texts are less true to the draft (made up, different and missing are counted alongside), so a pass here is no result, only a direction.
Credits: 218 there, at most 75 for A and B.
