# Training pairs for our own rewriter: collecting (25 December 2026)

**A reserve for round two, not the first run (18:20 UTC).** The first run uses [the 3,897 whole texts](WHOLE-TEXTS.md) by [the training plan](../TRAINING-PLAN-20261225.md), from another of Joel's chats. This set holds what that one is short of: short, chatty advice by private people. `heldout.jsonl` stays untouched as a final test. **The price below isn't being asked of Joel any more.**

Joel, about 14:53 UTC, 25 December: "Yes lift the rule". Everything here was free: nothing trained, nothing paid.

## Why
The published rewriter fails on advice, travel and opinion ([versions 15 and 17](../checker-20261224/RESULTS.md)). 126 of its 10,581 example pairs talk to a reader. So the human side here is that kind of text.

## The human side so far

| Source | What | Kept |
|---|---|---|
| Stack Exchange, 26 subjects (travel, cooking, home repair, money, work, pets, parenting, writing and so on), from [HuggingFaceH4/stack-exchange-preferences](https://huggingface.co/datasets/HuggingFaceH4/stack-exchange-preferences) | whole answers by one author, 150 to 700 words | 15,063 different answers by at most 7,247 authors; about 4 in 5 talk to the reader |
| [Creative Commons web pages in the Common Pile](https://huggingface.co/datasets/common-pile/cccc_filtered), mostly blogs | runs of prose, 150 to 700 words, at most 20 a site, all 53 files read | 6,106, of which 2,115 stay after narrowing |

- **Before ChatGPT.** Stack Exchange: question before June 2022, and an answer number below the first question of November 2022. Web pages: captured before November 2022. Later edits to a Stack Exchange answer can't be seen in that source.
- **Licence.** Stack Exchange is CC BY-SA: each answer is kept with its address and author. The web pages were selected by others for CC BY, CC BY-SA or CC0, checked by hand by site for the biggest sites; they warn that some labels may be wrong. What ShareAlike asks of a model trained on such text isn't settled law. Joel should know that before a product is sold on it.
- **After narrowing** (`narrow.py`): 13,343 texts to train on, 3.49 million words (advice 10,878, advice from blogs 1,412, opinion 600, travel 453), and **738 held back for the final test, by authors and sites that are in no training text** (`heldout.jsonl`). Taken out: 3,055 answers that lean on another answer or a picture, 3,991 web texts that are papers, wikis, manuals, agencies or not personal.
- **Still weak:** the blog texts. In a sample of ten, several were adverts, archives or half quotations. They need one more look before use. Travel (453) and opinion (600) are thin beside advice.

The texts are on Joel's laptop, `/home/joel/claude-work/training-pairs/` (`human-se.jsonl`, SHA-256 `c1b13ed2a12be3223ec2b41d5545c40f295494446a12ae646805f47bd2d46f15`; `human-cccc.jsonl`; `human-kept.jsonl`, `89fdf0bdbf94aeb9b6d90369cbb114a944f32bd98901f47bbc2e7a7220378457`; `heldout.jsonl`, `3c726ba1f865e25f3d2aafac6aca995fc1af962cff84da31c6e3861d88411963`). Scripts, in the same folder there: `se2.py`, `collect.py`.

## The AI side: the laptop's model is too weak
Tried with Qwen3.5-9B on the laptop, on a few answers, read by Claude. Not a measurement.

| Way | Texts | What happened |
|---|---|---|
| Rewrite in one step (`pilot.py`) | 3 | Close to the person's own wording, and all three end on an added closing sentence |
| List the facts, then write from the list only (`pilot2.py`) | 2 | Wording is new (5% and 2% copied), but both pad: one is 683 words for 297 and repeats its list, the other adds claims |

This matters because the rewriter learns the pair backwards, from the AI text to the human one. If the AI text holds claims the human text lacks, it learns to **drop claims**. If the two are nearly alike, it learns to change little.

**So the laptop's model can't write the AI side.** The first run then found, with a stronger model on 40 texts, that one step and one repair keeps claims better than facts first (37 against 14 of 40), so that is the way to use for this set too. A pair counts only if every claim is in both texts, nothing is added, and the lengths are within 20% of each other.

## If this set is used
A 27B run on about 10,000 such pairs was estimated here at $24 by the token ([Together AI](https://www.together.ai/pricing), $1.05 a million, 25 December). The training plan's rented machine is estimated at $10 to $30. Neither is asked for now: the 4B run decides first.

## Next
Free, and only if the first run shows the pairs were the reason: clean the blog texts, and find more travel and opinion.
