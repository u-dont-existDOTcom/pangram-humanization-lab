# Wave 27: Pangram 4.2, and Emulate on its own test (plan, frozen 23 December 2026)

Joel, 23 December: "i don't think 9 in 10 is good enough tho. i'm competing against Emulate.so which gets like 98% pass rate on pangram."

**The new bar:** at least the leaders' rate on the newest Pangram, with every fact kept. What was measured in public, the same day:

| | Pangram passes | Facts |
|---|---|---|
| Emulate, HumanizerEval's December test, Pangram 4.1 | 46 of 50 (92%) | judged 56 of 100 for completeness, 80 for accuracy; 2 of 50 rewrites free of unsupported additions |
| The best three there (Phrasly Ultra, WriteHuman, Rephrasy) | 49 of 50 (98%) | 62 to 73 for completeness; 0 of 50 free of unsupported additions |
| This programme, version 3's locked test, Pangram 4.1 | 17 of 20 (85%) | every fact kept |

Sources: [the test's scores](https://github.com/StealthGPT-Labs/humanizer-benchmark/tree/main/reports/2026-12-19-ecogpt-comparison) (run by StealthGPT, which is one of the tools tested) and [wave 21](../locked-test-wave21-20261223/RESULTS.md). The two rows aren't the same task: Emulate rewrote AI drafts, we wrote from sources.

**Pangram changed today.** [Version 4.2](https://www.pangram.com/research/model-card/pangram-4-2) came out on 23 December. Every result here so far is from 4.1.

## A. Do our results hold on 4.2?

Wave 21's twenty texts, letter for letter, once each on 4.2, the three misses too. Twenty checks, about 115 credits.
- **At least 16 pass:** the 4.1 results stay usable as evidence.
- **13 or fewer:** they don't carry over. Every rate is marked "4.1", and the method is tested again on 4.2 before anything else.
- **14 or 15:** name the kinds that changed.

## B. Emulate on 4.2

The published rewrites of ten of its fifty inputs, once each on 4.2. Ten checks, about 55 credits.

**Which ten:** one of each of the test's ten genres, and each of the five models that wrote the inputs twice: samples 001, 007, 013, 019, 025, 026, 032, 038, 044 and 050. The rule was set before any text was written or checked. Emulate passed all ten of these on 4.1 (its four misses are 006, 012, 017 and 040), so the choice favours Emulate.

## C. Version 3 on the same ten inputs

The coordinator lists every claim in the input. One fresh writer for each, version 3's brief, two real pieces of the same kind; one cold reader; one check each on 4.2. Ten checks, about 75 credits. The input is the source: nothing is added from outside, and what it says is invented stays marked as invented.

**Facts, counted blind:** a fresh chat gets the claim list and both rewrites, ours and Emulate's, without names and in mixed order, and says for each claim: kept, partly, missing or changed. It also lists what each adds.

- **9 or 10 pass, every claim kept:** freeze a run on all fifty inputs.
- **5 to 8:** D, then see what the misses share.
- **4 or fewer:** version 3 doesn't work when the material is itself an AI draft. The next wave changes the method for that.

**A risk known beforehand:** facts that a model invented read 0% Human in every wave that tried them, and half of these inputs are invented scenes.

## D. Second texts

Only for C's misses, by version 3's step 7: a fresh writer, the whole brief again, one check. Ten at most.

## Two rates, always apart

**First check:** texts that pass the first time. **Delivered:** texts that pass within the tries the plan allows. A tool that checks its own output sells the second. Neither is reported as the other, and a text that lost a fact counts as a miss in both.

**How many texts it takes:** 50 of 50 shows a rate of about 94% or more (one-sided, 95% sure). To show 98% or more takes about 149 in a row without a miss. Ten or twenty texts can't show it.

**Most checks in this wave: 50, about 330 credits.** Nothing is bought. Approval: Joel's standing yes of 23 December (runbook, step 8).

The inputs and Emulate's rewrites aren't copied here: the test's site offers them to read but names no licence. They are named by their hashes in `inputs.json`.

## Amendment, 23 December 2026, after A and B, before anything below was written or checked

**What A and B showed:** wave 21's texts went from 17 of 20 on 4.1 to 1 of 20 on 4.2. Emulate's ten went from 10 to 9. By the plan's own rule version 3 doesn't carry over, so part C doesn't use it.

**Joel, 21:28 UTC:** "we should be testing ours against humanizereval's top right? which is phrasly ultra". Phrasly Ultra is first of 24 there. Its rewrites aren't offered ("Due to an existing agreement with the Phrasly team"), so its rate on 4.2 can't be read. **B2:** the runner-up, WriteHuman, also 49 of 50 on 4.1: its rewrites of the same ten inputs, once each on 4.2. Ten checks, about 55 credits. The bar stays Phrasly's 98%.

**C, changed:** the same ten inputs, rewritten by Joel's own article rules instead of version 3. One stretch from each of his ten published guides, all written or repaired by those rules, read 100% Human on 4.2 in nine of ten the same evening. The writer is GPT 6.3 Astra at "Très élevé" in his "Article Skill Latest" project, reading the rules from joel-articles itself, as his articles are done since 16 December. It gets the ten inputs in one message, is told that every claim stays and nothing is added, and is told not to run Pangram. One chat writes all ten, so they aren't independent of each other. Then, as planned: one cold reader, the blind count of claims against the top tools' rewrites, the prediction, the push, one check each. The decision rule for C is unchanged.

**Most checks now: 60** (20 + 10 + 10 + 10 + 10).
