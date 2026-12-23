# Wave 29: Joel's own rewrites on Pangram 4.2, taken apart (23 December 2026)

Joel, 22:22 UTC: "i don't understand why you think a model trained for the job would work if we don't even know what rules work? / why don't you give me the top 10 sections you want me to humanize and then you can extract the rules from the humanizations?"

The texts, predictions, readings and links are in joel-articles: [RESULTS-R2](https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/checks/pangram42-20261223/RESULTS-R2.md), [results-r2-r6.json](https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/checks/pangram42-20261223/results-r2-r6.json). Every text was checked once, so these are leads.

## What it shows

1. **A person passes 4.2 by hand.** Of twelve old rewrites of his, from six guides, eleven read Human. Of the twelve texts he replaced, eleven read AI.
2. **The wording inside the sentences does it.** Four pairs taken apart: his sentences pass in my order (2 of 2) and without his added asides (2 of 2). My sentences fail in his order (2 of 2), with his additions (2 of 2) and with his connecting words (1 of 1).
3. **One phrase can sink a paragraph.** One clause of mine took a paragraph of his from Human to 100% AI. A colon with a list of five nouns took another from all High to 69% AI. Swapping in abstract nouns changed nothing.
4. **Taking one tell out of a model's text seldom helps:** nothing changed in four tries of five. The fifth swapped a packed caveat for two plain sentences and turned the paragraph Human Low.

## What it changes here

- **We have the pairs already:** 174 of his rewrites of 50 words or more beside what they replaced, 100 of them heavily rewritten (every `ANSWERS*.json` in joel-articles).
- **Why 82 ways in one brief failed (0 of 10, [wave 27 C](../emulate-wave27-20261223/RESULTS-C.md)):** many of them are about order, connectors and additions, which don't move 4.2 on a model's sentences. They were never tested one at a time on it.
- **The leads were tried on ten sections they weren't found on: 1 of 10, and that one all Human Low** ([RESULTS-R3](https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/checks/pangram42-20261223/RESULTS-R3.md)). Claude Opus 5.6 wrote them after reading 35 of his pairs. General models are now at 1 of 30 on 4.2. So naming what sinks a paragraph hasn't given a way to write one that passes. More pairs from him wouldn't change that, and he took the ten sections off his list ("i won't waste time on this unless you can't figure it out from what you already have", 22:58 UTC).
- **Next:** no more briefs or rule lists for general models on 4.2. Open for a cheap look: whether Pangram's open model EditLens agrees with these 83 readings, if he accepts its licence.
- **Training:** none started, and he hasn't been asked for it. His question was answered: published work trains a model with the detector's verdict as its reward, so it needs no written rules ([AuthorMist](https://arxiv.org/abs/2503.08716), against other detectors, not Pangram 4.2). That it would work on 4.2 is a guess, and his way comes first because it gives rules we can read.
