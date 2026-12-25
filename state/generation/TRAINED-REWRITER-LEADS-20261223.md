# Training a rewriter: what was tried, and what has been published since (23 December 2026)

Joel, 23:16 UTC: "how difficult would it be to train a model tho bc we did try that before and failed if you recall", and 23:18: "i think GPT is the one that tried it tho not you". This note answers him. **It starts no training.** (Joel lifted the rule against training on 25 December 2026: [plan](TRAINING-PLAN-20261225.md).) His rule stands: none until waves pass with zero fails, and he isn't asked for it.

## What was tried

- **Joel's own LoRA with GPT**, before 29 September: "it didn't seem useful at all".
- **The pilot of 29 September.** GPT ran it, Claude designed it. **No model was ever trained.** It stopped at making the training pairs: Claude's rules for a pair (no shared run over 10 words, every claim present in both directions) let 24 of 40 through where the bar was 28, then 16 of 32. Cost $10.19 on Vast.ai, server destroyed on 30 September ([report](https://github.com/u-dont-existDOTcom/joel-articles/blob/gpt/reverse-pilot-20260929/docs/reverse-model-20260929/PILOT-RESULTS.md)).

## What has been published

| | HIP ([paper](https://arxiv.org/abs/2605.19516), [code](https://github.com/YixuanEvenXu/humanization-by-iterative-paraphrasing)) | HALO ([paper](https://arxiv.org/abs/2609.31876)) |
|---|---|---|
| Idea | the pilot's idea: a LoRA that turns the AI version back into the human original, run several rounds | no training: an agent (Claude) builds the text out of pieces sampled from a base model |
| Pairs | over 10,000, made with a plain "rewrite this", a meaning score and retries | none |
| Result on Pangram | gets past it in the paper, version not stated; weaker than HALO on Pangram 4 in HALO's tests | share read as AI from 77% to 24% overall on Pangram 4 |
| Cost to meaning | drops a little every round | small on factual tasks, larger on medical answers |
| Released | code (MIT), 14 trained adapters, the pairs | no release seen |

- HIP also found that fine-tuning a GPT model through OpenAI's service didn't get past detectors, which fits Joel's first try.
- **Neither has been tested on Pangram 4.2.**
- The Qwen adapters are Apache 2.0. Their authors ask that they not be used to evade deployed academic-integrity, authorship or provenance systems. So they're for a test, not for his published articles.
- The pairs' AI side was written by an OpenAI model, and the dataset gives no single licence. Training on them needs that settled first.
- HIP needs no detector while training. Pangram's terms (10.3) bar automated access, so its web app isn't a training signal.

## Next, if Joel says yes

A test, not training: the released Qwen3 4B adapter on the ten sections of [wave 29](pairs-wave29-20261223/RESULTS.md), at 1, 3 and 5 rounds, checked on 4.2 with every fact compared. It can run on his laptop's processor (12 threads, Ollama installed, 29 GB free; about 10 GB of downloads). Claude's workspace can't reach Hugging Face. If it fails on 4.2, HALO is the next candidate. If it passes, that is the evidence for or against changing his training rule, which is his to change.
