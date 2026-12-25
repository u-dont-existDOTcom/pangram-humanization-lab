# The pairs for the first training run: whole posts by people, and their ChatGPT-style rewrites (25 December 2026)

The plan is [TRAINING-PLAN-20261225.md](../TRAINING-PLAN-20261225.md). This page says what is in the pairs and how they were made. The texts themselves are on Joel's laptop, `~/claude-work/hip-test/pairs/`; [the list of addresses](manifest.jsonl.gz) with dates, titles, authors and licences is here, so the set can be collected again.

## The human side

Whole posts of 300 to 900 words, published before 30 November 2022, one line a text with address, date, title, author where given, and licence. Each site's own copyright statement was read first.

| Where | What | Licence |
|---|---|---|
| 29 blogs of the United Kingdom's government, by civil servants under their own names | opinion, advice, explainers, reports | Open Government Licence v3.0 |
| New Zealand's Department of Conservation | travel, walking, wildlife, volunteers' days out | CC BY 4.0 |
| Creative Commons, Open Knowledge Foundation, Open Source Initiative | opinion | CC BY 4.0 |
| Consumer Financial Protection Bureau, National Archives (United States) | advice, history | public domain |
| 18F (United States) | opinion on work and software | CC0 |

Left out, and why: Global Voices (its server refused the laptop's connection after two polite requests), the diplomats' blogs of the Foreign Office (no licence stated), Smithsonian, NIH, USDA, PLOS and State (they refuse automated readers), FTC and the parks service (posts too short or undated).

**Chosen** by `scripts/choose.py`: no doubles, nothing near the four test texts (electricity bills, headphones, Porto, meetings), no notices, adverts, link lists or posts broken up by bullet fragments. The ones that speak to a reader or in the first person come first.

## The AI side

GPT-6 Luna through the OpenAI API, no thinking step, on Joel's own key (16:01 UTC: "can use my openai or claude keys").

Two ways were tried on the same 40 texts:

| Way | At most one difference left | Copied from the human text (middle) | Cost a text |
|---|---|---|---|
| Rewrite in one step | 18 of 40 | 11% | $0.0010 |
| List the claims, then write from the list | 14 of 40 | 35% | $0.0015 |
| **One step, then one repair round** | **37 of 40** | 13% | $0.0017 |

So the one-step way with a repair is used. A bigger model (GPT-6.1 Terra) checked 16 of the repaired ones: 20 differences where the small checker saw 3, nearly all shifts in certainty ("likely" against "possible"). So "no difference" here means nothing big, not nothing at all.

**Why certainty matters:** the model learns each pair backwards, from the AI text to the human one. If the AI side softens "saves money" to "may help save money", the model learns to turn "may" into a promise. The writer is told not to soften, and the check looks for it.

**A pair counts** when at most one small difference is left, the length is within 80 to 125%, at most 30% of the words stand in copied runs of six, and every quotation of six words or more is untouched.

## Result

Finished 16:36 UTC, in 26 minutes. 5,278 texts written, 4,268 good by the check (81%), 311 of those dropped because a quotation was reworded.

- **3,897 pairs to train on, 2.26 million human words** (the published set: 10,581 pairs, 2.05 million). 3,162 of them have no difference left, the rest one small one.
- By kind: opinion 1,726, explainers 784, advice 583, travel 428, reports 376. By licence, the 60 kept apart included: Open Government Licence 2,891, CC BY 691, public domain 266, CC0 109.
- 60 more pairs are kept apart, for reading the finished model on texts it hasn't seen.
- The AI side runs to 93% of the human length in the middle, with 17% in copied runs of six words or more. In the published set those are 89% and 7%.
- Cost by the token counts and list prices: $7.83, trials included. The invoice is what counts.
- Training file: `gpu/train.jsonl`, SHA-256 `979b6fdd98965a2613fe02c19f5c9370478b554ae3f17bf0732895c13a27c500`.

**What differs from the published pairs besides the kinds:** whole texts of 300 to 900 words where theirs stop at 400, empty lines between paragraphs, more words copied, and fewer, longer pairs. So if A passes, it is these pairs as a whole that did it, not the kinds alone.

**Weak spots known now:** much of it is civil servants writing about their work, which is friendlier than officialese but isn't a private person's blog. British spelling dominates. If the model turns American texts British, that is where it comes from.

The training code ran through on a small sibling model on the laptop (0.6B, two steps, both variants, then writing). The rental script ran against a stand-in for Vast in four cases (all fine, training fails, upload fails, no machine answers) and gave the machine back each time. A real rental is still untested.

## Scripts

`collect.py`, `collect2.py`, `collect3.py` (downloading), `choose.py` (choosing), `make_pairs.py`, `repair.py`, `run_pairs.py`, `ai.py` (the AI side, with a spending limit), `build.py` (the training file); `gpu/train.py`, `gpu/write.py`, `gpu/job.sh`, `gpu/rent.py` (training on a rented machine that is given back whatever happens). Keys are read from files at run time; no key or path to one is in here.
