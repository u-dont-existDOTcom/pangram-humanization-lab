# Step 1: the sentence checker, run without Claude (plan, before any result)

Joel, 24 December 2026, 01:18 UTC: "for now i'm not interested in passing anything other than pangram, i've found the other detectors to be too unreliable. but i guess if users demand that we can look at that at some point. yes begin work as you stated". So this is step 1 of [the product route](../PRODUCT-ROUTE-20261224.md), with Pangram 4.2 as the only detector. No training. Nothing here goes into an article.

**The question:** the small published rewriter (HIP, 4B) passes 4.2 but changes claims. When Claude chose each sentence, two sections came out Human with no claim changed. Can an open model do Claude's part?

## How it runs

- **Rewriter:** as in [the HIP test](../hip-test-20261223/RESULTS.md): Qwen3-4B-Base at 8 bits with the released adapter, llama.cpp, Joel's laptop.
- **One source sentence at a time.** The rewriter sees the source only up to the current sentence (at most eight before it) and its own accepted text so far, and writes until it stops. So every rewritten sentence belongs to one source sentence, and a long text is never read at once.
- **Judge:** Qwen3.5-9B (Apache 2.0) at 4 bits, on the same laptop. The plan named a hosted GLM; no hosted model key is set up here (corrected 05:15 UTC: this first said the keys were out of credit, but those are the Pangram ones), and a local judge costs nothing. It is weaker, so if the judge is what fails, the same test is worth repeating with a bigger one.
- **Before the judge,** plain code refuses a version whose numbers or names differ from the source sentence's.
- **Choice:** the first version that passes both, never the best of several. Four tries at temperature 0.8, four at 0.6, two at 0.4, then the source sentence stays as it is and is counted as stuck.

## Judge check first

The rewriter makes three versions of every sentence of five sections (T26, T23, T20, T18, T25) at 0.8. Claude labels each one kept or changed before the judge sees it. The judge's prompt may be adjusted on T26, T23 and T20 only; T18 and T25 measure it. It is used if it catches at least 9 in 10 of the changed ones there. If it doesn't, that is reported before anything goes to Pangram.

## Texts and checks

- The ten sections of the HIP test (T17 to T26), 1,099 words, each 100% AI alone.
- Two whole reviews from [wave 21](../locked-test-wave21-20261223/TEXTS.md): the JBL Clip 5 (K3a) and the Zefal light (K3b), 790 and 802 words without their headings, both 100% AI on 4.2. They are full of numbers and talk to the reader.
- One run each with fixed seeds, all twelve checked once and counted. About 32 credits, 50 at most.
- **Meaning:** every claim compared with the source by hand after the run.

**Go on if** at least 9 of the 10 sections and both long texts read Human with no claim changed.

## Predictions

The judge catches 8 in 10 changed versions on T18 and T25, so it misses the bar on the first prompt and passes after one change. Sections: 9 of 10 Human, 2 claims changed in all. Long texts: both Human, 3 claims changed in all, none of them a number.

## Amendment, 24 December 2026, 01:59 UTC (after the tuning sections, before the measuring ones)

The first judge prompt (list the differences, then a verdict) took about 30 seconds a version and contradicted itself: it listed differences and then said "same". It was stopped after six. The one change made: the judge now answers SAME or CHANGED in one word, once with the source first and once with the rewrite first, and the higher of its two probabilities of CHANGED counts. **A version is refused above 0.20.** On T26, T23 and T20 that refuses 21 of the 22 versions Claude had labelled changed (missed: "to heal" left out), all 6 borderline ones, and 9 of 20 good ones, which only costs tries. Claude's labels were written first (`labels.txt`, sha256 6342eb4171eb).

Added to the code check: before the run the judge model lists each text's own terms ("little one", "Protector"), and a version that swaps one is refused. The rewriter turned "your little one" into "your child", which only the text's own usage shows to be wrong.

## Second amendment, 24 December 2026, 02:52 UTC (after the nine sections were written, before any check)

Nothing in the run changed. What it shows already: the judge favours near-copies. Share of each output's words copied from the source in runs of four or more: T17 0.88, T18 0.60, T19 0.56, T20 0.73, T21 0.72, T22 0.36, T23 0.68, T24 0.98, T25 0.79. Five sentences stayed as they were, and after one of those the rewriter tends to copy the rest (T24). **New prediction, sections:** Human for T18, T19, T20, T22 and T23; AI or mixed for T17, T21, T24 and T25.

The run was stopped once, at 02:30 UTC, when the laptop ran short of memory and its system closed the Claude app with both models in it. It went on from the saved sentence with the same seeds, in a memory-capped unit without the weight copies (`--no-repack`).

## Third amendment, 24 December 2026, 02:56 UTC: a possible flaw in the HIP test itself

Eight of the nine sections read Human, T24 among them, although 98% of its words are the source's and the source read 100% AI. What differs in T24: three apostrophes went from curly to straight and "They're" became "They are". Eight of the ten sources have curly apostrophes, and the rewriter always types straight ones. So some of last night's 10 of 10 may be the apostrophes and not the wording. (The pairs of wave 29 are not affected: both sides of each pair used the same kind.)

**Test:** five sources unchanged except for straight quotes and apostrophes (T17, T19, T23, T24, T25), T24's source once more exactly as it was, and T26 from the checker, whose source already had straight ones. About 10 credits. **Prediction:** T24 as it was 100% AI again; T24 straight Human; one of the other four Human; T26 AI.

**Result of the first half, 02:57 UTC:** T24 as it was: 100% AI again. Straight apostrophes only: T17, T24 and T25 Human, T19 and T23 still 100% AI. T26 from the checker: Human, all Low.

**Second half, 02:58 UTC:** T18, T20 and T21 straightened; last night's T19, T20 and T23 (temperature 1.0, all High) with curly quotes put in; and the nibbāna section Joel checked on 23 December (Human, but mostly Low), unchanged except for straight quotes (sha256 51807a49b4b4), since his two Phrasly versions of it, both all High, have straight ones. About 15 credits. **Prediction:** T21 Human, T18 and T20 AI; the three curly rewrites still Human but with lower windows; the nibbāna section mostly High.

**Result of the second half, 03:00 UTC:** T18 100% AI, T20 83% AI, T21 45% AI; the three curly rewrites still Human and High but for 11 words; the nibbāna section still mostly Low. So apostrophes decide only the borderline sections, and Phrasly's result wasn't the quotes.

**The long texts, 03:17 UTC:** the apostrophe test has used 26 of the 50 credits, so only K3a gets checked (8 credits). Its source already had straight apostrophes and read 100% AI. K3b isn't written: the laptop goes to a test of the judge instead (below). 4 of K3a's 40 sentences are the source's own. **Prediction:** mixed, about a third AI.

**Result, 03:18 UTC:** K3a 33% AI. Its AI windows are 85% copied wording (runs of three words or more), its High ones 58%. The judge allowed to think first was tried on two slips: 160 seconds each and no verdict within 900 tokens. Stopped.

## Version 2, 03:23 UTC (rules made on the ten sections and K3a, tested on texts they haven't seen)

1. **No near-copies.** In a sentence of eight words or more, at most 75% of the version may be copied in runs of three words. 38 of the 80 sentences accepted in the first run break this.
2. **Small words.** Words of amount, time and certainty ("most", "early", "may", "lean") need a counterpart in the version, and strong ones ("every", "only", "always") may not come in. Plain code with a word list, no model. It refuses 15 of the 35 versions labelled changed, 5 of the 38 good ones, and all the slips Claude found in the first run's output that involve such a word.
3. **Marks.** Every "$", "£" and "%" stays; no quote marks the source doesn't have; a question stays a question.
4. **The source sentence isn't put back** while any judged version scores 0.45 or less, because after one the rewriter copies the rest.
5. Tries: six at 0.8, six at 1.0, two at 0.6. The judge and its 0.20 don't change.

**Test:** K3b (802 words) and K5b (a reply to a complaint), both from wave 21, both 100% AI on 4.2, both with straight apostrophes. One run, both checked once, 13 credits, which goes over this plan's 50 by 13. **Pass:** both Human with no claim changed. **Prediction:** K3b under 10% AI, K5b Human; two claims changed in the two together.

**Result, 04:14 UTC:** both unseen texts 100% Human ([K3b](https://www.pangram.com/history/f09f4e85-9a21-40b5-9ade-532188087c94), [K5b](https://www.pangram.com/history/e4ec7ab4-e4a7-4780-9b5c-cabcba685663)). By Claude's count five small shifts of meaning in 60 sentences, so the bar isn't met. Details in [RESULTS](RESULTS.md).

## Version 2.1, 04:15 UTC (frozen before its run)

Only the word rules change, for the shifts found in K3b: "a few" and "a couple" don't stand for each other; "about", "over" or "up to" before a number needs a counterpart; and where the source says whose claim it is ("Zefal quotes"), the version has to as well. The new rules catch four of those five.

**Run:** the ten sections again (T17 to T26, quotes made straight; the rules were made on them, so this is the gate and not a fresh test), K9b (Trek bicycle, 513 words, unseen, 100% AI on 4.2, no curly apostrophes) and K3a again (33% AI in the first version). One run, each checked once, about 33 credits. **Pass:** at least 9 of 10 sections, K9b and K3a Human, with no claim changed. **Prediction:** 9 of 10 sections, K9b and K3a Human; three claims changed in all.

### Version 2.1, the nine sections finished first: claims counted before their check (05:10 UTC)

47 sentences. Claude's count, knowing the source.

**Changed (6):** T17 "I'm not saying that it's wrong for RC" (RC's path isn't wrong); T18 "The family still gets to decide, but now you get a vote too" (gets its say); T19 "a feeling you are not allowed to feel" (you won't let yourself feel); T20 "still wouldn't have felt the love" (might have been unable to); T20 "will attach to anything that doesn't care about them" (even to an entity that doesn't give a damn); T21 "doesn't want to stand the love" (can't stand).
**Slight (6):** T18 "very strict" (harsh); T21 "may actually be foreign" (turns out to be); T22 "are designed to take away" (deliberately undermine); T23 "be safe" (get safe); T23 "still active in your life" (stays active); T25 "end up running away from the problem" (go right back to avoiding it).
**Also:** "Protector" lost its capital, T17's second sentence starts with a small letter after "By the way...", and T19 repeats a phrase.
Three sentences are the source's own (T19, T21, T25) and one or two are near-copies.

### The other three, counted before their check (06:09 UTC)

79 sentences. **Changed (2):** K9b "There are mounts on the bike to carry what you need" (the rack is gone); K3a "The main benefit of using a rucksack" (the advantage of the clip when you take a rucksack out). **Slight (9):** T26 "official number" (recommendation); K9b "perfect if you want" (praise added), "We use Shimano Acera M360 at the rear" (doesn't say it's the derailleur), "have Schrader valves" (take); K3a "very easy to open", "pretty well", "any detail", "didn't seem to remove", "good bass" (depth of its bass). Every figure and name is right in all three.

**So version 2.1 stands at 8 changed claims in 126 sentences** (6 in the 47 of Joel's sections, 2 in the 79 others), before a second reader. In all six of Joel's the rewriter had also offered a version that kept the claim; the judge refused it or scored another one lower.

**Result, 05:12 and 06:11 UTC:** nine of the ten sections, K3a and K9b read 9 of 10 Human (T22 19% AI), Human, and 63% AI. With 8 claims changed, version 2.1 misses the gate.

**The judge, side by side.** After that the same 9B judge was shown all the versions of one sentence together, asked for a line on what each changes, and then for the best or none (`listwise.json` on the laptop, 33 sentences of the ten sections). Of its six wrong picks it now got four right and refused one; the sixth had no better version to offer. **Not a fair test:** two of the hints in that prompt ("their say" is not "the decision", "can't" is not "doesn't want to") came from these very mistakes.

## Version 3, 06:30 UTC (frozen before its run)

1. Eight versions of each sentence, four at 0.8 and four at 1.0. Plain-code rules as in 2.1; near-copies are set aside.
2. The judge sees what's left side by side and picks one or none. The two hints are out of its prompt. A pick is thrown out if the old one-by-one score is above 0.70.
3. If none: eight more. If none again: the near-copies side by side, then the lowest one-by-one score up to 0.45, then the source sentence.

**Test, unseen:** six paragraphs in the style of Joel's articles, all model-written, all 100% AI on 4.2 and later replaced by him (P05M, P06M, P07M, P08M, P10M, P12M of his [pairs](../pairs-wave29-20261223/RESULTS.md); 599 words, straight apostrophes). **Then the gate:** the ten sections once more. One run, each checked once, about 27 credits. **Pass:** at least 9 of the 10 sections and 5 of the 6 paragraphs Human, no claim changed. **Prediction:** 5 of 6 and 9 of 10 Human; two claims changed in the six, three in the ten.

### Version 3: claims counted before its check (24 December 2026, 10:44 UTC)

The run finished at 10:20 UTC: 16 texts, 83 sentences, 872 versions. Every text is in [batch-v3.json](batch-v3.json). Counted by the hourly watcher session (Claude), which knew the source and which side was which; no second reader yet.

**Six unseen paragraphs, 34 sentences. Changed (5):** P06M "too low cortisol levels are almost exactly the same as too high ones" (too little *feels* almost the same); P07M "flat and more depressed" (flatter *or* more depressed); P07M "right away" is gone from the advice to stop; P07M "don't hope that side effects will eventually go away" (don't push through it hoping it will settle); P10M "the free food probably doesn't matter" (may matter less).
**Slight (7):** P05M "then you probably are" (it probably is: the subject is lost), "has this profile" (exactly this); P06M "raising" (props up); P08M "38C" (the degree sign is gone); P10M "everybody bows" (suddenly people bow); P12M "half-way" (partway), "left you lying in that role" (leaves you still in a role).

**The ten sections, 49 sentences. Changed (9):** T17 "comfortable and safe" (safe and *seen*); T17 "I don't think that activism will ever bring back the village" (activism *alone*); T18 "a hard feeling in small doses doesn't feel so bad" (taken in small doses so it doesn't flood you); T19 "take up any space they occupy" (*earn* it); T20 "I think my friend had been practicing" (no doubt in the source); T20 the *safer* attachment is gone; T21 "that's likely a shadow" (I'd lean toward shadow); T23 "just going under the surface" (the *wound* goes underground); T23 "hold people accountable to those boundaries" (hold them, who hurt you, accountable).
**Slight (14):** T17 "create" (rebuild); T18 "very unforgiving" (harsh); T19 "are taught" (learn), "another gender" (the other); T20 "learn how to love yourself" (develop that love), "still not feel" (been unable to), "It's like the door"; T21 "what you think is coming from outside"; T22 "try to undermine" (undermine); T23 "be safe" (get safe); T24 "from the ways they were raised" (added); T25 "How will they" (Why should they), "any promise" (even a small one); T26 "target" (recommendation).
**Also:** broken English in P05M ("can't get downshift"), P07M ("palpitate"), T21 ("often in ways the two are all intertwined") and T24 ("make them off the hook"). P06M's fourth sentence is the source's own. Every figure and name is right.

**So version 3 already misses its bar (no claim changed), whatever Pangram says:** 14 changed in 83 sentences, against 8 in 126 for version 2.1. The checks still run once each, as frozen.
