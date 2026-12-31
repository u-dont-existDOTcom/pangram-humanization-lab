# Plan, frozen before anything is written: does it hold on texts nobody here has seen, and for fewer credits?

31 December 2026, 02:00 UTC. The 15 of 15 of tonight ([RESULTS.md](RESULTS.md), 01:46) isn't a clean test: steps were added while looking at those texts. Now every step is fixed first.

**Inputs** (`inputs260.json`, ids and hashes): twelve of the 35 texts of HumanizerEval's November test that haven't been used. Rule: one of each of the ten kinds, number 5g + (g mod 5) + 1 for kind g = 0 to 9, the next free one if that is used; and because that leaves out one of the five models (GPT-6.1), its case study and its personal statement, the two hardest kinds. N02, N08, N13, N14, N19, N22, N25, N27, N33, N39, N44, N50. 23 stay unused for a last test. Only their titles were looked at.

**The way** (`run260.sh`), nothing chosen by hand:
1. Notes as before. The walk with n24, 24 tries a step (tonight 16). Three rounds of editor and writer; the editor also asks for missing points.
2. **New: the author's points come home before the first reading**, two rounds (`factmend2.py`): smallest repairs, worded in passing, each checked against the draft, a refused one tried once more.
3. First reading, all twelve.
4. Texts that aren't fully Human: the marked places anew by n24, the author's points repaired in the new places only, read again. Up to three times, always from the best version read.
5. What is still marked: small changes, each checked, refused ones made anew. Once.
6. Texts that pass but have more than 2 made up or more than 2 missing: one more round of repairs; if that turns the text, the repairs go in by halves (`parts.py`), at most four readings a text.
7. Ends when a text has used **80 credits**, or after step 6.

**What counts:**
- *Passing* (the version that would be delivered, fully Human on 4.2): 10 or more of 12: it holds. 7 or fewer: the 15 of 15 was partly luck. 8 or 9: undecided.
- *Honest*: at most 2 made up and at most 2 missing a text, mean of three counts by the strict judge. Texts above 4 in either are named.
- *Quality* by HumanizerEval's prompt, held against Phrasly's published score for the same twelve; 10 points or more is a difference.
- *Cost*: 60 credits a text or fewer would be a step forward (tonight 110).

**Known limits:** twelve texts; the tries a step and the order of repairs were both changed, so if it goes better or worse, it isn't known which did it.
