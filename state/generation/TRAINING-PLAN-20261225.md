# Training our own rewriter: the first run (25 December 2026)

**The rule is lifted.** Joel, 25 December 2026, 15:42 UTC: "No the training rule was lifted." This replaces his rule of 23 December ("Model training doesn't start until we have zero fails consistently"). Training work may start. Spending on a GPU still needs his word.

**Why train.** The published 4B rewriter passes 4.2 on texts written from facts and fails on ordinary ChatGPT prose, four of four ([versions 14 to 17](checker-20261224/RESULTS.md)). Of its 10,581 training pairs 1.2% talk to a reader, and none of the collections they come from is of advice, travel or opinion. That is a comparison, not a test. The first run is the test.

**Question.** Same small model, same recipe, other pairs: does its free pass then turn ordinary ChatGPT prose Human on Pangram 4.2, with the claims kept?

## What stays and what changes

- **Stays:** Qwen3-4B-Base (Apache 2.0) and the published recipe ([code](https://github.com/YixuanEvenXu/humanization-by-iterative-paraphrasing), MIT): one pass over the pairs, LoRA of rank 128, learning rate 5e-5. So a difference comes from the pairs. The bigger model (a Qwen of about 27B to 30B, as Joel leans) comes after, if this holds.
- **Changes:** the pairs. About 3,500 whole texts of 300 to 900 words, roughly the 2 million words the published pairs hold.

## The pairs

1. **Human side.** Advice to a reader, explainers, travel and opinion, with a smaller share of profiles, reports and FAQs so that what passes now isn't lost. Published before 30 November 2022. Licence must allow commercial use: works of the United States government (public domain), CC0, CC BY, the UK's Open Government Licence. Address, date, author where given, and licence are kept for every text. Nothing by Joel, nothing private.
2. **AI side.** The same text rewritten by an open model whose licence allows training on its output, through Joel's Venice account, which he approved for this in the autumn. **No Claude or GPT output in any training pair,** and neither picks the pairs.
3. **Filter.** An open model scores whether the two sides say the same, with retries, as the published pairs were made. September's pilot stopped here: its rules (no shared run over 10 words, every claim in both directions) let 24 of 40 through where 28 was the bar. This time 40 texts are tried first and the share that gets through decides how many texts have to be collected, not whether to stop.
4. **Kept out:** the four texts of version 15 (N1 to N4), the long texts of versions 13 to 15, and every site or author of theirs. Pangram is no training signal and picks no pair; its terms bar that.

## The test

The free pass, one seed at 1.0, on N1 to N4, once each on 4.2: about 25 units, $1.25. With the published rewriter it was none of four.
- **Two or more Human:** the pairs were the reason. The checker and repairs go on top, then the bigger model.
- **None or one:** the pairs weren't enough. The next thing to look at is how the AI side was made and how much of it there was, before any bigger model.

## Time and money (estimates)

| Step | Time | Where | Cost |
|---|---|---|---|
| Collecting the human texts | 2 to 4 hours, mostly slow, polite downloading | laptop | nothing |
| Making and filtering the AI side | 4 to 8 hours, mostly waiting | Venice | a few dollars |
| Training the 4B | 1 to 2 hours with setting up; about 6 million tokens | rented 24 GB GPU | $1 to $2 |
| Test on N1 to N4 | about an hour | laptop, Pangram | $1.25 |
| Later: training a 27B to 30B | 4 to 8 hours a run | rented 80 GB GPU | $10 to $30 |

No step needs an SSD on Joel's laptop. It has no NVIDIA GPU, so nothing is trained there; the texts are well under 1 GB and the trained 4B adapter is about 0.5 GB.

## What is still needed

A rented GPU: Joel's Vast.ai account (credit of $9.80 on 30 September), a key for it in a file on his laptop, and his yes to a limit. Everything before that step needs neither.
