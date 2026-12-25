# Training pairs for our own rewriter: collecting (25 December 2026)

Joel, about 14:53 UTC: "Yes lift the rule", to: "Do you want to lift the rule, so we start collecting the training examples now and spend nothing until you approve a price?" This ends the rule of 23 December. **Collecting is free and running. Nothing is trained, and no paid service is used before he approves a price.**

## Why
The published rewriter fails on advice, travel and opinion ([versions 15 and 17](../checker-20261224/RESULTS.md)). 126 of its 10,581 example pairs talk to a reader. So the human side here is that kind of text.

## The human side so far

| Source | What | Kept |
|---|---|---|
| Stack Exchange, 26 subjects (travel, cooking, home repair, money, work, pets, parenting, writing and so on), from [HuggingFaceH4/stack-exchange-preferences](https://huggingface.co/datasets/HuggingFaceH4/stack-exchange-preferences) | whole answers by one author, 150 to 700 words | 15,063 different answers by at most 7,247 authors; about 4 in 5 talk to the reader |
| [Creative Commons web pages in the Common Pile](https://huggingface.co/datasets/common-pile/cccc_filtered), mostly blogs | runs of prose, 150 to 700 words, at most 20 a site | 5,829 with 32 of 53 files read; **too loose, to be narrowed** |

- **Before ChatGPT.** Stack Exchange: question before June 2022, and an answer number below the first question of November 2022. Web pages: captured before November 2022. Later edits to a Stack Exchange answer can't be seen in that source.
- **Licence.** Stack Exchange is CC BY-SA: each answer is kept with its address and author. The web pages were selected by others for CC BY, CC BY-SA or CC0, checked by hand by site for the biggest sites; they warn that some labels may be wrong. What ShareAlike asks of a model trained on such text isn't settled law. Joel should know that before a product is sold on it.
- The web set still has game wikis, papers, statistics pages and advertising in it. "Travel" there is mostly not travel. It needs a second pass and is meant for blogs and opinion only.

The texts are on Joel's laptop, `/home/joel/claude-work/training-pairs/` (`human-se.jsonl`, SHA-256 `c1b13ed2a12be3223ec2b41d5545c40f295494446a12ae646805f47bd2d46f15`; `human-cccc.jsonl`). Scripts, in the same folder there: `se2.py`, `collect.py`.

## The AI side: the laptop's model is too weak
Tried with Qwen3.5-9B on the laptop, on a few answers, read by Claude. Not a measurement.

| Way | Texts | What happened |
|---|---|---|
| Rewrite in one step (`pilot.py`) | 3 | Close to the person's own wording, and all three end on an added closing sentence |
| List the facts, then write from the list only (`pilot2.py`) | 2 | Wording is new (5% and 2% copied), but both pad: one is 683 words for 297 and repeats its list, the other adds claims |

This matters because the rewriter learns the pair backwards, from the AI text to the human one. If the AI text holds claims the human text lacks, it learns to **drop claims**. If the two are nearly alike, it learns to change little.

**So the AI side needs a bigger open model, which this laptop can't run.** Two steps, facts first. A pair counts only if every claim is in both texts, nothing is added, and the lengths are within 20% of each other.

## Next
1. Finish and narrow the web set (free).
2. Take out answers that lean on the question or on other answers (free).
3. Give Joel one price for: 10,000 AI texts by a bigger open model, the claim check, and the first training run. Prices are to be read from the provider's own page first.
4. After his yes: 50 pairs, read by hand, before the other 9,950.
5. Keep 50 texts apart now, by authors and sites that are in no pair, for the final test.
