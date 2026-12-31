# Plan, frozen before anything is cut or read: back to the length of the draft; and does "this is fiction" matter?

31 December 2026, 04:30 UTC. After the test on unseen inputs (9 of 12, [RESULTS.md](RESULTS.md), 04:16) two things are open.

**Where the length comes from** (counted, no guess): the writer was asked for 36 words a note, which is 1.3 times the draft (N02: 970 for a draft of 711). After walk and editor the twelve stood at 1.4 times. Every round of new places then asked for 1.1 times the place, and got more: N02 844 to 1,287 words, N14 1,028 to 1,405, N19 818 to 1,125.

## A. Cutting only, on the eight delivered texts that are longer than 1.2 times the draft (N02 N08 N14 N19 N22 N27 N33 N39)

An editor (GPT-6.2 Sol) may take out whole sentences or words inside a sentence; he may not write a word (`trim.py` refuses anything else). First what is said twice, announcements, summings-up, comments, explanations and examples the draft doesn't have. Then a reader names the places that no longer connect, and the strict judge the author's points that are gone; for those, sentences come back. Aim: the draft's length, at most 1.2 times. No machine.

One reading each. Texts that turn: by halves (`parts.py`), at most two readings more.
- **6 or more of 8 stay fully Human at 1.25 times or less, and at most 2 points missing on average:** cutting becomes the last step of the way.
- **3 or fewer:** cutting doesn't work; the writer has to be held to the length while he writes (needs the machine).
- 4 or 5: undecided; the writer is held to the length first and cutting is only the rest.
- Quality by HumanizerEval's prompt before and after: 5 points or more is a change. Structure is the mark to watch (58).

## B. The sentence that the text is fiction

N13, N25, N50 (best 30, 42, 36) declare the whole text to be made up. The best version of each is read once more without those sentences, nothing else changed.
- At least 2 of 3 rise by 30 points or more: the sentence matters, and the benchmark's drafts are harder than users' texts.
- None rises by 30: it doesn't; the guess is wrong.
(For the test only. In a delivered text the author's own statement stays.)

Credits: about 75 for A, 28 for B, at most 100 more for halves; 571 there. The 23 unused inputs aren't touched.

## What came out of A and B (04:33 UTC)

- **A: no.** The editor cut the eight to 1.15 times the draft on average (N14 only to 1.45, not read). Of the seven read, **one stays fully Human** (N33); N02 94, N08 93, N22 66, N19 50, N27 44, N39 39. By the mark (3 or fewer of 8) cutting afterwards doesn't work; the halves aren't tried, at most two more could come back.
- **B: no, 0 of 3.** Without the sentence N13 12 (before 30), N25 37 (42), N50 35 (36). The guess was wrong.

## C. The writer held to the length while he writes (frozen 04:45 UTC, before anything is written)

The same twelve inputs, the same notes, the same steps as [PLAN-UNSEEN.md](PLAN-UNSEEN.md), so it can be held against it. Only this is different:
1. He is asked for the draft's length (before: 36 words a note, 1.3 times the draft), with "explain" and "colour" at *some*, not *many* (both are settings he was trained with).
2. The walk counts every word above the draft's words a note against a continuation; it ends at 1.2 times.
3. The editor no longer expects "more explanation", and may object to three sentences where one does; a revised paragraph may be at most 1.3 times the old one.
4. A marked place is asked for at 0.9 times its length.

**First reading, all twelve** (before: 3 of 12 fully Human, mean 50, 1.4 times the draft): mean below 25: the length costs the pass, stop and think. Otherwise two rounds of places, no third, no small changes.
**After two rounds** (before: 8 of 12, 1.6 times): 8 or more fully Human at 1.25 times or less on average: it becomes the way, and the last clean test comes next. 5 or fewer: the length costs the pass. 6 or 7: undecided.
**Honest:** at most 2 made up, at most 2 missing. **Quality:** 72 before, structure 58.
Credits: about 100 for the first reading, 150 for the rounds; 483 there. Machine: about $3.

**Limit:** the inputs have been seen, so a good result here still has to hold on unused ones.

### First reading of C (05:35 UTC, checks 281)

| | N02 | N08 | N13 | N14 | N19 | N22 | N25 | N27 | N33 | N39 | N44 | N50 | mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Human % at the draft's length | 62 | 72 | 37 | 0 | 0 | 0 | 0 | **100** | **100** | 7 | 42 | 0 | **35** |
| words / draft | 1.05 | 1.02 | 1.04 | 1.16 | 0.98 | 1.09 | 0.97 | 1.13 | 1.29 | 1.21 | 0.92 | 1.14 | **1.08** |

2 of 12 fully Human (before: 3 of 12, mean 50, 1.4 times). The length is kept, the first reading is lower but above the stopping mark of 25. True to the draft before any round: 0.4 made up, 1.8 different, 0.2 missing a text. So the two rounds of places run as planned; round 1 (checks 282) started 05:35.

### After round 1 of places (06:08 UTC, checks 282)

| | N02 | N08 | N13 | N14 | N19 | N22 | N25 | N27 | N33 | N39 | N44 | N50 | mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Human %, best version so far | **100** | 79 | 38 | 47 | 29 | 37 | 0 | **100** | **100** | 7 | **100** | 0 | **53** |
| words / draft | 1.22 | 1.13 | 1.21 | 1.47 | 1.32 | 1.21 | 1.05 | 1.13 | 1.29 | 1.33 | 1.23 | 1.16 | **1.23** |

4 of 12 fully Human. (N39's new version read 0; its best one is still the first, 1.21 times.) The places came out longer again although they were asked for at 0.9 times. True to the draft: 0.4 made up, 1.3 different, 0 missing a text. Round 2 (checks 283) started 06:07, the last one.

**Looked at on the side, no credits:** N25 and N50 (0 %) start sentence after sentence with the same words. Counted over all 109 texts read so far (`anaph.py`): the same first word as the sentence before in 7.6 % of the sentences of fully Human texts, 14.1 % of those below 10 %. But inside mixed texts the parts marked human have 10.2 % and the parts marked AI 10.8 %, and N22 once read 77 with 38 %. So it goes along with failing texts and isn't what turns a passage. Not the cause to work on.

### After round 2, the last (06:36 UTC, checks 283)

| | N02 | N08 | N13 | N14 | N19 | N22 | N25 | N27 | N33 | N39 | N44 | N50 | mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Human %, best version | **100** | **100** | 38 | 47 | 37 | **100** | 0 | **100** | **100** | **100** | **100** | 0 | **68** |
| words / draft | 1.22 | 1.17 | 1.21 | 1.47 | 1.35 | 1.27 | 1.21 | 1.13 | 1.29 | 1.62 | 1.23 | 1.10 | **1.27** |

- **Passing: 7 of 12. Undecided by the frozen marks** (8 or more: the way; 5 or fewer: length costs the pass). The longer way had 8 of 12 at this point.
- **Length: 1.27 times on average, just above the mark of 1.25**; the seven that pass 1.28, the same seven in the longer way 1.58. N39 is still at 1.62.
- **Honest: yes.** 0.8 made up, 1.7 different, 0.1 missing a text (three readings each). N19 alone has 5 made up, from its last round.
- **Quality 75.2** on all twelve. On the seven that pass, against the same seven of the longer way: 75.4 to 72.4, structure 67 to 60. Below the 5 points that count as a change.
- Credits 265, machine $2.78 (22 and 23 cents a text).

**What follows from it, as a proposal:** the draft's length first; whoever doesn't get through can be offered the longer version. N14 and N19 passed only at 2.1 and 1.5 times. That would have been 9 of 12 here, but it is counted after the fact from two runs, so it is no rate.

## Joel on length, 31 December, 11:41 UTC

"i think 1.25x the original length may not be inappropriate, but it depends really on how condensed the original is. AI tends to condense into tidy listicles which pangram hates."

So 1.25 times is no ceiling, and **7 of 12 at 1.27 times is fine as far as length goes.** No more work on length for its own sake; how much room a text gets should follow from how condensed the draft is. (The twelve inputs here are all about equally condensed, 27 to 32 words a point, so they can't show that.)

**What he does himself** (`joel-rewrites/length.py`, his rewrites of 124 passages of 25 words or more): 1.10 times as long all in all, the middle one 1.08; 71 between 0.9 and 1.1, 42 between 1.1 and 1.3, 10 over 1.3, 1 under 0.9. Sentence length, share of content words, lists and numbers don't say which passages grow (all correlations between -0.12 and +0.12). Reading the eight that grew most does: numbers 99, 88, 92, 117, 71, 104, 93, 118.
- **A row of abstract nouns becomes what somebody does or asks.** 99 (2.0 times): "conscious agreement, unconscious receptivity, emotional compliance, legal and ethical consent" becomes four questions to the reader, one for each.
- **A clipped instruction gets its person, its object and its how.** 88 (1.6), 117 (1.5): "Then feed the new healthy bacteria" becomes "You’ll need to feed a lot of different kinds of bacteria too."
- **An order becomes a question he puts to the reader.** 71 (1.4): "Look at what you contributed to how things turned out" becomes "See if you can understand what you did that helped bring the relationship to that point".
- No new facts in them. The extra words are the ones a list leaves out.

That is what the hard texts are full of (rows of abstract points). Whether it carries them too is what his own versions of them will show; he is working on them now.
