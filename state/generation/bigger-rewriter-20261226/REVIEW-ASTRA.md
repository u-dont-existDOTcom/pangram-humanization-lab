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

## Its second answer (20:49 UTC) and what came of it

It withdrew its explanation, asked where the verdict turns with length, and suspected mostly recurring habits of wording, then how one paragraph follows from the other, and least of all the outline. The tests it asked for and three of our own say something else: **what decides at length is whose content it is.** Our rewriter's whole texts read Human whenever the content is a person's, even with ChatGPT's plan and words in between, and AI when a model made the content up. See RESULTS.md, 21:25 UTC. Its advice to hold back the training until this was clear was good; now it is clear enough.

## Its third answer (21:27 UTC)

Before the flow tests of 21:46 it had only our 21:25 finding. It suspects that our training examples simply cover drafts with a person's content and not drafts a model made up. It suggests a second set of examples: 100 to 200 drafts made by a model and edited by people under strict rules about facts; a test on six texts of each kind; and, as a control, fresh ideas of a person that were never published.

What we do instead, first: the 21:46 tests show that flow is a lever we can teach without hiring anybody. So the good articles get AI versions in a *model's* flow (`aiflow.py`), and the model learns the way back to the person's. Drafts edited by people stay the next thing to try if that doesn't move the drafts a model made up. The control stays open.

## Order from here (21:30 UTC; step 1 now includes the versions in a model's flow)

1. The 14B on article pairs only: old blogs, web opinion and advice, and the good articles with Gemma's versions checked by Claude (nothing missing, at most two other differences), with articles of 900 to 2,000 words among them.
2. Two tests, counted apart: drafts with a person's content and drafts a model made up. For each: reads Human as a whole, no changed fact, usable.
3. The control that is still missing: content written this year and never published.
4. Drafts a model made up: is there any way that keeps every claim? Until then we can't promise it for those.

## The order before that

1. What do whole texts that pass have that ours lack? (second answer of the reviewer, small tests, at most about 300 credits)
2. AI versions of the 2,759 good articles, checked by Claude for facts, above all for what is missing; longer articles (1,000 to 2,000 words) gathered as well.
3. The 14B on whole texts.
4. Measure: whole texts that read Human, have no changed fact and are usable.
