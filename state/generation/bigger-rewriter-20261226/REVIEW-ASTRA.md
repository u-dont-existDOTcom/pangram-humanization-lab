# The outside review of the training strategy, 26 December 2026

Reviewer: GPT-6.3 Astra, effort Pro, in [this ChatGPT chat](https://chatgpt.com/c/6b3021f3-6d08-83e8-8182-e8c002dd0e42) (opens on Joel's account; its nine-page PDF is there too). It got [STRATEGY.md](STRATEGY.md) and five questions. Below is what we take, in our own words.

## Taken

1. **Facts change partly because of the pairs.** Where the AI version lacks something the person's text has, the training rewards the model for putting it in from nowhere. It then does the same with a customer's text. So the check that matters most is "in the person's text, but not in the AI version", and pairs that fail it go out.
2. **Count texts without a single changed fact,** not the average number of changes. At 99% a fact, a text with 80 facts comes through whole only 45% of the time.
3. **Keep the 14B, no more rounds for now.** The seven rounds brought 26 passes instead of 14, but the passes that are also usable stayed at three.
4. **Leave out the forum answers and the way through bare notes.**
5. **Train on whole texts,** as a start 60% complete articles (also of 1,200 to 1,500 words), 30% passages, 10% texts that are good already and are hardly touched.
6. **AI versions in short pieces, but with the whole article in view,** so that the pieces fit together.
7. **Test the checker itself** with 32 texts that carry one planted error each, and their 32 clean twins, before trusting its zeroes.
8. **Temperature 0.5 against 1.0** on the same model: cheap, may keep more facts.
9. **A label for the kind of text** in the prompt, tested with and without.
10. **If a later round is needed,** let it learn which of two faithful rewrites an editor would have to change less. No detector in it.

## Tested and turned down

**Its main explanation for the whole texts:** that passages fail independently and a text needs all of them. By that rule four Human passages make a Human text. They don't: see RESULTS.md, 20:50 UTC. The result went back to the reviewer with the question what the scanner sees in 600 words that it doesn't see in 150, and what training should change for it.

## Differences in the numbers

Its costs use $2.69 an hour; ours is $1.54. It reads the gain from 14 to 19 passes as unproven, and so do we (one-sided p 0.19).

## Order from here

1. What do whole texts that pass have that ours lack? (second answer of the reviewer, small tests, at most about 300 credits)
2. AI versions of the 2,759 good articles, checked by Claude for facts, above all for what is missing; longer articles (1,000 to 2,000 words) gathered as well.
3. The 14B on whole texts.
4. Measure: whole texts that read Human, have no changed fact and are usable.
