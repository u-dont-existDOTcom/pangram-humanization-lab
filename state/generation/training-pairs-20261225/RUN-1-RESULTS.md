# First training run: the texts ChatGPT thought up still fail; a person's text in ChatGPT's wording passes, with far fewer changed claims (25 December 2026)

[Plan](../TRAINING-PLAN-20261225.md), [pairs](WHOLE-TEXTS.md). Two variants of the 4B on 3,897 pairs, one pass each, 650 steps, on a rented RTX 5090: **A** from the bare model, **B** on top of the published rewriter.

## The test fixed beforehand: not passed

Seed 1 of the free pass, Pangram 4.2.

| Text | A | B |
|---|---|---|
| N1, electricity bill | [100% AI](https://www.pangram.com/history/42856faa-022e-46a9-9a8a-24a63eca9ae3) | not checked |
| N2, headphones | [100% AI](https://www.pangram.com/history/c2282aaf-50b0-422b-8c27-80ce0fc16765) | [100% AI](https://www.pangram.com/history/52b8b79e-cb47-471f-9af8-88ce67d99880) |
| N3, Porto | [100% AI](https://www.pangram.com/history/1926ee00-eddd-4ccc-9dba-6f16c7d5cfd7) | not checked |
| N4, meetings | [100% AI](https://www.pangram.com/history/05ba12ee-4a45-4e3f-a197-f5cc90f23017) | not checked |

The plan said B gets all four if A fails. After A's readings the units went to finding out why instead, and B got one.

## Why: Pangram reacts to who chose the content, more than to the wording

| Text | Who chose the content | Who worded it | Pangram 4.2 |
|---|---|---|---|
| Two posts kept apart from training, as written for the pairs | a person | GPT-6 Luna | [91% AI-Assisted, 0% AI](https://www.pangram.com/history/c4efadf6-ecd8-4bb6-9746-4ce57021eedf); [100% AI-Assisted, 0% AI](https://www.pangram.com/history/80277b96-55bb-4b81-88c2-d58bba3b9100) |
| The same two, rewritten by A | a person | A | [100% Human](https://www.pangram.com/history/ea7fcda7-07b0-4f59-bc66-20cd8eab6d8c); [100% Human, High](https://www.pangram.com/history/b161fb1e-75fc-4d2a-b113-e9101698104e) |
| A person's points in mixed order, Luna decides on order, opening and ending | a person | GPT-6 Luna | [58% Human, 42% AI-Assisted, 0% AI](https://www.pangram.com/history/795d963f-962f-4419-96d0-6f14e4fd0724) |
| The same, rewritten by A | a person | A | [100% Human, High](https://www.pangram.com/history/7e183cb9-11b5-48fc-890d-4e00bb96e613) |
| "Write a blog post about how to lower your electricity bill" | GPT-6 Luna | GPT-6 Luna | [100% AI, High](https://www.pangram.com/history/02244265-f3e2-41c6-b674-0d979ff88b96) |

So the pairs taught what was in them: how to undo AI wording on a person's content. Their AI side was never the kind of text that fails.

**How sure:** one or two texts a row, one reading each. It fits everything before it (texts written from given facts pass, texts ChatGPT thought up fail, and rewording them more doesn't help), but it isn't shown on many texts.

**What it isn't:** how predictable the words are. Under the bare model, texts that read Human have 1.6 to 2.1 of mean surprise a token, texts that read AI 1.5 to 2.6, a person's posts 2.4 and Luna's versions of them 2.5.

## What got better: claims kept

The same small checker on every rewriter, differences counted in both directions.

| | Published rewriter | A | B |
|---|---|---|---|
| Ten posts kept apart from training | 91 | **37** | 70 |
| N1 to N4 | 50 | **12** | 23 |

Copied share and length are the same for all three on the ten posts (0.21 to 0.22 and 1.08). The checker is a small model and misses things: A's Porto text puts the city in the south of Portugal. The ten posts come from the same sites as the training texts, which favours A and B.

**A is the rewriter to keep.** B, which starts from the published one, keeps its habit of changing claims. A's adapter is on Joel's laptop, 16-bit, 528 MB, SHA-256 `2465abf0ee43bc305d261ba7c26cb0cb9997228cdfbe1c7555a9784c9111c137`; converted for llama.cpp it runs there like the published one.

## What follows

1. **A works for texts whose ideas are a person's:** an article drafted with AI from someone's own notes. Next to show: ten of Joel's own sections that 4.2 marks, with the claims compared by a strong reader.
2. **For texts ChatGPT thought up, the pairs need another AI side:** human posts on everyday subjects whose points are the ones ChatGPT would pick too, so that ChatGPT's version reads AI and the person's version reads Human. How to find them without using Pangram: let a model write from the topic alone and keep the posts whose points mostly turn up in its text.
3. A second mode worth having in a product: **the user gives points, not a finished ChatGPT text.** That passes today, in one test.

## Money and mishaps

Vast.ai: $1.04 of the $10 Joel put in at 17:08 UTC, all three rentals together; $8.96 is left and nothing is rented. OpenAI: about $0.02 for the extra texts and claim checks ($7.85 of $8 in all).

Pangram: 60 units, $3.00; 2 units are left on the key.

- One machine never finished loading and was given back after ten minutes.
- One run was lost after ten minutes: the script that watches the job stopped at a cut-off character in the progress bar and gave the machine back, as it does on any error. It now survives that, and it finds a machine again when its address changes, which happened in the next run.
- B's weights were not brought back. The run is seeded and costs about 40 cents to repeat. Its texts are kept.
