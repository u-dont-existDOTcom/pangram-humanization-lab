# First training run: whole ChatGPT texts still fail; a person's text in ChatGPT's wording passes (25 December 2026)

**Corrected 25 December, 20:40 UTC.** The explanation below, that Pangram reacts to who chose the content, is withdrawn, and so is the idea of a product that asks the user for points. Commercial tools pass 4.2 on such texts with nothing added ([wave 27](../emulate-wave27-20261223/RESULTS-AB.md)), and variant A did it on a short passage the same evening ([plain wording](../plain-wording-20261225/RESULTS.md)). By Joel's rules every fact stays, passing never needs anything added, and a failure is put down to what the writing does.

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

## What was checked to find out why (the first reading of it, "Pangram reacts to who chose the content", is withdrawn)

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

## What got better on posts like the training ones: claims kept

The same small checker on every rewriter, differences counted in both directions.

| | Published rewriter | A | B |
|---|---|---|---|
| Ten posts kept apart from training | 91 | **37** | 70 |
| N1 to N4 | 50 | **12** | 23 |

Copied share and length are the same for all three on the ten posts (0.21 to 0.22 and 1.08). The checker is a small model and misses things: A's Porto text puts the city in the south of Portugal. The ten posts come from the same sites as the training texts, which favours A and B, and the next section shows by how much.

**A is the rewriter to keep.** B, which starts from the published one, keeps its habit of changing claims. A's adapter is on Joel's laptop, 16-bit, 528 MB, SHA-256 `2465abf0ee43bc305d261ba7c26cb0cb9997228cdfbe1c7555a9784c9111c137`; converted for llama.cpp it runs there like the published one.

## On Joel's own sections the gain mostly disappears (19:10 to 19:25 UTC)

The ten sections of [23 December](../hip-test-20261223/RESULTS.md), whole section at a time, on the laptop, seed 1, nothing chosen ([texts](ten-sections/a.json), [the published rewriter's](ten-sections/published.json), [counts](ten-sections/claims.json)). Differences counted by the same small checker:

| Temperature | Published rewriter | A |
|---|---|---|
| 1.0 | 56 | 39 |
| 0.8 | 26 | 34 |
| 0.6 | 21 | 18 |

Claude's reading agrees: at 1.0, A garbles the forgiveness and promise sections and again turns "somebody who'd never practiced it" into "an entity". The potassium section comes out right, which the published one got wrong. None of A's versions was checked on Pangram: the key has 2 units left.

So the 37 against 91 above holds for posts like those A was trained on, and not for Joel's prose, which talks to a reader about inner life. The pairs hold little of that: 1,114 of the first 7,373 collected posts speak to a reader much, and nearly all are by public bodies.

For his articles the way that works today is still [the sentence checker](../checker-20261224/RESULTS.md): 10 of 10 Human, no claim changed by both readers.

## What follows

1. **The next pairs need two kinds the first ones lacked:**
   - **People advising or telling a reader something personal.** The other chat's Stack Exchange answers (10,878, [pull request 256](https://github.com/u-dont-existDOTcom/pangram-humanization-lab/pull/256)) are that. Their licence is CC BY-SA, so a rewriter to be sold needs a decision on it first; a test doesn't.
   - **Everyday subjects whose points ChatGPT would pick too,** so that its version reads AI and the person's reads Human. Found without Pangram: a model writes from the topic alone, and the posts are kept whose points mostly turn up in its text.
2. **Then the same run again,** about $1, with the same tests: N1 to N4, the ten posts kept apart, Joel's ten sections.

Needed from Joel: Pangram credit, and his yes to about $10 more on the OpenAI key.

## Money and mishaps

Vast.ai: $1.04 of the $10 Joel put in at 17:08 UTC, all three rentals together; $8.96 is left and nothing is rented. OpenAI: about $0.02 for the extra texts and claim checks ($7.85 of $8 in all).

Pangram: 60 units, $3.00; 2 units are left on the key.

- One machine never finished loading and was given back after ten minutes.
- One run was lost after ten minutes: the script that watches the job stopped at a cut-off character in the progress bar and gave the machine back, as it does on any error. It now survives that, and it finds a machine again when its address changes, which happened in the next run.
- B's weights were not brought back. The run is seeded and costs about 40 cents to repeat. Its texts are kept.
