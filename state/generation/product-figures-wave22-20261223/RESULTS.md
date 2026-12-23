# Wave 22 results: the review and the FAQ now pass; a plain list of figures doesn't rescue product descriptions (23 December 2026)

Pangram 4.1, seven checks of the seven allowed, one each, no second tries, 41 credits of Joel's plan. All written by ChatGPT, by seven fresh writers, with every fact in: [read the texts](TEXTS.md). [Plan](PLAN.md), [facts](targets.json), [briefs](prompts.json), [drafts and corrections](drafts.json), [readers](readers.json), [predictions](predictions.json), [results by window](results.json).

| Text | Facts | Words | Before | Now | My call, chance of 100% Human |
|---|---|---|---|---|---|
| P1, bicycle (Trek FX 2 Disc) | 14 | 513 | 19% AI | [97% AI](https://www.pangram.com/history/833786e8-d32e-44da-baab-ca62af72900c) | Human, 55% |
| P2, printer (DNP DP-DS820DX) | 14 | 466 | 88% AI | [25% AI](https://www.pangram.com/history/c7b52f7c-d459-4e9f-89cb-7114096e0e8e) | Human, 50% |
| P3, binoculars (Nikon 12x25 S) | 14 | 545 | 32%, 22% and 28% AI | [28% AI](https://www.pangram.com/history/1ae9f798-9fa3-4a6d-8297-9d9c2478fe0e) | AI, 35% |
| P4, kitchen scale (Tanita KD-321), new | 13 | 381 | | [100% Human](https://www.pangram.com/history/37e0fc8a-4faa-4b72-801e-e03bc89133f2) | AI, 35% |
| P5, stapler (Rapesco Zero-01L), new | 11 | 353 | | [100% Human](https://www.pangram.com/history/c15a84ff-5022-459d-a46f-cf762cf83021) | AI, 40% |
| R1, speaker review (JBL Clip 5) | 17 | 819 | 3% AI | [100% Human](https://www.pangram.com/history/e4dc5f23-42d7-48f2-a753-cee3d2d4d9f1) | Human, 55% |
| R2, library FAQ | 15 | 697 | 12% AI | [100% Human](https://www.pangram.com/history/5bea5384-cb53-45a5-ae07-40478a052564) | Human, 55% |

## What this settles

- **Question 2: yes, both.** A fresh whole text, with what the reader had asked and the source answered, closed the review and the FAQ. That's version 3's step 7, and it's now worked on both texts it was tried on outside products.
- **Question 1: no.** Two of five products passed. By the plan, "2 or fewer: the figures weren't it", and the list doesn't go into the method.
- **The list wasn't useless, though.** The printer went from 88% to 25% AI, with two real descriptions of its own sort to look at as well. In the printer and the binoculars the list of figures now reads Human, and what still reads AI is in the paragraphs: how the old printers turned the paper, the choice between two models, the shaking image, the hours of battery. In the bicycle nearly everything reads AI, the list included.

## What we don't know

Both new products passed, and all three that had failed before failed again. Two explanations fit, and this wave can't tell them apart:
- the two new ones are simple things with few figures, and each fact turns into something the reader does with it; the other three are technical, and their paragraphs go through named parts;
- the three were in the wave because they had failed, so they may just be the hard ones.

[Wave 23](../technical-products-wave23-20261223/PLAN.md) tests the first on new products.

## The three that failed

By the plan they go to Joel's own article rules. Those are in joel-articles, which this scheduled task can't open, so that step waits for a session that can. They aren't teaching texts yet: that step comes first. No fact is to be cut from them.

## Changes from the plan

- P4 and P5 are the subject chat's second choices. The first scale's page contradicts itself on its smallest step, and the first stapler's page opened through a bot check.
- All five products had wave 21's two bicycle descriptions as their real pieces, so that the form was the only thing that changed. The chat's own were a model-kit listing and a paint-shop listing.
- The binoculars' word range went from 320 to 440 up to 400 to 540, to fit version 3's step 2.
- Two readers, with three and four texts.
- The coordinator took one invented example out of the printer before the readers, and made one small change each in the printer and the binoculars after them. The changed sentence in the binoculars, a few words moved, is one of those that read AI, at low confidence.

## Limits

One detector, one writer model, English, five products. A pass says how the text reads to Pangram, not who wrote it.

## Predictions

3 of 7 right. Since wave 7, 79 of 115. I had the products the wrong way round: I trusted the two that had been nearest and doubted the two new ones for being thin.
