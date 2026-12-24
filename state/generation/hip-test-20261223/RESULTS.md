# A small trained rewriter passes Pangram 4.2, and why it drifts (24 December 2026)

[Plan and predictions](PLAN.md), [readings](results.json), texts in `batch-r1.json` (1.0), `batch-r2t06.json` (0.6), `batch-r3.json` (0.8 and spelled out), `batch-r4.json` (sentence by sentence). Joel, 00:28 UTC: "instead of just trying to get lucky and then fix it afterwards what about diagnosing the issue ... what does the model need?"

**The published 4B rewriter (HIP), untouched and in one pass on Joel's laptop, turns text that reads 100% AI on 4.2 into text that reads Human: 10 of 10 at its authors' setting.** Prompting general models had given 1 of 30. This is a test only; nothing was trained and none of these texts goes into an article.

## Randomness against meaning

One sample of each section at each setting, none chosen. "Claims changed" is Claude's own count over about 60 claims: turned round, invented, or lost. Nobody has checked it blind.

| Temperature | Human | High in every window | Claims changed |
|---|---|---|---|
| 1.0 (the authors') | 10 of 10 | 8 of 10 | about 18 |
| 0.8 | 10 of 10 | 5 of 10 | about 9 |
| 0.6 | 9 of 10 | 4 of 10 | about 3 |

| Section | 1.0 | 0.8 | 0.6 |
|---|---|---|---|
| T17 | [Human](https://www.pangram.com/history/afc4de3b-fccd-4d1d-bf55-3ecb0ebda772): H 67, M 9 | [Human](https://www.pangram.com/history/9923e47c-a14a-475c-bb28-197d203767d5): H 71 | [Human](https://www.pangram.com/history/604d095c-8800-4186-b93c-dd3717eeb4a8): H 61 |
| T18 | [Human](https://www.pangram.com/history/97037d62-efb2-403f-a028-631958e8d300): H 146 | [Human](https://www.pangram.com/history/2e03882a-4fa7-4107-a722-bbe2a1ed5f84): H 78, M 57 | [100% AI](https://www.pangram.com/history/f8f67bce-a910-4465-92b5-27935aa05ed7): AI L 137 |
| T19 | [Human](https://www.pangram.com/history/987951f8-8947-4e57-af62-7f7b757fc1f9): H 133 | [Human](https://www.pangram.com/history/efc402f0-66f6-45b3-8e00-3cd615cc629c): H 113, M 10 | [Human](https://www.pangram.com/history/d210e179-3b5b-422e-a777-b7f47ab5b2ad): M 23, L 96 |
| T20 | [Human](https://www.pangram.com/history/f28ee238-9ce0-4e07-bf09-52fd7d0ffe8f): H 182 | [Human](https://www.pangram.com/history/43004a6e-05e7-47b8-afe9-bc387bf8d786): H 123, M 26, L 10 | [Human](https://www.pangram.com/history/47f711cb-fb6d-43f5-8eff-c6fd04bfec30): M 45, L 112 |
| T21 | [Human](https://www.pangram.com/history/c4d20e8e-0f27-4be9-b8fd-a34692a7980e): H 143 | [Human](https://www.pangram.com/history/eb41cc81-c3c1-4abc-a66f-0f54b1ba7267): H 138 | [Human](https://www.pangram.com/history/7cb03e2b-1ae6-4e9b-91bc-4c073e2a9dcf): H 159 |
| T22 | [Human](https://www.pangram.com/history/420482e6-7d63-4d11-94a6-155dae95059f): H 84 | [Human](https://www.pangram.com/history/b3bdd917-f54f-42c5-ad5e-58c2c4120a14): H 29, M 5, L 33 | [Human](https://www.pangram.com/history/dac2a621-547c-4bfc-8b36-148ae6ddebad): M 19, L 55 |
| T23 | [Human](https://www.pangram.com/history/42c84d9a-ceef-4a32-8356-8358fef3ff4f): H 136 | [Human](https://www.pangram.com/history/22854d60-47a8-4043-bcd5-1a3a2507fd62): H 157, M 13 | [Human](https://www.pangram.com/history/4b526d5f-14b6-45d4-8560-fafc5cae668f): H 82, L 61 |
| T24 | [Human](https://www.pangram.com/history/1ed4ef04-9779-41e5-b619-f99dcc803a4e): H 118 | [Human](https://www.pangram.com/history/a70eddfd-3b6b-41f4-ba7e-35b4807048de): H 102 | [Human](https://www.pangram.com/history/31810575-93b5-40fa-93c3-9035a8d8d22d): H 112 |
| T25 | [Human](https://www.pangram.com/history/f782b852-705d-4ea1-a62a-0888def36e56): H 61, M 18 | [Human](https://www.pangram.com/history/3853fd92-0444-448e-bc5f-07d513e5ec89): H 99 | [Human](https://www.pangram.com/history/0ec910b5-a3e0-4bc9-a3b2-bf65febcd249): M 50, L 42 |
| T26 | [Human](https://www.pangram.com/history/f5d467d5-8dea-4eb7-a214-4aaff81e7ac5): H 131 | [Human](https://www.pangram.com/history/f29d433e-b931-4283-bae4-b8cecfe95164): H 147 | [Human](https://www.pangram.com/history/f712110f-56e4-4fad-893b-3790458290ea): H 114 |

## Control added on 24 December: the apostrophes

Eight of the ten sources have curly apostrophes and this model always types straight ones, which nobody had controlled for. Tested at 02:55 to 03:00 UTC ([texts and predictions](../checker-20261224/PLAN.md), [results](../checker-20261224/RESULTS.md)):

- **The sources with nothing changed but straight quotes:** T17, T24 and T25 read Human. T18, T19 and T23 stay 100% AI, T20 83%, T21 45%. T22 has no apostrophes and T26 always had straight ones; both are 100% AI.
- **Three of the 1.0 rewrites with curly quotes put in** (T19, T20, T23): still Human, High in all but 11 words.

So the 10 of 10 stands for the seven sections that are AI either way. T17, T24 and T25 prove nothing.

## What the drift is

1. **Mostly the dice.** At 1.0 the model often takes an unlikely word, and the next words follow from it. "Somebody who'd never practiced it" became "An entity that had never practiced the love".
2. **The rest is reading.** At 0.6, two of the three changed claims are in the potassium section, in the sentence that packs three comparisons ("higher than the Adequate Intake above but still far less than Stone Age diets had, and US food labels still use it"). A 4B model loses track of what is compared with what.
3. **Not the examples' accuracy.** Of the 10,581 training pairs, 10,472 score 9 or 10 out of 10 for same meaning. But they are news, Wikipedia, abstracts, books and summaries. None of the sources is advice talking to a reader, which is what Joel writes.
4. **Length is untested here.** The human side of the pairs is 181 words at the median. Joel found Phrasly drifting past 200 to 300 words and inventing things after that (00:18 UTC).

## Two ways to stop it, tried once

- **Claude spells the text out first** (short sentences, every "it" named), then 0.6: [Human](https://www.pangram.com/history/b742c7ee-181d-4c53-a281-3e5923f4b92d), [71% AI](https://www.pangram.com/history/a8800d61-7f9c-48eb-90f5-b1b595311834), [Human](https://www.pangram.com/history/03a614f7-ee9b-41f2-8355-bcac66291d3a). Choppy, and one invented figure ("only by 200 mg"). Dropped.
- **One sentence at a time.** The small model offers a few versions of the next sentence, a smarter model takes one that keeps the claims, and the small model goes on from there. On the two sections that had drifted most: forgiveness [Human](https://www.pangram.com/history/b9d24533-7d1e-4600-b778-bf0ce9617fd8), High 136 and Medium 10; potassium [Human](https://www.pangram.com/history/82724853-5569-4226-bb33-696a58977f47), all Low. **No claim changed in either**, by Claude's reading, and every word is the small model's. Two to five versions a sentence were enough.

## Ideas, in the order worth trying

1. **Automate the sentence-by-sentence way** on all ten sections. The judge should be an open model, not Claude: then the picks could be used for training later without breaking Anthropic's terms. No training, runs on the laptop.
2. **Steer a bigger model with the small one** ([proxy-tuning](https://arxiv.org/abs/2401.08565)): take the difference between the small model before and after its training, and add it to a bigger Qwen's choices at every word. The bigger one brings the reading, the small one the human habits. No training; needs a rented GPU.
3. **The same rewriter in a bigger size** (14B is released). The paper found bigger ones only slightly better at keeping meaning, so it's a check beside idea 2, not a plan.
4. **Our own model, when Joel's rule allows it:** examples of writing that talks to a reader, and a second round that shows it pairs of its own versions, one faithful and one drifted. Idea 1 makes those pairs as it goes.

## Limits

Ten sections, one sample a setting, one reading each. The base ran at 8 bits. The meaning count is one reader's and that reader knew the settings. Sentence by sentence was tried on two sections only. The adapters' authors ask that they not be used to get round authorship checks in the real world.

## Predictions

At 1.0 I expected 4 of 10 Human and got 10. At 0.6, 5 and got 9. At 0.8, 9 and got 10. Spelled out, 2 of 3 and got 2. Sentence by sentence, both, and got both.
