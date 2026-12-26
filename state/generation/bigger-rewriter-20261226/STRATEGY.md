# Training strategy for the rewriter, as of 26 December 2026, 20:20 UTC

Written for an outside review. All numbers come from the lab's own tests; details and Pangram links are in [RESULTS.md](RESULTS.md).

## Goal

One small model that takes an AI-written draft and writes it the way a person would, good enough to sell against the best commercial tools.

- It reads fully Human on Pangram 4.2, first try, for passages and for whole texts of 500 to 1,500 words.
- Every fact of the draft stays and nothing is added. The user is never asked to add anything.
- It stays the same kind of text: an article stays an article. No typos, no forum chat.
- It is cheap to run: one consumer or mid-range GPU.

Only Pangram counts as a detector for now. Its readings decide between directions; they are never used as a training signal and never choose a training pair.

## How it is trained now

Input `<source_text>AI text</source_text><target_text>`, output a person's text. Base models, not chat models: Qwen3-4B-Base and Qwen3-14B-Base, LoRA rank 128, one epoch, learning rate 5e-5, batch 6, loss on the target only. Sampling at temperature 1.0, top-p 0.95.

**Pairs.** The target is a real text published before November 2022. The source is an AI version of it with the same content.
- 4,555 official and company blog posts (AI side: reworded by a GPT model; median 571 words).
- 3,448 web texts and forum answers (AI side: written up as polished articles; 2,798 of them are forum answers).
- 4,084 more people's texts, mostly from forums (AI side: a GPT model took bare notes from the person's text, then wrote an article from those notes; checked and mended for facts).

**Rounds after that (DPO).** Seven rounds: 8 tries for each of about 700 sources, scored by our own small detectors and a claim check, the better try against the worse one, small LoRA step, repeat.

## The test

61 passages of two or three paragraphs (106 to 241 words) from 16 AI texts by six models (ChatGPT, Claude, Gemini, Grok, DeepSeek and others; essays, how-tos, explainers, reports, opinion). One try each, nothing chosen. "Usable" and "kind" are one reading by Claude Haiku, which is strict and noisy: a second reading of the same texts moved usable from 8 to 15 for the first row and from 4 to 8 for the third.

| Version | Fully Human | Mean Human share | Usable with one or two small fixes | Both | Claims different a passage | Broken places |
|---|---|---|---|---|---|---|
| 4B, 8,003 pairs | 14 | 25% | 15 | 3 | 4.0 | 1.4 |
| 4B, 12,087 pairs | 19 | 37% | 17 | 6 | 4.7 | 1.5 |
| 4B, 8,003 pairs + 7 rounds | 26 | 49% | 8 | 3 | 1.9 | 1.3 |
| 14B, 8,003 pairs | 13 | 26% | 31 | 6 | 3.5 | 0.7 |

Whole texts (about 650 words): none of 16 passes with any version. In whole texts the claims that differ were 8.4 (4B), 7.0 (14B), 3.2 (4B after the rounds).

By kind, after the rounds: ordinary questions 9 of 15, how-tos 6 of 13, opinion 3 of 12, argumentative essays 0 of 3, research explainers 0 of 3. By source model: GPT 7 of 12, Gemini 4 of 16, Claude 1 of 5.

## What we learned

1. The rounds gained passes partly by turning articles into forum posts ("First off", "folks", exclamation marks, quotes around words). The judge of the rounds never looked at the kind of text.
2. Our own detectors can't lead further rounds. Retrained on our rewriter every round they learned its fingerprint. A general one (1.7B, trained on 25,500 people's and 42,400 AI texts by many models, never on our rewriter) tells our Pangram passes from fails at 0.61 to 0.63 at best (0.50 is chance), and calls nearly everything after the rounds human. A 4B one is nearly trained.
3. Picking the best of 32 tries by our detectors adds nothing.
4. The people's side of our pairs is itself rough. Read beside its AI version, it was "usable" in 23 of 50 blogs, 25 of 49 web texts, 19 of 50 of the notes pairs and 7 of 50 forum answers.
5. The model before the rounds changes far more facts than its pairs do (1.3 against 0.2 to 0.5 claims per 100 words), so this is not only copied from the data.
6. The two best commercial tools we could test change about three times as many claims as ours after the rounds, and pass nearly always.

## The plan now

1. **Better targets.** 2,759 well-written, openly licensed articles from before November 2022 (essays and opinion 969, workplace 456, news 350, science and health 301, personal 250, reviews, how-tos), prose rated 9 or 10 of 10, at most 60 from one site. About 10,000 more texts are not rated yet.
2. **AI versions by several open models**, so the model doesn't learn one maker's style. Claude Haiku lists every fact that differs, an open model mends, Claude checks again, the rest is thrown out. (Claude writes no training text.) First results: the way through bare notes fails with small open models: 8 to 12 claims differ a text, 9 after mending. Straight from the person's text, Mistral 24B differs in 4.0 (median 3), but copies 22% of the six-word runs and leaves 17% of the length out. Piece by piece, Qwen3-14B, Gemma 12B and gpt-oss-120b are being tried.
3. **Train the 14B** on the blogs, the web texts, the notes pairs and the new ones, without the forum answers.
4. **Test** on the 61 passages: passes *and* usable is the number that counts (best so far 6 of 61).
5. **Rounds only after that**, on the 14B, with the claim check and a check of the kind of text in the choice.
6. **Later, a cycle** whenever Pangram changes: new data, training, test. One cycle costs about $6 on a rented RTX PRO 6000.

## Limits

- No paid API for checks (Claude's command line on the owner's plan is fine), no text written by Claude in training data, no private data.
- About 900 Pangram checks of 100 words left this month; the 61 passages cost about 140.
- Rented GPUs, single machine, a few hours a day.

## Where we are least sure

- Whether more and better pairs alone can bring whole texts from 0 to most, or whether something else is missing (what the loss sees, the length, the sampling, the base model, the way AI versions are made).
- What signal could lead rounds if our detectors can't, without training on Pangram's own answers.
- How to make AI versions that keep every fact and still read like what people paste in.
- How to keep facts in 600 to 1,500 words.
- Whether a kind-of-text tag in the prompt would keep the register, and what it would cost in passes.
