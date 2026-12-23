# Wave 21 results, the locked test: version 3 passes 17 of 20 on the first check (23 December 2026)

Twenty subjects, two of each of ten kinds, fixed and pushed with their facts and briefs before any writing. Pangram 4.1, twenty checks of the twenty allowed, one each, no second tries, 118 credits of Joel's plan. All written by ChatGPT, by twenty fresh writers, with every fact in: [read the texts](TEXTS.md). [Plan](PLAN.md), [facts](targets.json), [briefs](prompts.json), [drafts and corrections](drafts.json), [readers](readers.json), [predictions](predictions.json), [results by window](results.json).

"Added" is what the writer put in that the facts don't have; no writer left a fact out or got one wrong. "Stops" is how many sentences stopped the reader.

| Text | Facts | Words | Added | Stops | Result | My call, chance of 100% Human |
|---|---|---|---|---|---|---|
| Results section: temperatures in Seoul's green spaces | 13 | 649 | 0 | 3 | [100% Human](https://www.pangram.com/history/4a049589-c8e9-4199-be4f-8c30560435b9) | Human, 60% |
| Methods section: a low-cost light spectrometer | 12 | 597 | 0 | 3 | [100% Human](https://www.pangram.com/history/a8a626f1-a592-4983-8c0d-b9ae41e5eb66) | Human, 60% |
| Profile: the inventor Jackie Quinn | 13 | 580 | 0 | 3 | [100% Human](https://www.pangram.com/history/c715e692-df77-4738-98ca-15888ab883cd) | Human, 50% |
| Profile: the climate researcher Michael Grose | 12 | 481 | 0 | 2 | [100% Human](https://www.pangram.com/history/a8f2804c-e4d6-4aad-889e-9eeb3d119aa7) | AI, 45% |
| Review: JBL Clip 5 speaker | 17 | 790 | 0 | 2 | [3% AI](https://www.pangram.com/history/60777580-ecc2-4269-8aab-daf4aad6e5b0) | Human, 55% |
| Review: Zefal bicycle light | 18 | 802 | 0 | 2 | [100% Human](https://www.pangram.com/history/a98bdabe-bfb8-4e4f-976f-dd055c874e6c) | Human, 65% |
| Release notes: curl 8.10.1 | 15 | 460 | 0 | 2 | [100% Human](https://www.pangram.com/history/fae8ceb9-731d-40c5-960c-c657185315f8) | AI, 45% |
| Release notes: PostgreSQL 16.3 | 14 | 563 | 0 | 2 | [100% Human](https://www.pangram.com/history/fb36ae3a-b88d-4a88-b1e7-96acd645565c) | Human, 65% |
| Reply to a complaint: an old overpayment | 12 | 444 | 0 | 2 | [100% Human](https://www.pangram.com/history/f24b2b05-fb84-4c94-8c9e-7455be328630) | Human, 60% |
| Reply to a complaint: a flooded garage | 11 | 401 | 1 | 0 | [100% Human](https://www.pangram.com/history/2877cda6-289d-449d-9b27-c4ab2a0949bb) | Human, 60% |
| Minutes: St. Catharines city council | 14 | 526 | 0 | 3 | [100% Human](https://www.pangram.com/history/bf10f868-9624-4d69-a73e-fcb322b613fc) | Human, 70% |
| Minutes: York planning committee | 11 | 323 | 1 | 2 | [100% Human](https://www.pangram.com/history/cfc5a854-c86b-475f-88e3-3a3190dbd305) | Human, 65% |
| Grant summary: rural telehealth in New Zealand | 11 | 395 | 0 | 0 | [100% Human](https://www.pangram.com/history/99cbea24-6d91-4af2-b9e2-6f77866d2dc5) | AI, 35% |
| Grant summary: FoodLoss | 13 | 483 | 0 | 2 | [100% Human](https://www.pangram.com/history/2b0f3d66-1b9b-43c6-85c4-53e2725b37e5) | AI, 45% |
| Lesson for children: tides | 11 | 475 | 1 | 3 | [100% Human](https://www.pangram.com/history/079ab815-615a-4f44-8e04-f84f1d987e89) | Human, 50% |
| Lesson for children: insects | 14 | 656 | 0 | 1 | [100% Human](https://www.pangram.com/history/c5b4091c-6d0c-417a-80d2-2f3d194b75b9) | Human, 55% |
| Product description: Canon PowerShot A510 | 15 | 515 | 0 | 1 | [100% Human](https://www.pangram.com/history/b44341d7-ab33-4a93-a124-38f8b2c32784) | AI, 40% |
| Product description: Trek FX 2 Disc | 14 | 513 | 0 | 2 | [19% AI](https://www.pangram.com/history/a33e7dca-5e5c-4c34-b688-b11fe1cf4519) | AI, 45% |
| FAQ: joining the National Library of Australia | 15 | 699 | 0 | 2 | [12% AI](https://www.pangram.com/history/fd57d180-e4fc-4814-99cb-2ef80859330f) | Human, 60% |
| FAQ: barbecue pits in Singapore | 14 | 585 | 0 | 1 | [100% Human](https://www.pangram.com/history/5e619365-0a3e-416c-8903-2743149842ae) | Human, 55% |

## What this settles

- **By the plan, 15 to 17 means version 3 works for some kinds, not yet for all ten.** 18 was the mark for "it holds".
- **Both texts passed in seven kinds:** study sections, profiles, release notes, replies to complaints, minutes, grant summaries and lessons for children. With wave 20 that's three of three in each.
- **One of two passed in three kinds:** reviews, product descriptions and FAQs. No kind failed both. Reviews and FAQs also passed in wave 20. Product descriptions are the weakest: one of three subjects so far under version 3, and the binoculars of waves 17 and 19 never passed.
- **How often it works:** 17 of 20 is 85%; the true rate could be anywhere from about 62% to 97% (95%). Those twenty were fixed in advance, so this is the number to use, and not the 26 of 30 that adding wave 20 gives.

## The three misses

- **The speaker, 3% AI.** One sentence, the last: "One advantage of the Wonderboom 3 if you're sharing music with others at the beach is that it delivers sound in all directions." The writer tied a benefit of its own to a bare fact.
- **The bicycle, 19% AI.** The description itself reads Human. All of the closing list of figures reads AI: eight figures, each written out as a sentence ("The cranks are 170 mm long."). The camera, which passed, gives most of its figures as a label and a value ("Weight: approximately 180 g"). The printer in wave 20 wrote its figures out too, and most of them read AI.
- **The library FAQ, 12% AI, low confidence.** Three stretches about rules: where an item may be used, and what the two symbols mean. In one of them the coordinator had added two words, "in Australia".

By version 3's step 7 each gets a fresh whole text, with every fact. None is a teaching text yet.

## Changes from the plan

- Two subject chats became four. The first complaint and the first grant didn't open on the laptop (a check for humans, and a refusal), nor did the next two complaints (a page that's gone, another check for humans). All of this was settled before the lock.
- Readers: six chats with three or four texts each, as in wave 20.
- The coordinator changed a few words in thirteen texts: three before the readers, because the facts didn't have it, and eleven changes in ten texts after them, each from the source ([list](readers.json)). No text went back to a writer.
- For the inventor's profile, the grant and one set of minutes, the real pieces are wave 20's: the chat's were interviews, didn't open or repeated one.

## Limits

One detector, one writer model, English, ten kinds, 300 to 800 words. A pass says how the text reads to Pangram, not who wrote it. The coordinator, who chose the wording of the facts, knew the earlier results.

## Predictions

13 of 20 right: I called six AI, and five of those passed. Since wave 7, 76 of 108.
