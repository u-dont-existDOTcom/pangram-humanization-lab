# Plan: an editor who starts from "he turned it down" (frozen 2 January 2027, 05:20 UTC, before the loop writes anything)

## Where it comes from

Joel, 05:05 UTC, with his Green Crate (N13): "so it looks like the main problem is still a lack of adherence to the rules. editorial quality on those samples was abslutely terrible even if they could pass pangram … i had to keep telling gpt over and over how bad this was because it was always thinking it was good until i said it's bad. i mean that's pretty simple lol".

His N13, whole: [100% Human, High, one window](https://www.pangram.com/history/d346ea49-95a1-481e-996c-28099cf3015d). The GPT lane's record beside it: [`fictional-three-drafts-20261231`](../fictional-three-drafts-20261231/): rounds 2 to 5 all AI as whole texts; after Joel had written the first three paragraphs himself, GPT went on in its own words and the whole text read 100% Human (round 6, High, Medium and Low mixed). **So GPT's words can pass when the text shows them where it is going.**

## Counted first, no credits

**1. The models' taste isn't his** (`taste.py`, three models: GPT 6.2 Sol, Opus 5.5, Sonnet 5.6)

| which version is the better piece of writing? | his is picked |
|---|---|
| Green Crate: his against GPT's rounds 2, 3, 5, 6 | **1 of 24** |
| 36 of his rewrites of Claude's passages, against what he was given | 115 of 216 (53%), a coin |

**2. Told that the smooth one was turned down, they see it** (`taste2.py`, `taste0.py`; "one editor … what most people call well written he often turns down. Which one did HE write?")

| Green Crate | his is found |
|---|---|
| without a single example of his | 16 of 24 |
| with twelve of his before/after pairs from other articles | 18 of 24 (17 of 18 against rounds 2, 3, 5; round 6, which has his first three paragraphs in it, 1 of 6) |

**3. My own yardstick would have thrown his edit out.** The strict judge behind every "made up, different, missing" here gives his N13 **7.7 made up, 7.7 different, 5.3 missing** (three readings); allowed were 2. GPT's round 3, flat and 100% AI, has 0.7, 1.7, 5.3. What it holds against him are the reasons he gives ("so they don't waste effort getting what nobody wants"), what he puts in words ("fed up"), and points he cut because nobody needs them. **So the numbers of 31 December that said "the hard texts only pass by departing from the draft" measured his kind of editing and real inventions as one thing.** The invented life in N25 stays an invention; the rest has to be counted anew.
Likewise the quality scores (75.2 and the like) come from models whose taste is a coin against his. They say nothing about whether he would let a text through.

## The loop (`loopt.py`)

Every round: a critic who is told that he turned the text down, with ten of his pairs in front of him (one of them the whole of Green Crate), says where he stops reading and why; the writer writes the whole text again; three other readers, each in both orders, say which of the two he would let through; the new one stays with 4 votes of 6. Six rounds. A new count, "serious" (an event, figure, name or credential that isn't in the draft; a statement turned round; a warning lost), goes into the notes.

| arm | |
|---|---|
| tg | with his examples, GPT 6.2 Sol writes |
| ta | the same, GPT 6.3 Astra writes (N25 and N50 only, it is dear) |
| bg | no examples, no readers, only "This is bad. It reads like AI slop. … write it again, properly.", six times, Sol |

Texts: N25, N50 (Joel is writing these himself now, nothing of his is used), N14, N19. Read on Pangram 4.2: the last version of each lineage, whole, about 70 credits.

**What counts:**
- GPT alone, five rounds in Joel's own session: 0 whole texts of N25 and N50 Human. **tg at 2 or more of 4 fully Human: the judge was what was missing**, and the machine for it is this loop. 0 of 4 with a mean under 20: starting from "turned down" isn't enough, somebody has to show the way in the text itself, as Joel's three paragraphs did.
- bg as good as tg: then his examples add nothing and "this is bad" is all there is to it.
- At most 1 serious fault a text, otherwise a pass doesn't count.
- **Whether it is good isn't decided by any of these numbers, only by Joel**, on one text he hasn't seen.

Limit: his N13 is in the examples, so N13 can't be tested; the examples are his articles, these are an application and an essay.

## A count that doesn't hold (05:22 UTC)

The same question with twelve examples on the 36 passages gave 213 of 216. **Void:** his versions come out of Word with curly quotation marks (36 of 36), the versions he was given mostly with straight ones (11 of 36 curly), and the examples teach just that. It runs again with quotation marks, dashes and accents made the same (`t2n`, and without examples `t0n`). Green Crate isn't touched by it (no curly marks on either side), nor is the coin flip of the first question. Two other things could still weigh on Green Crate: "To to" in his last part, and the short name GC.

The count of serious faults gives his own N13 5 (three times), the invented N25 of 31 December 11, 9 and 8, GPT's round 3 is open. So it tells invention from editing better than the old one, but "at most 1" would throw his edit out too: his has claims of his own in it ("the industry standard", "all markets do"). The mark stays for a machine's text; a person may say more than his draft does.

## The taste test with even quotation marks (05:45 UTC)

| which one did HE write? (GPT 6.2 Sol, Sonnet 5.6) | 36 passages from his articles | Green Crate |
|---|---|---|
| without an example | 105 of 144 (73%) | 16 of 24 (three models, 05:14) |
| with twelve of his pairs | **135 of 144 (94%)** | **15 of 16** |
| ("which is the better piece of writing?") | 53% | 1 of 24 |

His taste can be taught to a reader by examples, also for a text of another kind.

## What the loop wrote (checks 297, 79 credits)

| | N25 | N50 | N14 | N19 |
|---|---|---|---|---|
| tg, GPT 6.2 Sol, last version that was kept | [0](https://www.pangram.com/history/2f7689ae-e43f-41ef-a1fa-686047bef3d6) | [0](https://www.pangram.com/history/51da2cd5-f5c0-4378-9db6-bfee0db55627) | [0](https://www.pangram.com/history/94336329-104c-4f6f-9b3f-a01aa57327ee) | [0](https://www.pangram.com/history/0bb69645-76dd-420a-a975-208da86d620b) (first version [0](https://www.pangram.com/history/14fa1e16-ec2e-4a16-9660-dd80292d2c9e)) |
| ta, GPT 6.3 Astra | [0](https://www.pangram.com/history/3e3bfb5a-e166-4874-b179-bc14a46d8297), round 5 [0](https://www.pangram.com/history/c59cb6d0-7796-4c79-a054-20b4f6baf0db) | [0](https://www.pangram.com/history/201e2d9d-f817-4f5d-ac91-a7ce74896bad) | | |

**0 of 4 with a mean of 0. By the frozen mark: starting from "he turned it down", with his examples and a reader who knows his taste, isn't enough; somebody has to show the way in the text itself.** All eight are AI, High, nearly from end to end.

Two things besides:
- The critic's notes are good ones ("the reader's standing question is why this person, now. The version never answers it"), and the statements that come out of it read as if somebody thought about them. Whether they are good is for Joel to say.
- **They think of things the draft doesn't have:** N25 16 to 20 new points and 15 to 19 of the author's gone (strict count), though hardly an event is made up (serious 0 or 1). N50 stays close (2 new, 4 different, 5.5 missing). For a user's text that is too much, good or not.

Left open in what was said to Joel on Green Crate: GPT's part there didn't pass at once. Three of its five paragraphs did; the whole came to 100% after 17 checks and several repairs by what Pangram marked.

## Part 2: does an opening that reads human carry GPT through the rest? (frozen 05:50 UTC)

`ledt.py`: the writer gets a beginning "he has written himself" and goes on to the end in the same voice, once, no loop, no repairs (GPT 6.2 Sol, ten of his pairs).
- **Joel's own three paragraphs of Green Crate**, three times (his whole text isn't shown).
- **n24's beginning** (whole paragraphs up to 230 words) of nine texts whose n24 version read 100%: N02, N08, N22, N27, N33, N39, N44 (run 280), N14, N19 (run 260).

Read whole, about 100 credits. Counted is the part GPT wrote.
- Joel's beginning: GPT's part at least 80% Human in 2 of 3: **a human beginning carries GPT.** In none: Green Crate passed by the 17 checks and repairs.
- n24's beginning: 5 or more of 9 whole texts fully Human: that is the way to bring the two together, n24 opens, GPT thinks and goes on. 2 or fewer: it doesn't carry.

## What came out of part 2, and of "this is bad" (05:56 UTC, checks 298, 133 credits)

| GPT goes on from a beginning that reads Human | GPT's part, % Human | whole |
|---|---|---|
| Joel's three paragraphs of Green Crate, three times | 59, 44, 29 (mean **44**) | [75](https://www.pangram.com/history/e93ef993-5eb1-40a7-b27f-7a2393b0c7d1), [66](https://www.pangram.com/history/27477096-c2ed-47a9-a3ef-2e1bc39bd4f7), [58](https://www.pangram.com/history/d51c8591-9db6-4d24-83a2-58bd3d0e0704) |
| n24's beginning, nine texts | 10, 10, 0, 0, 0, 0, 0, 0, 0 (mean **2**) | 0 to 52, none fully Human |

**By the frozen marks: no, twice.** n24's beginning doesn't carry GPT (0 of 9). In four of the nine the first switch to AI lies within six characters of the place where GPT takes over ([N02](https://www.pangram.com/history/398fa044-a50f-48a1-98c6-9418bd2fc1e5): 2,013, beginning ends at 2,018). Joel's beginning carries it part of the way, never 80%: **Green Crate got to 100% by the checks and repairs that followed**, and by his own last three paragraphs. What was told to him on that ("it finished the rest in its own words, and the whole text passed") was too simple.

"This is bad. It reads like AI slop … write it again, properly", six times, GPT 6.2 Sol: [0](https://www.pangram.com/history/b1d6ddb2-c498-487c-b81d-cfe1e4b90e3d), [0](https://www.pangram.com/history/3900c489-5f6e-40d9-96d9-98c77991b753), [0](https://www.pangram.com/history/6224c379-ac83-4630-bba3-f6f291f2e79b), [0](https://www.pangram.com/history/d812fc2c-6311-4697-89dc-e783e1899441).

**All in all 24 whole texts written or finished by GPT today, by five ways, none fully Human.** The plan, the order, the reasons, his examples, a human beginning: none of it changes how GPT's sentences read to Pangram. So there are two separate things to solve: what a text says and in which order (that a model can learn from his examples, at least to see it), and the wording (that only a writer trained on people's texts has brought so far).

## Part 3: GPT has thought the text through, n24 says it (frozen 05:57 UTC)

`speak300.py`: notes of the loop's texts, each with the reason that joins it to the one before; n24 writes the whole in one go, the length of the edited text, 24 tries; the truest to the **edited text** is read.
- N25 from Astra's and Sol's version, N50 from both, N19 (first version).
- N13 from **Joel's own text**: what n24 makes of the best edit there is.

Held against n24 from the draft's points in one go (31 December): N25 39 and 0, N50 92 and 51, N19 0 and 38, N13 0 and 100.

- **3 or more of the 5 at 90 or higher, with at most 12 faults against the edited text: that is the division of labour**, and the next step is a writer who is truer (pairs whose two sides say the same).
- 1 or none: a better plan doesn't help the wording either.
- And the quality, which counts first now: the three readers with his examples say for each text whether he would sooner let n24's or GPT's version through. If n24's loses nearly always, a pass is worth little.

About 45 credits, machine about 50 cents, given back when the tries are home.

### Part 3, first try: void, nothing read (06:35 UTC, machine $0.46)

My notes were nearly whole sentences (18 to 20 words each; on 31 December 13), and n24 copied them: in the tries the count liked best, 97% of the three-word runs are the notes', in the tries of 31 December 1%. The truest tries are GPT's wording once more (0 to 4 faults), the others go off on their own (about 41). Reading them would have tested GPT again, so the 45 credits weren't spent.

**Second try (frozen 06:38 UTC):** the same six texts, the same marks. The notes are keywords now, 5 to 14 words, no sentence, no phrase out of the text, the link as one word at the beginning (so, but, because). A try that takes more than a quarter of its three-word runs from the notes isn't looked at (`speak301.py`); how much a text shares with GPT's edited version is given beside its reading.

**Checked besides (checks 302, 31 credits):** five of the texts read before had a line with the time at the top, which Codex puts there by Joel's standing instructions (all four of "this is bad", and Sol's N19 of the loop). Read again without it: 0 five times ([N25](https://www.pangram.com/history/d9769374-cca7-4d0a-9643-de97b595bc0e), [N50](https://www.pangram.com/history/817449cf-ad88-48b6-816a-fcbea4aface9), [N14](https://www.pangram.com/history/91bb9aa8-a811-487b-9b6f-743bc25f37e9), [N19](https://www.pangram.com/history/220b15aa-8aba-4ae8-ab38-8c10fb43aea6), [N19 of the loop](https://www.pangram.com/history/8f7614a9-f0ac-4496-a60e-c60ff1748d36)). From now on the line is taken off.

### What came out of the second try (07:10 UTC, checks 301, 58 credits, machine $0.36)

| the same plan (GPT's edited text) | N25 Astra | N25 Sol | N50 Sol | N50 Astra | N19 | mean | Joel's own N13 |
|---|---|---|---|---|---|---|---|
| in GPT's words | 0 | 0 | 0 | 0 | 0 | **0** | (his words: 100) |
| **in n24's words, in one go** | [**100**](https://www.pangram.com/history/0492b3c0-582b-476a-8845-c8cd11926333) | [63](https://www.pangram.com/history/8798c510-279d-4038-a3dc-0882f6c4318a) | [**100**](https://www.pangram.com/history/ec2fc7d7-e7b4-4ac7-a55f-74af6f3ac180) | [87](https://www.pangram.com/history/abe0f46d-13d7-4bc1-ae4a-662b319493be) | [**100**](https://www.pangram.com/history/cd4fcb02-c861-414b-9b0d-62badd88cd30) | **90** | [82](https://www.pangram.com/history/0432f2b3-bc6b-469f-a041-8a39163f0693) |
| n24 from the AI draft's own points (31 December, the truest of 24) | 39 | | 92 | | 0 | | 0 |
| faults against the edited text: new, different, missing | 5, 11, 2 | 7, 9, 2 | 19, 5, 17 | 14, 12, 11 | 10, 11, 5 | **28** | 10, 9, 3 |
| readers with Joel's pairs: n24's version let through | 0 of 6 | 2 of 6 | 0 of 6 | 0 of 6 | 0 of 6 | **2 of 30** | |

First readings, no repairs, no loop, nothing chosen by Pangram.

**By the frozen mark: not yet.** Three of five at 100, but with 18 to 41 faults where 12 were allowed. Still the clearest result on these texts so far:
- **The wording decides how a text reads to Pangram, and the plan carries the wording:** the same plan reads 0 in GPT's words and 90 in n24's; n24 does better from a thought-through plan than from the draft's points (N25 39 to 100, N19 0 to 100).
- **The quality stays with GPT.** n24 muddles the thought: in N25 the evening clinic "would not do much good" where the edited text says it saves the patient a morning off work; N50 in Sol's version becomes a teacher's remarks on a class that doesn't exist. Readers who know Joel's taste nearly always keep the other.

So the two halves are found, and what is missing is one thing: **a writer with n24's wording who says what the plan says.**

## Part 4: the truer writers we already have (frozen 07:13 UTC)

n23 learned from notes of people's own texts, so the two sides of its pairs say the same; from an AI draft's points it was truer than n24 (21 faults against 39) and passed less (30 against 90%). Nobody has given it a thought-through plan. Same notes (`gen301.json`), same settings, 24 tries, the truest is read:
- **n23** alone;
- **half n23, half n24** (the two adapters averaged; n24 is n23 trained on, so they share their directions).

- **At most 12 faults on average over the five and 3 or more of 5 at 90 or higher: that is the writer.** Then repairs and the readers.
- n23 truer and 1 or none passing, the half in between on both counts: what makes a text pass is the same as what makes it untrue, in these writers. Then a new training on matched pairs is a gamble and has to be built so that it can tell the two apart.
- n23 not truer than n24 from such a plan: the notes are too thin to say it right, and the writer should see the edited text itself, not notes of it.

About 110 credits of 2,607, machine about 80 cents.

### What came out of n23 (07:54 UTC, checks 303, 49 credits)

| the same plan | N25 Astra | N25 Sol | N50 Sol | N50 Astra | N19 | mean | Joel's own N13 |
|---|---|---|---|---|---|---|---|
| in GPT's words | 0 | 0 | 0 | 0 | 0 | **0** | (his words: 100) |
| in n24's words | 100 | 63 | 100 | 87 | 100 | 90 | 82 |
| **in n23's words** | [**100**](https://www.pangram.com/history/a8d1de0a-1346-4a34-834f-e2631ea8845b) | [**100**](https://www.pangram.com/history/e2432cb1-31fe-424f-a67c-80d8a529aaee) | [51](https://www.pangram.com/history/e416bcfa-adcd-43ce-a03b-db708db5101d) | [**100**](https://www.pangram.com/history/4a9ca7a8-cdd6-421b-a5d8-5e84a40cf405) | [**100**](https://www.pangram.com/history/e783cefc-ee69-4a5c-8af8-43c51e817371) | **90** | [**100**](https://www.pangram.com/history/d47bd2b1-c3c2-4aa6-8da8-060ffb01388f) |
| faults of n23 against the edited text: new, different, missing | 4, 13, 2 | 2, 8, 5 | 12, 10, 6 | 8, 18, 3 | 6, 12, 3 | **22** | 5, 6, 1 |

**n23 is truer than n24 (22 faults against 28) and passes as often or more often: five of six texts fully Human at the first reading.** So passing and departing from the plan are not one and the same thing in these writers. By the first frozen mark it is still not the writer: 22 is above 12.

What the count doesn't show: the texts are muddled. "The first version of a day might look something like this: a free hour before her shift, and a free hour after" stands where the edited text says something else, and the reason the evening clinic needs a later pickup is turned round. Two sources of it can be seen: my keyword notes are too thin to be read rightly by anybody ("first schedule: free hour after shift = free hour before"), and nobody looks at the text while it is being written.

### The half and half (08:05 UTC, checks 304, 51 credits; machine for both $0.95)

| | N25 Astra | N25 Sol | N50 Sol | N50 Astra | N19 | mean | faults | let through by the readers | N13 |
|---|---|---|---|---|---|---|---|---|---|
| n24 | 100 | 63 | 100 | 87 | 100 | 90 | 28 | 2 of 30 | 82 |
| n23 | 100 | 100 | 51 | 100 | 100 | 90 | 22 | 1 of 30 | 100 |
| **half n23, half n24** | [100](https://www.pangram.com/history/52e4e5bb-87ab-463a-b6f4-b9e0a901d0f1) | [71](https://www.pangram.com/history/87c831d6-c069-447f-893a-bef049557e45) | [51](https://www.pangram.com/history/fb339b3a-ff6b-42c8-8b9b-4c263ad8b37b) | [89](https://www.pangram.com/history/c5648fd4-faf9-4755-9e60-802fab9a42a5) | [100](https://www.pangram.com/history/8c551a3d-db90-4ef2-a9cf-99dbc3d588df) | 82 | **18** | **4 of 30** | [100](https://www.pangram.com/history/b4aee7d0-07b2-4e53-8d7b-edac64b2258c) |

None of the three reaches the first mark (12 faults). But the fear behind the second one is gone: from 28 to 18 faults the reading hardly moves (90, 90, 82, one reading each), so being true to the plan isn't what costs the pass. A writer who is truer can be had.

One text shows what it could look like: N25 from Sol's version by the half and half, 10 faults, 71% Human, and the readers were split on it, three to three, against GPT's edited version. It is the first time a text in our writer's own words holds level there. It is also the truest of all eighteen texts.

## Part 5: fuller notes, and the edited text beside the writer at every step (frozen 07:58 UTC, before anything was written)

`walk310.py`, writer n23, the same six texts.
1. **Fuller notes** (8 to 20 words, in other words than the text, but so that somebody who reads only the note gets the point exactly), one go, 24 tries, the truest: does the muddle come from the notes?
2. **Step by step, held against the edited text itself**, not against the notes: 24 ways to go on, each cut after about 200 words (and, in a second row, after about 90); a reader says which sentences of the edited text each one says, what is new, different or said twice, and **where somebody who doesn't know the edited text couldn't follow**; the best one stays. Different from the walk of 30 December: there the draft's notes were the measure, and nobody asked whether it can be followed.

Marks, over the five without N13:
- **At most 10 faults, 3 or more of 5 at 90 or higher, and the readers with Joel's pairs let it through at least 10 of 30 times: that is the way**, then the whole of it on texts nobody has seen.
- Truer, but 1 or none at 90 or higher: holding the text costs the pass, with n23 as well; then it is the choosing that does it, and the writer has to learn it (training).
- Passes, but readers still turn it down (fewer than 5 of 30): true and Human isn't yet well written; then the writer needs better examples of writing, not more checking.
- Fuller notes bring no fewer than 18 faults: the notes aren't the cause.

About 170 credits of 2,558, machine about $1.50.

### What came out of part 5 (08:35 UTC, checks 310 and 311, 142 credits, machine $0.66)

| n23 | N25 Astra | N25 Sol | N50 Sol | N50 Astra | N19 | mean | faults | let through | N13 |
|---|---|---|---|---|---|---|---|---|---|
| keyword notes, one go (part 4) | 100 | 100 | 51 | 100 | 100 | 90 | 22 | 1 of 30 | 100 |
| **fuller notes, one go** | [100](https://www.pangram.com/history/e8e778c9-a549-43ac-baa9-ede9bcc2d557) | (none) | [0](https://www.pangram.com/history/68ae0abd-6dca-49e2-8a73-02b0f00e7799) | [49](https://www.pangram.com/history/a4085e38-4d28-477f-a7b9-38870e8205b8) | [100](https://www.pangram.com/history/7816bf20-300a-4d25-886a-fb3aa5178597) | 62 | **8** | 0 of 24 | [100](https://www.pangram.com/history/1abb5e3a-8ee0-4259-8a24-f9f89f2adf22) |
| fuller notes, steps of 200 words | [100](https://www.pangram.com/history/a2c0bfc4-676c-47fa-b9ca-eaf795911536) | [0](https://www.pangram.com/history/420aef84-4980-4ee4-80b5-e66a87308f1c) | [27](https://www.pangram.com/history/b53a3015-b3b6-4c47-a6a2-dba2f978157a) | [0](https://www.pangram.com/history/83906da5-5f10-4360-87c5-6e461a92fa1d) | [100](https://www.pangram.com/history/a2b231fd-1b5e-44df-aebf-54225bf979f8) | 45 | 11 | 0 of 30 | [68](https://www.pangram.com/history/e1f835dd-1115-47ae-9c1b-a3006212a951) |
| fuller notes, steps of 90 words | [100](https://www.pangram.com/history/9c13ea11-1ae3-4ef6-81fa-8b0419cc492e) | [0](https://www.pangram.com/history/dc47a907-fc72-4d64-b57f-b4314a5a186e) | [0](https://www.pangram.com/history/4ddc2426-785f-42bb-95a9-b1bc09a324be) | [15](https://www.pangram.com/history/a9d80739-26fe-41aa-a2d0-da943c0eedfc) | [100](https://www.pangram.com/history/83fe2431-8714-4e6a-b332-7d13bb391e19) | 43 | 11 | being counted | [0](https://www.pangram.com/history/f25cb146-d95a-46d4-b593-0df2458d18a7) |

(N25 Sol: every try took more than a quarter of its wording from the notes, so none counts in one go, and both walks stopped before the end.)

- **The muddle came from my notes.** Fuller notes, nothing else changed: 22 faults to 8, as few as Joel's own changes to a text. Three of five (with N13) fully Human at the first reading.
- **Step by step brings nothing on top**: no truer than one go, and lower. That way is closed for a good plan too.
- **The readers turn all of them down.** What is left of the writing is stiff, and some of it is the notes themselves: "So applying for general public health master's, to help the county learn what causes this delay".
- **Why, counted afterwards (`ncopy.py`, free):** with the fuller notes 18% of the text's wording stands in the notes. In the texts n23 learned from it was 3.5%. He learned from telegram notes of 9 to 10 words, one for every 20 words of text, and never had to turn a near-sentence into his own; given one, he hands it on.
- **And a setting I had wrong:** "explain: some, colour: some" told him in training that reasons and asides had been taken out of the notes, for him to put in. With a plan that has its reasons in it, that asks him to invent more.

## Part 6: the notes in the form he learned from (frozen 08:38 UTC)

`speak312.py`: the note prompt of his training (`notes7.py`), with Sonnet, one thing a note, about 18 words of text a note. One go, 24 tries, n23, the same six texts; the **two** truest of each are read, so that a rate stands on ten readings and not on five.
- with leave to add (as up to now) and **without** ("explain: none, colour: none").

Marks, over the ten without N13:
- at most 10 faults on average and 6 or more of 10 at 90 or higher: the writer is fit as he is, if he gets his own kind of notes. Then the readers say whether the writing is good enough: 10 or more of 30 yes; fewer than 5 no, and then he has to learn from better-written texts.
- 3 or fewer of 10 at 90 or higher: with exact notes he doesn't pass often enough, whatever their form; then a new training, on exact notes in other words than the text.
- "none" becomes the setting if it has at least 2 faults fewer and isn't lower by 2 passes or more.

About 200 credits of 2,356, machine about 60 cents.

### What came out of part 6 (09:10 UTC, checks 312, 205 credits, machine $0.41)

(The readers on the last walk of part 5: 0 of 30.)

| telegram notes, n23, one go | N25 Astra | N25 Sol | N50 Sol | N50 Astra | N19 | 90 or higher | mean | faults | let through | N13 |
|---|---|---|---|---|---|---|---|---|---|---|
| with leave to add | [91](https://www.pangram.com/history/e5c0b78e-0a3c-4464-99b5-9e282476e236), [100](https://www.pangram.com/history/340ccf96-ea88-4cfd-8d84-c504373e1a98) | [0](https://www.pangram.com/history/1b0b7b7d-e308-4d01-b327-ba953dc53d8b), [0](https://www.pangram.com/history/89d99744-28b8-4594-a2a7-9f6dc9704389) | [0](https://www.pangram.com/history/8fcb2812-33fc-494b-adc2-3dfe1bd1dff7), [0](https://www.pangram.com/history/bc2c26b5-a442-4219-b84d-916ff2e08e54) | [0](https://www.pangram.com/history/ee305c80-4ab2-4802-b44f-4268d774ca70), [46](https://www.pangram.com/history/fbd89344-a26a-4422-acd7-377c349d910b) | [100](https://www.pangram.com/history/cd34150b-ea6e-45d7-a502-823a7b902141), [94](https://www.pangram.com/history/0beee264-0dde-4888-920e-90a4048d03c8) | 4 of 10 | 43 | 13.5 | 1 of 30 | [100](https://www.pangram.com/history/9f46b735-82ae-41ff-9514-9dc36dbac98f), [100](https://www.pangram.com/history/7843e9e3-bc7d-4fb3-b038-0ea7b5110750) |
| without | [100](https://www.pangram.com/history/22512a83-f3c0-4325-ade4-5d4ce93770c2), [100](https://www.pangram.com/history/fc6e7267-3255-4336-8ffd-f32b04bbe92c) | [77](https://www.pangram.com/history/168e3ae0-dfcc-470e-b7bc-ca5c89f55ee7), [71](https://www.pangram.com/history/e917a1d2-bdfe-427b-8342-dbba8e5f058c) | [0](https://www.pangram.com/history/197bdf44-aa28-4e6b-b164-ceb8a98fe2a5), [27](https://www.pangram.com/history/974a0e25-37d4-41f9-a5f8-ca825de14594) | [29](https://www.pangram.com/history/0f8ff381-66bb-4e35-b385-500594e58182), [0](https://www.pangram.com/history/faa9fc22-b97a-4f0d-9f3c-e70729f1a3ef) | [100](https://www.pangram.com/history/19377b3d-ac29-498c-86f3-7210629c9e42), [100](https://www.pangram.com/history/587264cf-2fca-4aab-880f-6fb1dcad99cc) | 4 of 10 | 60 | 13.8 | 3 of 30 | [47](https://www.pangram.com/history/820455ba-beb4-478a-8b22-d294a5328a1f), [100](https://www.pangram.com/history/b57eeae8-623c-41b3-bb07-25ed25995f87) |

Between the marks: 4 of 10 both ways. The setting changes neither the faults nor the passes; "without" stays, because nothing speaks for asking for additions.

**What the 59 readings of parts 3 to 6 have in common (counted afterwards, free: `copyread.py`, `copyread2.py`):**

| share of a text's content words that stand in its notes | readings | mean | 90 or higher |
|---|---|---|---|
| 31 to 66% | 19 | 87 | 12 |
| 67 to 74% | 19 | 79 | 13 |
| 74 to 93% | 21 | 32 | **4** |

The same inside the telegram notes alone (80, 71, 22; the top third 0 of 8), and between versions of the same text from the same kind of notes (more leaning on the notes reads lower 26 times, higher 13 times). How much a text shares with GPT's edited version has no such connection (21 to 19). So it isn't GPT's thought or vocabulary that turns a text, it is **our writer leaning on what lies in front of him instead of saying it himself**. It was counted after the readings, so it is a lead, not a proof.

And it goes against the truth: among the 509 tries at home, those in his own words have about twice the faults of those that lean on the notes (`ownwords.py`). n23 can do one or the other: say it exactly, or say it himself.

**Why he can't do both (counted, `oldpairs.py`):** nobody ever showed him. His notes were thin, so that he had to fill in. And the rewriters of 26 and 27 December, who had the full text in front of them, learned from pairs in which 79 to 83% of the person's words stood already in the machine's version (22 to 26% of the three-word runs): they learned to hand on. That is most likely why "a rewriter gives the draft back".

## Part 7: a writer who learns to say exactly the same in other words (frozen, see the commit's time)

New writer **n25**, going on from n23. The target is a person's text, as always. What lies in front of him is now **complete and exact, but in other words**, in two forms, half and half:
- fuller notes (8 to 20 words each, as in part 5);
- the whole text told by an open model in full sentences of its own.

How it is made (`job320/`): gpt-oss-120b tells the text in other words; a second pass of the same model lists what is new, changed or missing, and pairs with more than 4 are thrown out, and so are those that keep more than a tenth of the text's three-word runs. Targets: our licensed texts of 250 to 1,000 words, the better two thirds by a strict reading for what Joel asks of a text (does every place answer what the reader wants to know there, nothing only there to sound complete). No Claude or GPT-API text in it. About 3,000 pairs, and 900 old ones so that nothing is unlearned. Different from the rewriters of December: the overlap in wording, the exactness, whole texts, the 24B, and a start from a writer who passes.

Then the same six texts, one go, 24 tries, "without leave to add", two ways: **A** from the fuller notes of part 5, **B** straight from GPT's edited text. The two truest of each that take at most a quarter of their three-word runs from what lay in front; over the ten without N13:
- **at most 10 faults and 6 or more of 10 at 90 or higher: that is the writer.** Then quality (readers, and Joel reads one), then texts nobody has seen.
- faults at most 10 but 3 or fewer of 10: exactness itself costs the pass in this model; then the way is a stronger choice, not training.
- more than 14 faults, or he still leans on the notes (content words 74% or more on average): these pairs don't teach it; the way is closed.

About 200 credits of 2,151, machine about $3.

### The pairs of part 7 (10:12 UTC, before the training)

1,797 exact pairs (1,108 notes, 689 retellings) out of 4,143 told twice, with 900 old ones 2,697. Content words of the person's text that stand on the other side: 46 and 48% (the December rewriters: about 80% of all words). Thirty of them through the judge that will judge the results: notes 5.4 faults (none new, 2.9 different, 2.5 missing), retellings 4.1; n24's pairs had 16.9 by a similar question. So the pairs are what was planned.

Two things are less than planned: 1,800 pairs, not 3,000 (names and figures were checked strictly, and the retellings often kept the wording); and "the better two thirds" says little, because the open model gave 4 of 10 to seven in ten texts. The choice of better-written texts is still to be made, by readers who know Joel's pairs, if n25 says it exactly and the writing is what is missing.

### What came out of part 7 (11:20 UTC, checks 320, 123 credits, machine $2.34)

n25 is home (`late29/n25`).

| one go, 24 tries, the two truest | N25 Astra | N25 Sol | N50 Sol | N50 Astra | N19 | 90 or higher | faults | content words from what lay in front | let through | N13 |
|---|---|---|---|---|---|---|---|---|---|---|
| **A, the fuller notes of part 5** | [100](https://www.pangram.com/history/02585d32-8dda-4bac-8211-bd9b5a6c1985), [89](https://www.pangram.com/history/9375267d-74a9-4664-a299-71856215a1be) | [17](https://www.pangram.com/history/83544e7d-88c1-4bed-a52e-77ad1c155818), [0](https://www.pangram.com/history/7bb75788-61f2-4123-9fb2-4dfd872d5638) | [26](https://www.pangram.com/history/4cf10679-c4da-4f3c-a9e7-22def94e4cf7), [0](https://www.pangram.com/history/5c9cbb3c-a8fb-4df0-b99a-832eb7b95320) | [0](https://www.pangram.com/history/b2d871db-aa86-43dd-9b08-300af9790886), [48](https://www.pangram.com/history/66f5e7aa-7b28-49c6-8939-501e6f20d022) | [100](https://www.pangram.com/history/b5773d44-35eb-44d0-b3c2-88494da8132f), [100](https://www.pangram.com/history/65cfc2ca-ca78-4460-89e1-bf4953722663) | 3 of 10 | **8.0** | 71% | 5 of 60 | [100](https://www.pangram.com/history/5d810d7b-a65d-484d-8d1c-78acdb70c07c), [100](https://www.pangram.com/history/295ec21e-69cd-4e03-9390-875e39b46af4) |
| **B, GPT's edited text itself** | copied | copied | copied | copied | copied | none to read | | 94% | | (Joel's own text in front) [100](https://www.pangram.com/history/55b2adf0-09d3-4fe2-9fd3-90a879916756), [100](https://www.pangram.com/history/4455cb3f-558a-4ffb-b368-4918b54c6372) |

**By the frozen mark: exact (8.0 faults), but 3 of 10. So not by training alone; the way is a stronger choice.**

What the marks don't say:
- **The writing has changed for the better, read with my own eyes.** The library essay ([100%](https://www.pangram.com/history/b5773d44-35eb-44d0-b3c2-88494da8132f), 8 faults) and the student essay ([48%](https://www.pangram.com/history/66f5e7aa-7b28-49c6-8939-501e6f20d022)) say their thought in plain, connected sentences; no telegram leftovers as with n23. He still puts in a sentence of his own here and there ("It's great to have this job"). With Joel's own Green Crate in front of him, the readers were split three to three between n25's version and Joel's.
- **He copies what already reads well.** In training a stiff retelling lay in front of him; GPT's edited text is no such thing, so he leaves it as it is. What he gets in use has to have the form he learned from. My notes of part 5 hadn't either: for N25 Sol they kept 77% of the edited text's content words (in training 46%), and he took 82 to 85% of his content words from them.

## Part 8: in front of him what he learned from, and a stronger choice (frozen 11:20 UTC)

`speak330.py`, n25, the same six texts:
1. the edited text is told in **other words** by the prompts his training was made with (Sonnet in place of gpt-oss-120b; of three tellings the truest and furthest in wording): **A** as notes, **B** as a full retelling;
2. **a hundred tries** instead of 24; of the thirty that lean least on what lay in front the two truest are read. Pangram has no part in the choice.

Marks, over the ten without N13, for A and B each:
- 6 or more of 10 at 90 or higher with at most 12 faults: that is the way; then Joel reads one, and then texts nobody has seen.
- 3 or fewer in both: leaning isn't what turns these three texts. Then the other difference is left: the same draft passes with one plan and not with another (N25 Astra and N25 Sol), so several plans a draft.

About 200 credits of 2,028, machine about $1.

### What came out of part 8 (12:08 UTC, checks 330, 229 credits, machine $0.60)

The tellings in other words are exact (0 to 3 faults against the edited text) and keep 44 to 60% of its content words.

| n25, a hundred tries | N25 Astra | N25 Sol | N50 Sol | N50 Astra | N19 | 90 or higher | mean | faults | let through | N13 |
|---|---|---|---|---|---|---|---|---|---|---|
| **A, from notes in other words** | [100](https://www.pangram.com/history/5cd65d26-5130-4eaf-aab7-d3a5785d9f85), [100](https://www.pangram.com/history/7a1cd015-8839-4983-9f40-74ffa9676bbe) | [88](https://www.pangram.com/history/f2e78118-797e-4be9-a9cc-b8d741d4cd1d), [100](https://www.pangram.com/history/12f9fa31-543b-416f-ac82-b3284be62f90) | [100](https://www.pangram.com/history/f4ac6f51-7e84-4006-a99c-ba9cd2152cec), [0](https://www.pangram.com/history/54f2a26f-0924-44e2-92c8-26043a77936c) | [82](https://www.pangram.com/history/a8474b30-8f65-4eb2-a94e-817539ff5b9c), [65](https://www.pangram.com/history/ea2c6ac1-a47b-4df8-a319-a149e5bdf745) | [92](https://www.pangram.com/history/a77a3079-b6af-4d9e-80fe-9bf06a540864), [100](https://www.pangram.com/history/e95ab756-b0a1-49c3-a750-ff4b6d2d74ff) | **6 of 10** | **83** | **10.0** | 3 of 60 | [84](https://www.pangram.com/history/4675fefe-b18d-4460-89da-6870b755a180), [100](https://www.pangram.com/history/b59038cf-daa0-448b-961f-7a8fc77b8a31) |
| **B, from a retelling in other words** | [65](https://www.pangram.com/history/65822047-f8ab-4843-97c7-ef5a410d38a4), [63](https://www.pangram.com/history/169bd8c1-aa54-4bf8-aa25-db640e8f859d) | [69](https://www.pangram.com/history/5aca6fce-b607-47dc-8d82-531bac0d09e6), [100](https://www.pangram.com/history/c2bc6675-a62a-4dda-b465-5bd95e63077e) | [44](https://www.pangram.com/history/73f1801f-e11b-47e0-9384-308f1ee01423), [0](https://www.pangram.com/history/e0f07fbd-e04a-46f4-a4f9-e6df876e16ac) | [7](https://www.pangram.com/history/0ed4b83b-8691-4d65-9960-83b719e787a0), [76](https://www.pangram.com/history/39b9f264-45c2-4cc0-8db4-0cab2b0e99f1) | [76](https://www.pangram.com/history/6262a3f5-64f2-44ab-b98b-5519b96023c4), [88](https://www.pangram.com/history/66d03ba9-d3e2-4942-9405-e363cc3c03dc) | 1 of 10 | 59 | **3.7** | 7 of 60 | [100](https://www.pangram.com/history/e7e8620e-fa44-4c3d-a226-cbb8be142930), [100](https://www.pangram.com/history/ce615576-2042-487b-9dac-62154ee1ef23) |

**By the frozen mark A is the way: 6 of 10 with 10.0 faults.** First readings; Pangram had no part in the choice. At the same place on 31 December these five plans' drafts (N25, N50, N19) had 0 of 3 fully Human after the whole way.

Read with my own eyes:
- **A** passes, but some of its faults are bad ones: "that is actually quite plausible" where the author says the opposite; one text is a single paragraph of 850 words; "Question:" is left over from the notes in two places.
- **B** says it exactly and reads best of everything so far (N19 number 1 has no fault at all), and is marked in parts.
- So they have the two halves of it once more, but much closer together than before: 10 faults and 83%, 3.7 faults and 59%.

The readers' comparison with the AI draft says nothing: every version of every writer, n24's too, is preferred to the draft 36 of 36 times.

## Part 9: B's exactness with A's distance (frozen 12:08 UTC)

Why B is marked more is most likely the leaning again: 60% of B's content words stand in the retelling, 51% of A's in the notes, and three-word runs 15% against 4%. In training the retelling came from gpt-oss-120b and was stiff ("monetary difficulties"); Sonnet's reads naturally, and what reads naturally he keeps. So (`speak340.py`):
- **C: a stiff retelling**, never the everyday word, never a phrase anybody would say; the truest of three; 200 tries, of the fifty that lean least the two truest.
- **A with 300 tries**, of the sixty that lean least the two truest: does more choice bring the faults down without the pass going?
- Both: only tries in paragraphs, and without leftovers of the notes.

Marks, over the ten without N13:
- **C: 6 or more of 10 at 90 or higher with at most 6 faults: that is the way.** 3 or fewer: closeness to the sense costs something by itself, and it stays with A.
- **A: 6 or more of 10 with at most 8 faults: more tries pay.**
- Then, with the better of them, drafts nobody has seen.

About 230 credits of 1,799, machine about $1.10.

**Prepared meanwhile for part 10 (12:13 UTC): drafts nobody here has worked with.** Ten of HumanizerEval's 23 unused inputs, one of each kind, by a rule fixed beforehand (`setup350.py`): N03, N10, N11, N17, N23, N28, N34, N36, N42, N48; thirteen stay for the last clean test. GPT edits them now with Joel's pairs (the loop of part 2, three rounds, no Pangram). What the writer gets, how many tries and how the choice is made is taken over unchanged from the better arm of part 9; the marks are written down before anything of these ten is read.

### What came out of part 9 (13:18 UTC, checks 340, 239 credits, machine $0.90)

The stiff retellings are exact (0 or 1 fault) and keep only 23 to 35% of the edited text's content words; n25 took 27 to 41% of his content words from them.

| n25 | N25 Astra | N25 Sol | N50 Sol | N50 Astra | N19 | 90 or higher | mean | faults | let through | N13 |
|---|---|---|---|---|---|---|---|---|---|---|
| **C, from the stiff retelling** | [50](https://www.pangram.com/history/432fbdb5-ec88-4e29-970b-7dbec0f3e4a4), [51](https://www.pangram.com/history/9d629582-6e26-47de-85df-51fbe12af540) | [58](https://www.pangram.com/history/a4376451-e58e-49c9-a4e3-dd1639e3e333), [87](https://www.pangram.com/history/5723ff03-3ca7-44f4-b0a7-fc53456b0139) | [23](https://www.pangram.com/history/27868063-5c3e-4ecf-84e8-e50d92b6379e), [0](https://www.pangram.com/history/4c246cac-9ecd-4c6e-8b0f-e68dcb796ad1) | [70](https://www.pangram.com/history/062721e4-e5cd-4cbf-a318-474b2f5e99bc), [43](https://www.pangram.com/history/95458ddf-cfd1-4c8a-b752-1f3f62e507e1) | [86](https://www.pangram.com/history/0045ee79-784d-4a29-af53-d3025ed7c406), [94](https://www.pangram.com/history/9b48690b-8918-4a3c-81f0-b198e4a6322c) | 1 of 10 | 56 | **3.1** | 7 of 60 | [100](https://www.pangram.com/history/da63a051-242b-432d-aafe-a7348b0375b0), [100](https://www.pangram.com/history/b00b7152-831d-49d5-80ea-2e817d5a158f) |
| **A, from notes, 300 tries** | [100](https://www.pangram.com/history/eb45b1ad-cd14-442f-be60-75b9659c7c79), [100](https://www.pangram.com/history/72430bd5-75de-4d0c-89d7-9a9b0fc8f960) | [100](https://www.pangram.com/history/3f98f155-8410-4514-a747-5122dc7a35ad), [100](https://www.pangram.com/history/299e5bc6-3546-43aa-8928-7c3a22e12b34) | [0](https://www.pangram.com/history/b4d6cc93-9662-4a8a-bf1f-cc62af495a63), [0](https://www.pangram.com/history/3c0507b4-0174-4135-8fe1-22149687e284) | [35](https://www.pangram.com/history/b5ab44f8-c78d-42e7-b12d-ab13c33ae568), [43](https://www.pangram.com/history/4492a54e-9b9e-4a54-970c-ea94d2431fb8) | [100](https://www.pangram.com/history/4d9ea77a-2997-430b-bf04-325aab2bae49), [100](https://www.pangram.com/history/17d2857d-04d9-481f-ba33-1fb4154e65b1) | **6 of 10** | 68 | **8.0** | 6 of 60 | [100](https://www.pangram.com/history/043554b4-1ea4-4bfb-bb83-226d2f3c631b), [100](https://www.pangram.com/history/28f38b4a-e23f-44a1-b4b7-0a6616349a39) |

By the frozen marks:
- **C: 1 of 10, so it stays with A.** And my explanation was wrong: C leans on what lies in front of him less than any other version, and is marked as much as B. What marks it isn't the words. C and B go through GPT's text sentence by sentence; A has only the points and makes the sentences, their order within a paragraph and the joins himself. So the exactness that costs is the exactness of **how the thought runs from sentence to sentence**, and that is GPT's.
- **A: 6 of 10 with 8.0 faults: more tries pay** (10.0 faults before), no fault worse for the pass.
- The two plans of the reflective essay (N50) stay out with A as well (0, 0, 35, 43; in part 8 100, 0, 82, 65). Everything else of A passes: 8 of 8 with N13.
- C reads best and is exact; for somebody who doesn't need the pass it would be the better product.

## Part 10: A on ten drafts nobody here has worked with (frozen 13:18 UTC, before any of them is written)

Arm A of part 9 unchanged: GPT edits with Joel's pairs, Sonnet makes notes in other words (the truest of three), n25 writes 300 tries, of the sixty that lean least the two truest against the edited text. The inputs are N03, N10, N11, N17, N23, N28, N34, N36, N42, N48 (rule in `setup350.py`).

One thing about the editor had to be settled, seen before anything was written: in three rounds he grows the drafts to up to 2.4 times their length, and the readers like it. Taken is the last version they kept that is at most 1.5 times as long as the draft, otherwise the first (`edit350.py`); what an editor may not do (made up, turned round, a warning gone) is mended by GPT before the writer gets it.

Marks, on the truest of each (number 1), ten readings:
- **6 or more of 10 at 90 or higher, at most 10 faults against the edited text and at most 1 serious one a text against the AI draft: the way holds on unseen drafts** (31 December: 3 of 12 at this place, before the marked places were done anew).
- 3 or fewer: it was fitted to these texts.
- Number 2 is read as well and told beside it: how often one of two is enough.

About 190 credits of 1,560, machine about $1.

### What came out of part 10 (14:27 UTC, checks 350, 189 credits, machine $0.89)

| unseen drafts | N03 | N10 | N11 | N17 | N23 | N28 | N34 | N36 | N42 | N48 | fully Human |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **the truest (number 1)** | [100](https://www.pangram.com/history/d6036e0b-40f3-4ef7-ada3-dc63cb203596) | [100](https://www.pangram.com/history/8469e8f1-1832-4ed3-b240-fdcc93dd0745) | [100](https://www.pangram.com/history/7e6bc9c3-1b39-44df-9758-2af3e8cba327) | [100](https://www.pangram.com/history/02614044-d0c0-4a45-8331-be3f1ec458aa) | [100](https://www.pangram.com/history/f228a1d3-2724-443a-aacc-6c0f5d690aa0) | [100](https://www.pangram.com/history/6b83ac57-92ef-47f6-8bb6-2b35293931b2) | [100](https://www.pangram.com/history/96ad0941-9e18-434b-ad5a-cae2ada885ff) | [100](https://www.pangram.com/history/8ab443ea-6fee-4490-8638-a2f2693e5be4) | [53](https://www.pangram.com/history/6f604bb0-39c5-4938-8d58-8e3ec79d9148) | [100](https://www.pangram.com/history/73c6e3d8-3cfd-4098-a633-4971be92382a) | **9 of 10** |
| the second | [100](https://www.pangram.com/history/f0d6bea2-bfbf-4378-a0d6-15b78c4268ed) | [100](https://www.pangram.com/history/e53765b2-953f-40ee-8753-7fcb7644d2ce) | [100](https://www.pangram.com/history/5689546b-6856-4f6e-9922-df7cf74f1646) | [100](https://www.pangram.com/history/390f9d67-7526-4ca4-99f0-c76fa15f8ee9) | [100](https://www.pangram.com/history/b2bab40b-51cb-4585-8439-724b6bdcc3b9) | [100](https://www.pangram.com/history/8f00f744-6c06-456c-8602-4f3396b6cf03) | [100](https://www.pangram.com/history/373d15e6-8c01-4a5c-8a2c-38f4b154de15) | [100](https://www.pangram.com/history/d4143286-9f7c-44c9-b57e-bd7716fdcfd9) | [56](https://www.pangram.com/history/7a04e9fe-2be2-4f53-9174-6152f9583c42) | [0](https://www.pangram.com/history/6052798c-ca09-4aab-83b4-c8b58fad0a3e) | 8 of 10 |
| faults of number 1 against the edited text | 8 | 12 | 11 | 5 | 17 | 8 | 12 | 6 | 6 | 5 | 9.0 on average |
| serious ones against the AI draft, mean of three looks | 3.0 | 2.7 | 5.3 | 1.3 | 5.7 | 1.0 | 4.7 | 5.0 | 2.0 | 1.7 | **3.2 on average** |

**By the frozen marks: the pass holds on drafts nobody has seen (9 of 10 at the first reading, on 31 December 3 of 12), the truth doesn't (3.2 serious ones a text, 1 was allowed; GPT's edited text has 0.3).** Of twenty readings 17 are fully Human. No Pangram in any choice, no marked place done anew, no repair.

What is serious: an experience he makes up ("As a local customer, my first hope is ..."), a sense turned round ("This is only a danger when two people are working on the same branch", N10), a claim made stronger (reefs that "dissolve", N34).

## Part 11: put the serious ones right, then what can't be followed (frozen 14:27 UTC)

`mend360.py`, the ten number-1 texts, no machine. GPT changes as little as possible, a cut where a cut is enough.
1. Only what is serious (two looks a round, at most four rounds). Read again, all ten.
2. Then the places where a first reader stumbles, two rounds. Read again.

Different from 31 December, where GPT's 20 repairs a text lost the pass (35, 39, 28, 0, 0): those brought points home; these take out or put right about three places a text. On 30 December such small ones kept 9 of 10 texts Human.

Marks after step 1, over the nine that pass now: **8 or 9 stay at 90 or higher with at most 1 serious one a text: the way is whole**, first to last, for unseen drafts. 5 or fewer: his text doesn't bear GPT's hand, and he has to mend it himself. After step 2 the same, and the stumbles counted before and after.

About 190 credits of 1,371.

### What came out of part 11 (14:41 UTC, checks 360 and 361, 180 credits, no machine)

| | N03 | N10 | N11 | N17 | N23 | N28 | N34 | N36 | N42 | N48 | 90 or higher | serious ones a text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| as the writer left it | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 53 | 100 | 9 | 3.2 |
| **1. the serious ones put right** (5.7 changes a text, 86 to 100% stays word for word) | [100](https://www.pangram.com/history/5e09331b-893f-4e7b-ae0e-95b98ea83c16) | [100](https://www.pangram.com/history/aed6b7e3-324f-4dd0-9ed2-2c607f1a54ce) | [100](https://www.pangram.com/history/16e7c590-962d-4b34-b1cb-570adfaf7884) | [100](https://www.pangram.com/history/b3e2b428-1310-4b18-b5a8-693266ad3b6d) | [100](https://www.pangram.com/history/2756c8ba-dd11-43b6-b481-90546aba689d) | [100](https://www.pangram.com/history/6c0ac870-20f6-4366-b110-5ff35d2e1c7e) | [100](https://www.pangram.com/history/1ad0e2e6-038e-4e13-ba84-c3637880c88f) | [100](https://www.pangram.com/history/813d863e-8d58-4156-853b-7fd20545548a) | [34](https://www.pangram.com/history/a666fea7-7464-420b-a435-3178682c414c) | [100](https://www.pangram.com/history/11f67383-9fc6-4c1b-bc0b-5f103eec8157) | **9** | **0.4** |
| **2. and the places where a reader stumbles** (15 changes a text, 71 to 91% stays) | [93](https://www.pangram.com/history/9f6b5df2-778a-45f9-aae5-4d8e4a17f3e3) | [100](https://www.pangram.com/history/cd7b5478-4d1c-4fbd-a7a8-6209b8d04b7e) | [100](https://www.pangram.com/history/40c5c5c8-dc5d-4caa-b45f-5dac4ae61277) | [100](https://www.pangram.com/history/779d6b7a-a34a-4229-ad16-e53a3259958b) | [88](https://www.pangram.com/history/bcc54d7d-8e39-460a-a13b-fcda58540e4f) | [100](https://www.pangram.com/history/85f96bf0-871a-4151-8c91-335c623e6a5f) | [100](https://www.pangram.com/history/ceab6d53-f85a-41fc-b4e2-46b51b4264d5) | [100](https://www.pangram.com/history/8d42326d-e832-4da7-a728-4380256bf03b) | [30](https://www.pangram.com/history/43a26b25-6a57-4633-b51f-c5d4894e3964) | [100](https://www.pangram.com/history/c87f04a1-938d-4892-9a4a-26b0f1dde2b3) | **8** | **0.4** |

**By the frozen marks the way is whole, first to last, on drafts nobody had seen:** after step 1 nine of nine stay, 9 of 10 fully Human with 0.4 serious ones a text (GPT's own edited text 0.3); after step 2 eight of nine stay at 90 or higher, seven at 100.

By the judge of HumanizerEval, the same ten inputs (two of its three judges; `eval350.py`): GPT's edited text 74.8, n25 as he left it 55.8, **the final text 68.8; Phrasly 70.8** as published in November (readability 75 against 56, factual consistency 85 against 80; completeness 62 against 100 and stance 56 against 98, because our editor cuts and reorders on purpose). That judge's taste isn't Joel's; it is told here because it is the public yardstick.

What is still wrong with them, read with my own eyes: a first reader found 10.6 places a text before, 6.1 after the first of the two rounds (not counted after the second; people's articles have 10.5 per 1,000 words by the same question, ours had 12); here and there a sentence that hangs ("But then she'd have missed the opportunity", N48, after a cut); the how-to (N42) and the reflective essay (N50) don't pass.

Cost of a text by this way: about 9 cents of machine, 9 to 27 credits, the rest on the plans.

### Looked at besides, free (`choose370.py`, 14:50 UTC)

Of the twelve truest tries of each text the one with the fewest faults, serious ones (twice) and stumbles together: 1.9 serious ones instead of 3.1, 8.3 stumbles instead of 9.9, 10.3 faults instead of 9.0, by the same look that chose. Worth having, but small: the writer's hanging sentences are in nearly every try (the best of twelve has 6 on average). Clearer writing has to come from what he learns from or from the mending, not from choosing.

## Part 12: another plan for the drafts that don't pass (frozen 14:52 UTC)

N25 passed from one plan and not from the other as long as the notes were near the text; N42 (how-to) has read 53, 56, 34, 30, N50 (reflective essay) 0, 0, 35, 43 from two plans at 300 tries. So for both drafts GPT makes two more edited versions, each with other examples of Joel's in front of him; then exactly as in part 10, and the serious ones put right (`run380.sh`).

Marks, on number 1 of the four new plans: 2 or more at 90 or higher, and at least one for each draft: **when a text doesn't pass, a new plan is the next step**, in the product as well. None: the kind of text resists, and it isn't the plan.

About 75 credits of 1,191, machine about 50 cents.

### What came out of part 12 (15:51 UTC, checks 380, 83 credits, machine $0.59)

| new plans | N42x | N42y | N50x | N50y |
|---|---|---|---|---|
| number 1 | [68](https://www.pangram.com/history/d19f1e1e-79a3-4b98-a849-528ee35bd0d3) | [63](https://www.pangram.com/history/c4409b28-7ff2-4024-bdd2-d6e3cf1f6e77) | [45](https://www.pangram.com/history/c81fbe08-6c10-4af0-8d64-ffa8b998262a) | [46](https://www.pangram.com/history/80962b0b-737f-4156-8064-2b8cc31fbc7e) |
| number 2 | [**100**](https://www.pangram.com/history/c3686ba6-3cf9-448a-8eb2-ee84e90bfcdd) | [86](https://www.pangram.com/history/8083e61f-c092-45f6-a2c5-ce385728b2bd) | [26](https://www.pangram.com/history/16f3b14b-3a3d-4009-a1fa-40bcd40d8c31) | [**100**](https://www.pangram.com/history/929bef6d-6cbc-4363-91e9-fb17d0d9e318) |

**By the frozen mark: no, none of the four number 1.** A new plan isn't the lever. But both drafts have a fully Human version now, the second try each time. All readings of n25 from notes put together: N42 1 of 6, N50 2 of 12 fully Human, everything else 30 of 34. So there are two kinds of drafts, easy ones and hard ones, and with a hard one it is a matter of how many good tries are read. In the product: read the truest; if it doesn't pass, the next one, up to eight. For a hard draft that is about 50 credits, for the others 9 to 18.

**The two that pass, with their serious faults put right (checks 382):** N42x [100](https://www.pangram.com/history/6d1874aa-1faa-4e16-b9ab-c43cf867b1a7) after one change, so the how-to has a finished version; N50y [39](https://www.pangram.com/history/bf8bf420-591e-408c-90ab-23df8e18e296) after seven changes, so the reflective essay still has none. A hard draft doesn't bear as many repairs either.

**How the finished texts of part 11 stand (`final390.py`, free, two looks each):** places where a first reader stumbles, per 1,000 words:

| the AI draft | edited by GPT | the writer alone | serious ones right | **finished** | people's articles he learned from |
|---|---|---|---|---|---|
| 0.8 | 1.9 | 12.6 | 12.1 | **5.0** | 6.8 |

So the finished texts are as easy to follow as articles by people. What is left is taste, and that is Joel's.

## One command (16:10 UTC)

[`humanize/`](humanize/README.md): a folder with drafts in, finished texts and a log for the author out (what was left out, added, moved and why, every small correction, questions with suggestions). First run: three drafts written for it today by three models (a garden post, a LinkedIn article on meetings, a newsletter essay on jealousy). They are new to everything here, so their readings count as three more unseen ones.
