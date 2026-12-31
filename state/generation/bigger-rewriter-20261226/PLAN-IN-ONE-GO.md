# Plan, frozen before anything is written: do the hard texts fail because they are written in steps?

31 December 2026, 07:10 UTC. After [PLAN-WHICH-STEP.md](PLAN-WHICH-STEP.md): N13, N14, N19, N25 and N50 fail in the writer's own words already (24, 0, 0, 0, 28; mean 10), so it isn't the editing.

**What we have, counted for nothing** (`whole_vs_walk.py`, `draftwords.py`, 125 versions already read):
- On 30 December (22:06) n24 wrote eight hard texts **in one go**: 90% on average, 6 of 8 fully Human; the most faithful of its eight tries 4 of 5. Since then he writes in **steps of 200 words**, the most faithful continuation of 16 or 24 each time. Nobody has ever put the two side by side on the same inputs.
- Inside the same input, versions that read 90 or more are longer than those below 50 in 10 of 10 inputs, and carry fewer three-word runs of the AI draft in 9 of 10.
- Inside one text the parts marked AI carry a little more of the draft's wording (8.7 against 7.2% of the three-word runs, 36 of 54 texts). Small, and N50 and N14 fail with hardly any of it (3%). Not the cause by itself.

**Why it could be the steps:** whoever picks the most faithful continuation every 200 words takes the point-by-point one each time; the writer never gets to weigh one point against another over the whole text.

## Two arms, the five hard inputs, n24, 24 tries each, the most faithful try is read (fewest made up, different and missing together, strict judge)

| arm | prompt | held against |
|---|---|---|
| **K** | exactly the prompt of run 280: explain and colour *some*, the draft's length | the writer's own walked texts of run 280: 24, 0, 0, 0, 28; faults 17.3 a text |
| **G** | exactly the settings of 30 December: explain and colour *many*, 36 words a note | first reading of run 260 (same settings, walked and edited): 0, 21, 0, 0, 30 |

Tries that don't end, that repeat themselves or that are shorter than 0.7 times what was asked aren't looked at.

**What counts, for each arm:**
- **At least 3 of 5 higher by 30 points or more than what they are held against: the steps are the trouble.** Then the way for texts that fail begins with one go, and the author's points come home afterwards, one at a time.
- **None or 1 of 5: the steps aren't it.** If that holds for both arms, neither editing nor steps nor length nor settings explain these texts, and what is left is what the writer has learned.
- 2 of 5: undecided.
- Yes for G and no for K: it needs the room.
- A pass with more than 28 faults (the level of 30 December) is bought with the author's points and counts only as a direction.

Credits: about 80 of 181. Machine: about 60 cents, given back as soon as the tries are home.

## What came out (07:44 UTC, checks 290, 81 credits, machine $0.44)

| | N13 | N14 | N19 | N25 | N50 | mean | faults a text |
|---|---|---|---|---|---|---|---|
| in steps, run 280 (the writer's own words) | 24 | 0 | 0 | 0 | 28 | 10 | 17.3 |
| **K: the same prompt, in one go** | [0](https://www.pangram.com/history/90c4d0f7-9a72-4a0a-b016-43b4e17574c7) | [93](https://www.pangram.com/history/7fddb823-b28c-42eb-837b-5513d63fc69e) | [0](https://www.pangram.com/history/d277b3f2-6c24-49e2-8ee5-8c4e6dbdab65) | [39](https://www.pangram.com/history/d9890d1b-e610-498c-a9fd-c894fecbabb8) | [92](https://www.pangram.com/history/e829c110-ae2d-4054-8967-259c1308c683) | **45** | 19.0 |
| in steps, run 260 (first reading, edited) | 0 | 21 | 0 | 0 | 30 | 10 | |
| **G: the settings of 30 December, in one go** | [100](https://www.pangram.com/history/5a010968-4a99-4f32-bdc5-ff2c41113a5b) | [19](https://www.pangram.com/history/99728f35-2975-40b9-b775-9ef12e7ad434) | [38](https://www.pangram.com/history/0abc58e9-b858-44d8-86be-fd4167f7f755) | [0](https://www.pangram.com/history/38abb254-e15a-4901-9f45-f39b883a0eb1) | [51](https://www.pangram.com/history/d4b1cf62-8be0-45b7-a9e5-62be6e595a91) | **42** | 21.4 |

- **K: 3 of 5 higher by 30 or more (N14 +93, N50 +64, N25 +39). By the frozen mark: the steps are the trouble.** Same notes, same settings, same writer, nearly as true to the draft.
- **G: 2 of 5 (N13 +100, N19 +38). Undecided.**
- N13 at 100 and N50 at 92 are the highest these two have ever read (before 38 and 36).
- None of the ten texts is fit to be handed over: 14 to 34 faults each. N13's passing one has 34, above the mark of 28, so for N13 it is only a direction.

**Limit:** five texts, one reading each, and single texts jump a lot from one version to the next (N13 0 and 100, N14 93 and 19). What is solid is the ten together: five up by 30 or more, none down by 30.

## B. Bringing the author's points home, frozen 07:47 UTC, before any repair

Start: of the two versions of each text the one that read higher (N13 G, N14 K, N19 G, N25 K, N50 K; mean 72 before this step; chosen after reading, so part of a fall would be chance). GPT mends what the strict judge names, with the smallest changes, two rounds (`factmend2.py`, as in run 280). No machine. Read once, about 42 credits.

- **At least 2 of the 3 that stand at 90 or more (N13, N14, N50) stay there, with at most 2 made up and 2 missing a text on average:** one go and then repairs is the way to begin with hard texts; next the marked places.
- **None stays:** GPT's many repairs turn them. Then the writer has to bring the points home in his own words (the loop, needs the machine) before GPT touches anything.
- 1 of 3: by halves, to see which repairs do it, as far as the credits go.

### What came out of B (07:57 UTC, checks 291, 45 credits)

| | N13 | N14 | N19 | N25 | N50 | mean | made up, different, missing |
|---|---|---|---|---|---|---|---|
| in one go | 100 | 93 | 38 | 39 | 92 | 72 | 6.2, 8.4, 8.6 |
| after GPT's repairs (22, 21, 20, 13, 29 of them) | [35](https://www.pangram.com/history/3c2b0973-8361-4350-9f19-73ff7b33b6a5) | [39](https://www.pangram.com/history/6ceba002-1b17-4558-8c70-b38751b39105) | [28](https://www.pangram.com/history/933ccad8-2e75-4da3-9c51-a2471cc13a2f) | [0](https://www.pangram.com/history/242c4319-0eb5-4a2c-99b5-847ef26e1f32) | [0](https://www.pangram.com/history/c92b30a0-cf50-4e58-948f-36d609b6603a) | **20** | **0.8, 2.0, 0.0** |

**None of the three stays at 90: GPT's repairs turn them.** The points are home, the pass is gone. As frozen, the writer has to bring them home himself.

## C. Which repairs turn a text? Frozen 07:59 UTC, before the reading

N13, N14 and N50 once more, with GPT's cuts and corrections (11, 13 and 18), but without the 11, 7 and 9 places where he put a missing point in (`kinds292.py`). About 21 credits, no machine.

- **At least 2 of 3 at 90 or more:** what turns a text is what GPT adds. Then only the missing points have to be written by our writer, and GPT may go on cutting and correcting.
- **None at 90, at most one above 70:** cuts and corrections turn it as well. Then everything that is said anew has to come from the writer.
- Anything else: both have a share; the writer does the missing points first.

### What came out of C (08:00 UTC, checks 292, 21 credits)

| | N13 | N14 | N50 |
|---|---|---|---|
| in one go | 100 | 93 | 92 |
| only GPT's cuts and corrections (11, 13, 18) | [60](https://www.pangram.com/history/8eb7fc58-3fa7-403f-8978-191e5a405965) | [**92**](https://www.pangram.com/history/54ab5f60-ef70-4504-a49d-ad698ad79f53) | [8](https://www.pangram.com/history/4ee05029-ae0b-4e9d-87cf-5aec7651d458) |
| and the points he puts in (11, 7, 9) | 35 | 39 | 0 |
| words | 702, 578, 845 | 792, 750, 993 | 766, 610, 840 |

**1 of 3 stays at 90: both have a share.** The added points cost N14 its whole fall (92 to 39) and N13 part of it; in N50 the cuts and corrections alone are enough (a fifth of its words went). As frozen: the writer does the missing points first. And the fewer faults a text has before anybody mends it, the better: the start has to be truer, not the repair cleverer.

## D. The writer mends his own text, GPT only says what is wrong (frozen 08:24 UTC, before anything is written)

**Counted first, no credits** (`facts290.json`, 231 whole tries): 33 faults a text on average, spread 6.5; the best of 24 has 14 to 26, the best of 200 would have about 15. **So more tries don't make a text true enough**, and that way isn't taken.

**What is done:** the same five versions as in B (100, 93, 38, 39, 92; 6.2 made up, 8.4 different, 8.6 missing) go through the old loop (`loop3c.sh`): GPT names made-up, different and missing points paragraph by paragraph, n24 writes the paragraph anew in his own words, GPT takes the try that puts it right, three rounds. GPT writes no word. Different from before (30 December, 23:03; runs 260 and 280): there the loop worked on walked texts, which didn't pass before it either.

**Counted before anything is read** (three readings by the strict judge): fewer than a third of the faults gone: the writer can't mend, nothing is read.

**Read:** N13, N14 and N50, before GPT touches a word, about 26 of 34 credits.
- **At least 2 of 3 at 90 or more:** the writer's own words keep the pass. Then what is left goes the same way, and GPT only does what cuts nothing and adds nothing.
- **None at 90:** any mending turns these texts, whoever does it. Then a pass in one go is the luck of a single version, and the way is several whole versions, each mended to the end and then read, or a writer who has learned to be true in one go.
- 1 of 3: undecided.

Machine: about 70 cents, given back when the loop is done. While it runs it also writes 96 whole tries of prompt K for each of the five, for later; nobody judges them now.

### What came out of D (08:50 UTC, no credits, machine $0.65)

| a text, faults | N13 | N14 | N19 | N25 | N50 | mean | made up, different, missing |
|---|---|---|---|---|---|---|---|
| in one go (one count) | 35 | 21 | 19 | 14 | 27 | 23.2 | 6.2, 8.4, 8.6 |
| after three rounds of the writer's own mending (mean of three counts) | 22.7 | 15.3 | 11.0 | 9.0 | 22.3 | 16.1 | 3.1, 6.6, 6.4 |

**31% of the faults gone, less than the third that was asked. By the frozen mark the writer can't mend, and nothing was read.** In each round 68 to 87 of about 130 tries were still wrong in the point they were meant to put right. It is close to the mark, but the size speaks for itself: 16 faults a text aren't fit for anybody, and GPT would have to do the rest, which turns the text (B).

## E. Do these texts pass because they depart from the draft? (frozen 09:01 UTC, before the reading)

**Counted first, no credits** (`pairfit.py`, 30 of n24's 3,309 training pairs and 30 of his whole texts, the same question to both):

| | notes missing in the text | different | in the text, but in no note | together |
|---|---|---|---|---|
| training pairs (notes from a machine's draft, text by a person) | 7.5 of 28 | 2.8 | 6.6 | 16.9 |
| what n24 writes from notes | 15.0 of 23 | 5.2 | 13.2 | 33.4 |

So his examples taught him to depart from his notes, and he does it twice as much as they do. Training him on pairs whose two sides say the same is the obvious next step, **but only if the departing isn't what makes the texts pass.** n23 learned from true pairs, is truer, and passes less (30 against 90% on 30 December).

**The test:** N19 and N25, whose truest whole tries of prompt K read 0 and 39 at 14 faults each. Two more tries of the same prompt, drawn by lot (seed 294) from the third with the most faults: N19 with 26 and 25, N25 with 39 and 33 (`untrue294.py`). One reading each, 32 of the 34 credits.

- **3 or 4 of 4 at 90 or more: the pass is bought with the departing.** Then truer pairs would cost the pass, and nobody trains on them; these kinds of text need something else than a truer writer.
- **0 or 1 of 4: it isn't.** Then truer pairs are worth a training (about $8).
- 2 of 4: undecided.

### What came out of E (09:03 UTC, checks 294, 32 credits)

| | the truest try | tries with many faults |
|---|---|---|
| N25, personal statement | 14 faults: 39 | 39 faults: [**100**](https://www.pangram.com/history/3a82d5b7-3f8a-4004-880f-f2e9c83f6b30); 33 faults: [**100**](https://www.pangram.com/history/ad866d02-c5e9-4dc6-8b5c-5f4ec51d7381) |
| N19 | 14 faults: 0 | 26 faults: [40](https://www.pangram.com/history/ef34daaf-feea-40ed-8018-2d157eaf920c); 25 faults: [51](https://www.pangram.com/history/1e7aa6fc-6abc-4531-9e0d-da6cda7ae086) |

**2 of 4: undecided by the frozen mark.** But every one of the four reads higher than the truest try of its text, N25 fully Human twice, and N13 did the same before (26 faults 0, 34 faults 100; other settings).

**What N25's 100% is made of** (its list in `facts290.json`, read by me): 17 of the author's points are gone, among them equity, uneven access to care, the chain of custody and what she wants to do afterwards; 16 are invented, above all a story: this summer she read, asked her colleagues for other work, sat in with them, talked with people at the clinics. The point that the statement is invented is gone too. **It passes because it tells the life of somebody who doesn't exist.** That is no way for us.

**What follows:**
- n24 isn't trained on truer pairs now. It would most likely give a truer writer who passes less, as n23 is.
- For texts whose points are general and whose author has nothing of his own in them, no honest way through is known here. People's points of the same kinds pass 8 of 8. The tool can say so and offer the author questions ("what did you see in the laboratory yourself?"), as an offer.
- Whether it can be done without adding anything can only be shown by somebody who does it: Joel, with N25.
