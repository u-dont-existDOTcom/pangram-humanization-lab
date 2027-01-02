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

## Part 2: does an opening that reads human carry GPT through the rest? (frozen 05:58 UTC)

`ledt.py`: the writer gets a beginning "he has written himself" and goes on to the end in the same voice, once, no loop, no repairs (GPT 6.2 Sol, ten of his pairs).
- **Joel's own three paragraphs of Green Crate**, three times (his whole text isn't shown).
- **n24's beginning** (whole paragraphs up to 230 words) of nine texts whose n24 version read 100%: N02, N08, N22, N27, N33, N39, N44 (run 280), N14, N19 (run 260).

Read whole, about 100 credits. Counted is the part GPT wrote.
- Joel's beginning: GPT's part at least 80% Human in 2 of 3: **a human beginning carries GPT.** In none: Green Crate passed by the 17 checks and repairs.
- n24's beginning: 5 or more of 9 whole texts fully Human: that is the way to bring the two together, n24 opens, GPT thinks and goes on. 2 or fewer: it doesn't carry.
