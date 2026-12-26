# Training our own rewriter: the first run (25 December 2026)

**The second run (26 December) is in [its own log](polished-pairs-20261226/RUN-2-LOG.md):** pairs from ordinary people's posts, then rounds against our own detector and a claim check.

**Done, 19:02 UTC: [results](training-pairs-20261225/RUN-1-RESULTS.md).** None of the four test texts passes. Next, if Joel agrees to the cost: [pairs whose AI side is a polished article](plain-wording-20261225/RESULTS.md). A person's content in AI wording does, with 2.5 times fewer changed claims than the published rewriter.

**The rule is lifted.** Joel, 25 December 2026, 15:42 UTC: "No the training rule was lifted." This replaces his rule of 23 December ("Model training doesn't start until we have zero fails consistently"). Training work may start. Spending on a GPU still needs his word.

**Started, 25 December, 16:10 UTC.** Joel, 15:58 UTC: "we can start now then with the small model it already worked on all that it was trained on". Then, on the AI side of the pairs: "I am not training a competing model to chatgpt" (15:59) and "No can use my openai or claude keys tho" (16:01). So:

- **The AI side is written by GPT-6 Luna through his own OpenAI key**, paid by the token, at most $8. Not Venice, and not his ChatGPT account: OpenAI's terms bar pulling output out of ChatGPT automatically. This replaces the older line "no GPT output in training data". Whether a humanizer competes with OpenAI is his call as the account's owner, and he has made it.
- **No Claude output** goes into the pairs. That line stays.
- **Two variants on the same rented machine**, about a dollar more: **A**, our pairs on the bare model; **B**, our pairs on top of the published rewriter, which already handles the kinds it was trained on. A is the one a product could use, since the published one's authors ask that it not be used against authorship checks. B tells whether more pairs on top is enough.
- Another chat of his collected texts at the same time ([pull request 256](https://github.com/u-dont-existDOTcom/pangram-humanization-lab/pull/256)). One run, one bill: this one. What is in the pairs and how they were made: [the pairs](training-pairs-20261225/WHOLE-TEXTS.md).

**Why train.** The published 4B rewriter passes 4.2 on texts written from facts and fails on ordinary ChatGPT prose, four of four ([versions 14 to 17](checker-20261224/RESULTS.md)). Of its 10,581 training pairs 1.2% talk to a reader, and none of the collections they come from is of advice, travel or opinion. That is a comparison, not a test. The first run is the test.

**Question.** Same small model, same recipe, other pairs: does its free pass then turn ordinary ChatGPT prose Human on Pangram 4.2, with the claims kept?

## What stays and what changes

- **Stays:** Qwen3-4B-Base (Apache 2.0) and the published recipe ([code](https://github.com/YixuanEvenXu/humanization-by-iterative-paraphrasing), MIT): one pass over the pairs, LoRA of rank 128, learning rate 5e-5. So a difference comes from the pairs. The bigger model (a Qwen of about 27B to 30B, as Joel leans) comes after, if this holds.
- **Changes:** the pairs. About 3,500 whole texts of 300 to 900 words, roughly the 2 million words the published pairs hold.

## The pairs

1. **Human side.** Advice to a reader, explainers, travel and opinion, with a smaller share of profiles, reports and FAQs so that what passes now isn't lost. Published before 30 November 2022. Licence must allow commercial use: works of the United States government (public domain), CC0, CC BY, the UK's Open Government Licence. Address, date, author where given, and licence are kept for every text. Nothing by Joel, nothing private.
2. **AI side.** The same text written anew by GPT-6 Luna in one step, like the published pairs, whose AI side a GPT model wrote too.
3. **Filter.** A second call compares both texts claim by claim, in both directions; one repair; a second check. A pair counts when at most one small difference is left, the length is within 80 to 125%, at most 30% stands in copied runs of six words, and every quotation is untouched. September's pilot stopped at this point with 24 of 40.
4. **Kept out:** the four texts of version 15 (N1 to N4), the long texts of versions 13 to 15, and every site or author of theirs. Pangram is no training signal and picks no pair; its terms bar that.

## The test

The free pass on N1 to N4, on 4.2: about 25 units, $1.25, for variant A, and the same again for B. About 62 units are left. With the published rewriter it was none of four. Fixed before any text is written:
- Each variant writes four versions of each text on the rented machine (seeds 1 to 4, temperature 1.0). **Seed 1 is the one checked,** unless it didn't end, runs under 70% or over 140% of the source's length, or is over 50% copied; then the next seed that holds. No choosing by eye.
- A is checked first. B is checked only if A gets fewer than four.
- Both also write K2b, K5a (the published rewriter passes), E09 and E07 (it mostly doesn't). Read for changed claims, not checked on Pangram unless units are left.

- **Two or more Human:** the pairs were the reason. The checker and repairs go on top, then the bigger model.
- **None or one:** the pairs weren't enough. The next thing to look at is how the AI side was made and how much of it there was, before any bigger model.

## Time and money (estimates)

| Step | Time | Where | Cost |
|---|---|---|---|
| Collecting the human texts | done: about 7,500 texts in 25 minutes | laptop | nothing |
| Making and filtering the AI side | about an hour | OpenAI API | at most $8 |
| Training the 4B, both variants | 2 to 4 hours with setting up | rented 24 GB GPU, $0.20 to $0.50 an hour on 25 December | $1 to $2 |
| Test on N1 to N4 | about an hour | laptop, Pangram | $1.25 |
| Later: training a 27B to 30B | 4 to 8 hours a run | rented 80 GB GPU | $10 to $30 |

No step needs an SSD on Joel's laptop. It has no NVIDIA GPU, so nothing is trained there; the texts are well under 1 GB and the trained 4B adapter is about 0.5 GB.

**Why the training isn't done on the laptop** (Joel, 16:40 UTC: "Why not use the local model we have been using"). It is that model: the same 4B, and variant B goes on from the very adapter that runs on his laptop. Only the training step is rented; the result comes back and runs on the laptop as before. Measured there on 25 December: the 0.6B sibling needs 0.020 seconds a token, so the 5.36 million tokens would take it about 30 hours, and the 4B, six to seven times bigger, about 8 days a variant. That is an estimate from two steps. The 4B in full precision also needs 16 GB for its weights alone, with about 10 GB free.

## What was still needed

Joel put $10 on the Vast.ai account at 17:08 UTC on 25 December; the run cost $1.04.
