# Writing method, version 3 (23 December 2026)

**Retired the day it was written. Pangram 4.2 came out on 23 December 2026, and the twenty locked texts below that passed 17 of 20 on 4.1 pass [1 of 20 on 4.2](../state/generation/emulate-wave27-20261223/RESULTS-AB.md).** Steps 1, 4 and 5 (facts from a real source, a fresh reader, questions taken to the source) are still sound for getting facts right. Don't use this page to pass Pangram.

For non-fiction from facts. [Version 2](WRITING-METHOD-V2.md) with the changes marked **new**. It isn't Joel's article workflow, which has its own rules in joel-articles.

1. **Take the facts from one real source and check each one** against its own words. Keep the odd details. Never fill a gap. Ask what the reader will want to know and put in what the source answers.
2. **New: fit the words to the facts, never the facts to the words.** Allow 38 to 50 words for each fact, and about 10 for a figure that goes in a list. Joel, 23 December: every fact stays.
3. **Brief one fresh writer** (`scripts/wave_brief.py --v1 --kind --real A --real B --form "…"`): reader and purpose, numbered facts, limits, Joel's two corrections, the sentence on cases, two real pieces of the same kind from before 2022, and the form in plain words. For a command, one small example that was really run.
   - **New, in the form:** the order in which this reader would ask things. Then: "Give each fact a sentence with room for its condition. Don't pack two or three facts into one sentence to save words; if the facts need more words than this, use them. Don't write about what isn't known."
   - **New:** no closing verdict or summary unless it says something new. "End when the last fact is told."
4. **Give it to one fresh reader** who only says what would stop them: a sentence read twice, one that doesn't follow, one that sounds wrong.
5. **Take each question to the source, then to the wording.** Check every fact off by number. **New:** the coordinator corrects a wrong fact with the fewest words possible, and sends anything longer to a writer.
6. **Write down the prediction, push the text, check it once.**
7. **New, if it's mixed:** give a fresh writer the whole text's brief again, with what the reader asked and the source answered. Patching only the marked stretches has mostly failed since wave 18. If the fresh text is mixed too, try Joel's own article rules; then it's a teaching text for him.

## Where it stands

It comes from repairing texts that had failed: four of five passed on the first check with every fact in ([hedges](../state/generation/full-facts-hedges-20261223/RESULTS.md), [wave 19](../state/generation/full-facts-wave19-20261223/RESULTS.md)). On ten subjects that weren't used to find it, [nine passed](../state/generation/version3-wave20-20261223/RESULTS.md) on the first check. On twenty more, fixed in advance, [17 passed](../state/generation/locked-test-wave21-20261223/RESULTS.md): both texts in seven kinds, one of two for reviews, product descriptions and FAQs. Step 7 then closed the review and the FAQ in [wave 22](../state/generation/product-figures-wave22-20261223/RESULTS.md). Product descriptions aren't solved: two new ones passed there, and the three that had failed failed again, with their figures as a plain list. In [wave 23](../state/generation/technical-products-wave23-20261223/RESULTS.md) four of eight new ones passed, two technical and two simple. On the four that failed, [wave 24](../state/generation/padding-wave24-20261223/RESULTS.md) got one through by forbidding padding, and none with another writer on the same brief. [Wave 25](../state/generation/tails-wave25-20261223/RESULTS.md) closed two of the other three by forbidding tails as well: three of six texts passed, one short of what the plan asked for a change to the method. [Wave 26](../state/generation/list-wave26-20261223/PLAN.md) works on the four technical products that have never passed.

A change to any step is a new version.
