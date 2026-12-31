# Plan, frozen before anything is written: can the writer who passes also keep to the draft?

30 December 2026, 22:05 UTC. n24 passes where n23 fails (6 of 8 against 1 of 8, and 4 of 5 of its most faithful tries), but a whole first writing by it leaves out 13.6 points and makes up 15.0. By HumanizerEval's prompt that is 46 to 53 of 100, about WriteHuman's level (48), far below Phrasly (72). So it is no way for us as it is. The question is whether its content can be held without losing the pass.

**The walk** (`walk210.py`): n24 writes a text in steps of about 200 words. At each step sixteen continuations; a reader (Claude Sonnet) says of each which notes it covers and what it makes up, says differently, repeats or leaves odd; the most faithful one is kept and n24 goes on from there. Pangram isn't asked at any step. Then three rounds of editor (GPT-6.2 Sol) and writer (n24) as before, and the editor now also asks for points that are missing.

All fifteen inputs of [PLAN-SAME-INPUTS.md](PLAN-SAME-INPUTS.md). Same notes, same requests.

**First what costs no credits** (same strict judge as always, a text, after the editor; n23 had 2.3 made up, 4.5 different, 1.3 missing; quality 65.5 before the last reader):
- made up and missing both 4 or fewer, and quality at least 60: it is read on Pangram.
- made up or missing above 7: n24 can't be held to a draft; no reading.
- between: the reading decides whether more rounds are worth it.

**Then the reading.** At the same place n23 had 3 of 15 fully Human, 51% on average.
- 10 or more of 15: n24 with the walk becomes the way. 6 or fewer: it doesn't help. 7 to 9: undecided, go on with the marked places.
- With the credits there are now (56) five are read first, chosen before any is written: the hardest kinds N15, N24, N38, N40, N47 (n23 at the same place: 0, 0, 68, 0, 47). They are part of the fifteen.

**Limits:** the reader of the walk and the strict judge are the same model with different questions. If it passes, it isn't known whether n24 or the walk did it, until n23 has walked too.

**Added 31 December, 00:36 UTC, before the next texts are written or read.** The fifteen first readings: 8 of 15 fully Human, 85% on average (n23 at the same place: 3 of 15, 51%). By the marks above undecided, so it goes on with the marked places:
1. The seven that are marked: the marked places anew by n24 (`place220.sh`), then small changes, each checked against the draft (`smallcheck.py`, `smallagain.py`), up to three rounds, always from the best version read.
2. All that pass: `factmend.py` brings the author's points home (made up out, different put right, missing put in, smallest change, each one checked), two rounds; then the last reader; then they are read again. Where a text turns, the changes in the marked paragraphs go back, twice at most, as before.

**What counts at the end** are the marks of [PLAN-SAME-INPUTS.md](PLAN-SAME-INPUTS.md), for the versions that would be delivered: 14 or 15 of 15 level with the best, 11 or fewer clearly behind, 12 or 13 undecided; and at most 2 made up and 2 missing a text by the strict judge, otherwise the pass isn't honest.
