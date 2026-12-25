# Which route could beat Phrasly and pay for itself (24 December 2026)

Joel, 01:11 UTC: "which of these options is most likely to prodce something that can beat phrasly and be commercially viable (cost effective)? or some combination to end up at 3?" The options are the numbered ideas in the [HIP results](hip-test-20261223/RESULTS.md). This is a recommendation; nothing here has started. **Training still waits for Joel to lift his rule.**

**Recommendation: idea 1, then idea 3, keeping idea 1's checker in the finished product. Skip idea 2 unless both stall.**

## Where Phrasly can be beaten

From its own pages:

- Its modes are one model at different decoding settings, the same randomness dial found here ([November benchmark](https://phrasly.ai/blog/phrasly-ultra-lite-benchmark-november-2026)).
- It takes the whole text in one request and splits nothing (same page). That fits the drift Joel saw past 200 to 300 words.
- Its own grader gives it 7.25 out of 10 for meaning kept on 876 texts (same page), and its September benchmark counts 0.85 unsupported changes a rewrite at 604 to 900 words ([benchmarks](https://phrasly.ai/benchmarks)).
- On passing it is hard to beat: 49 of 50 on Pangram 4.1 in HumanizerEval's December test, and it is tuned for GPTZero and others as well. Nothing here has been tested on any detector but Pangram.

So the way to win is **facts kept in long texts, at about the same pass rate**.

## What each route costs to run (estimates)

Token prices from [Fireworks](https://docs.fireworks.ai/serverless/specialized-model-inference/overview): Qwen 3.8 27B with an adapter $0.35 in and $1.50 out per million, no idle charge; GLM 5.3 Flash as the checker $0.15 and $0.50. Phrasly sells unlimited use at $10.99 a month, billed yearly ([pricing](https://phrasly.ai/pricing)).

| Route | 1,000 words | A user with 50,000 words a month | 500,000 words |
|---|---|---|---|
| Idea 1 alone: three versions of every sentence, all checked | 2 to 3 cents | up to $1.65 | up to $16.50 |
| Ideas 1 and 3: trained model, every sentence checked, one in five redone | about 1 cent | about $0.60 | about $6 |
| Idea 3 alone: one pass, no check | under half a cent | about $0.13 | about $1.30 |
| Idea 2 | its own GPU: about $1,450 a month always on, or 132 subscribers before anything else | | |

## Why idea 3 is needed for a product

- The adapter tested is Apache 2.0, but its authors ask that it not be used to get round authorship checks in the real world, and its pairs were written by an OpenAI model. A product needs its own adapter and its own pairs.
- Qwen 3.8 27B is Apache 2.0 and can be served with an adapter by the token (rank 64 at most; the paper used 128). Whether the recipe works on it is untested.

## Steps and gates

1. **Automate the sentence checker** with an open model as the judge, on the ten sections and on two texts of 600 to 900 words. About 50 Pangram credits and a dollar or two. Go on if at least 9 of 10 sections and both long texts read Human with no claim changed.
2. **Make our own pairs** (needs the rule lifted): human text licensed for commercial use, with advice to a reader in it, and the AI side by an open model. Step 1's faithful and drifted versions become the second round.
3. **Train on Qwen 3.8 27B.** About $25 a run at Fireworks' August price for a similar model; expect several.
4. **Test on 50 texts** on Pangram, with every claim compared. About 350 Pangram credits. (Other detectors only if users ask for them: see below.)

My guess for the money before knowing whether it beats Phrasly: $100 to $200, besides the Pangram credits.

**My odds, as guesses:** better than Phrasly at keeping facts in long texts, about 7 in 10. Level with it on passing, across several detectors, about 4 in 10.

**Pangram only, for now (Joel, 24 December 2026, 01:18 UTC):** "for now i'm not interested in passing anything other than pangram, i've found the other detectors to be too unreliable. but i guess if users demand that we can look at that at some point." So the odds above for "several detectors" aren't the target any more, and step 1 has started: [plan](checker-20261224/PLAN.md), [first results](checker-20261224/RESULTS.md). **Where it stands at 06:30 UTC:** versions 2 and 2.1 of the checker, with a free local judge, make long texts pass: three of four between 400 and 810 words came out 100% Human, and nine of Joel's ten sections. Claims still shift, 13 in 186 sentences, because the small judge often picks the wrong version from good ones. Version 3, where it compares them side by side, is done (10:50 UTC): 10 of 10 sections and 4 of 6 unseen paragraphs Human, but 14 claims changed in 83 sentences, so step 1 still isn't passed. Version 4 (12:05 UTC) let a strong judge, ChatGPT, choose from the same versions for free: no claim changed by both readers, but 8 of 10 sections and 3 of 6 paragraphs Human, because for 29 sentences the rewriter had offered no faithful version or only a near-copy. So a bigger judge fixes the claims, not the pass rate. Version 5 (15:50 UTC) gave those sentences more versions: 10 of 10 sections and 4 of 6 paragraphs Human, no claim changed by both readers. Version 6 (20:10 UTC) took the same method to two unseen long texts: every claim kept, but both 100% AI, so **step 1 isn't passed** and the hosted judge isn't worth an account yet. Version 7 (20:35 UTC) left the rewriter free on them: three of four still 100% AI, one 25%, so a better judge wouldn't help there. Versions 8 to 13 (to 25 December, 03:40 UTC) found out where the free run works: in one pass over the whole text, 17 of 17 runs read Human, on eight kinds of long text (reviews, profiles, release notes, a letter, a grant summary, a lesson, a product description, FAQs), a vaccination explainer sometimes, a bicycle guide never. But one pass changes and invents facts, so none of those is usable. Version 14 (06:10 UTC) kept the free pass and redid only the sentences where a claim moved: three of four texts Human, no claim changed by both readers. The fourth reads 100% AI, because the version taken for it was nearly a copy. Next: [version 15](checker-20261224/PLAN-V15.md), with copies left out, on that text and on four new ones of the kinds people bring to a humanizer. If those four pass with every claim kept, step 1 is passed. **Version 15 (09:10 UTC): that text passes now, so four of four texts written from facts read Human with every claim kept. The four new ones, ordinary ChatGPT prose, all read 100% AI, already in the rewriter's own free pass.** So step 1 can't be passed on what customers would bring with this rewriter, however good the judge. Where it works it would cost about 6 cents per 1,000 words, not 2 to 3 (an estimate). Writing the text anew from its facts first passes one of four (version 17, 09:35 UTC). The two ideas not tried, the same rewriter at 14B and steering a bigger model with it, rest on the same training pairs, of which 1.2% talk to a reader. **So what is left is steps 2 and 3: our own pairs and our own training, on the kinds of text people bring. That waits for Joel's rule, "zero fails consistently", which this rewriter can't meet on ordinary prose. He lifted the rule on 25 December, 15:42 UTC: [the first run's plan](TRAINING-PLAN-20261225.md).** What today adds to those steps: the human side of the pairs has to be advice, explainers, travel and opinion, not news and abstracts; the four ordinary texts of version 15 are the first test, before any larger one; the checker (near-copies out, a judge, one round of repairs) stays as it is, because it brought 16 changed claims down to none; and the cost to beat is about 6 cents per 1,000 words, which a rewriter that needs fewer tries would bring down.

**Running risk:** detectors move. When GPTZero released 5.0b, Phrasly's pass rate there fell to 63.4% until it retrained ([its post](https://phrasly.ai/blog/phrasly-ultra-november-2026-update)). A product means retraining a few times a year.

Phrasly's terms bar using it to compete, so it isn't run for any of this: its published figures and HumanizerEval's are the yardstick.
