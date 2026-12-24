# Version 6: two long texts it has never seen (frozen 24 December 2026, before any version is written)

**Question.** With a strong judge and enough tries, all ten sections now read Human and no new sentence changed a claim ([version 5](RESULTS.md)). But rules and tries were shaped on those same sixteen texts. Does the method, fixed in advance, hold on two texts of about 600 words that nothing was tuned on? That is what is left of step 1 of [the product route](../PRODUCT-ROUTE-20261224.md).

Version 5 missed its own bar for the paragraphs (4 of 6, needed 5), so the long texts don't come from that bar. They come from its rule "look at which sentences read AI": the two that fail are a list of medical signs, and one stretch at Low confidence that flipped on a small change of word order. Neither tells how whole texts do.

**Texts:** [v6in.json](v6in.json), from [wave 27](../emulate-wave27-20261223/RESULTS-C.md): **E09**, a guide to preparing a bicycle for wet weather (602 words), and **E07**, how vaccination creates immune memory (635 words). Written by GPT 6.3 Astra under Joel's article rules. Both read 100% AI on 4.2, High in every word, and both already have straight apostrophes, so the source needs no new check. The rewriter and its rules never saw them. 71 sentences.

**Versions.** The same rewriter, alone, on Joel's laptop: 16 of each sentence, half at 0.8 and half at 1.0. Same plain-code rules, same near-copy limit (0.75); each text's own terms are listed by the small model first, as in version 3. Nobody has judged yet while it writes, so the text so far takes the offered version nearest the source. Script: [v6.py](v6.py), run by [v6-quiet.sh](v6-quiet.sh): capped at 12 GB, only while the laptop is quiet, ends by itself after 10 hours.

**Judge.** As in version 5: ChatGPT, latest model at "Très élevé", temporary chat, personalization off, the same instructions, groups A and B, one chat for each text. **Second round:** sentences for which it finds none get 32 more versions, with the first round's choices as the text so far, and the same judge in a fresh chat. If there is still none, the source sentence stays. No third round.

**Second reader.** As before: a fresh chat, blind, which gets every source sentence with the new one. To keep it honest, X and Y are the new sentence and the first round's text so far (chosen by nobody) in random order, the order's hash pushed first. My own count before that and before the checks.

**Pangram 4.2:** each text once; 16 credits at most.

**What decides**
- Both texts Human and no claim changed by both readers: step 1 is passed, with ChatGPT standing in for the judge. Then put a hosted open judge to Joel (an account with a few dollars), since a product can't use ChatGPT in the browser.
- Human, but 1 to 3 claims changed by both readers: the judge misses things in long texts. Next, a second pass of the judge over the finished text.
- One or both not Human: compare the AI stretches with the Human ones (source kept, near-copies, kind of sentence) before any new version.
- More than 3 claims changed by both: the clean results of versions 4 and 5 don't carry over.

**Prediction:** E09 Human, E07 mixed, because it has many fixed terms; 12 of 71 sentences without a faithful version after the first round and 4 after the second; 1 claim changed by my count.

**Started** 24 December 2026, 15:53 UTC, as unit `hip-v6` on Joel's laptop, from commit 45874f6. When `v6-h.log` in `~/claude-work/hip-test` ends in DONE, collect `v6-h.json`. Expected about 18:45 UTC; later if the laptop is busy.


## Choices and claims counted before the second reader and before the checks (24 December 2026)

The laptop finished the first round at 17:29 UTC (`v6-h.json`, sha256 `e785caf6630a890926bb85cc4b1f1706672e135e8531a9649a1a592cb32644ff`) and the second at 20:00 UTC (`v6r2-h.json`, sha256 `dad29b41f47164622463f7973eae291a93636e76202d1d0ad9c1db9e30498c09`). The judge was ChatGPT's latest model at "Très élevé" in three temporary chats, personalization off: one for each text, sent about 19:43 UTC, and a fresh one for the second round, sent about 20:03 UTC. Prompts: [v6-judge-packets.json](v6-judge-packets.json), [v6r2-judge-packets.json](v6r2-judge-packets.json). Choices: [v6-choices.txt](v6-choices.txt), [v6r2-choices.txt](v6r2-choices.txt), sentence by sentence in [v6-picks.json](v6-picks.json). Texts: [batch-v6.json](batch-v6.json). Scripts: [v6-packets.py](v6-packets.py), [v6b.py](v6b.py), [v6-final.py](v6-final.py).

**First round: 66 of 71 sentences got a version** (E09: 29 of 34; E07: all 37). For three the judge took none (E09-1, 7, 26). E09-5 and E09-8 had nothing to judge: the small model had listed "clip-on kind" and "complete change of clothes" as fixed terms, so the plain-code rule refused every rewording. **Second round: four of the five got one**; E09-5 keeps the source. So **70 of 71 are new, one is the source's.** Group B holds only versions refused by the small-word rules alone, near-copies left out.

Counted by the watcher session (Claude), which knows the source and which version is which:

- **Changed: none.**
- **Slight (13):** E09-1 "what part of the water" (how much); E09-3 "biggest change" (biggest improvement); E09-20 "make sure your brakes are working consistently" (keep them working); E09-23 "wash the chain clean", "thoroughly" is gone; E07-1 "when it encounters it" (by the time), "recognize" (know how to recognize); E07-4 "itself" is gone; E07-6 "alert the rest of the immune system" (sound the alarm); E07-11 "the first immune response" (this first response); E07-17 "selection" isn't named; E07-25 "soon" (quickly); E07-30 "do not match up" (no longer fit); E07-34 "focus on different aspects" (differ in which they emphasize); E07-35 "the immune system keeps" (the body's).
- **Clumsy but not broken:** E09-2 "drenches you as well as the dirty water"; E07-37 has the British "recognise".
- Every figure and name is right.

The second reader's packet is [v6-second-packet.json](v6-second-packet.json); the hash of its order is in [v6-second-order.sha256](v6-second-order.sha256), pushed before the packet is sent.
