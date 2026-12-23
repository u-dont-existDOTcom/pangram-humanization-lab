# Wave 20 results: version 3 passes nine of ten new subjects on the first check (23 December 2026)

Pangram 4.1, ten checks of the ten allowed, one each, no second tries, 59 credits of Joel's plan. All model-written, by ten fresh writers, with every fact in: [read the texts](TEXTS.md). [Plan](PLAN.md), [facts](targets.json), [briefs](prompts.json), [drafts and repairs](drafts.json), [readers](readers.json), [predictions](predictions.json), [results by window](results.json).

| Text | Facts | Words | Result | My call, chance of 100% Human |
|---|---|---|---|---|
| results section of a study | 15 | 613 | [100% Human](https://www.pangram.com/history/c46ea5fa-58c8-4029-a91d-28a35da5119d) | Human, 60% |
| profile of a scientist | 12 | 511 | [100% Human](https://www.pangram.com/history/ef3dc984-2472-490a-848d-c3512e46e552) | AI, 40% |
| review of a kettle | 17 | 794 | [100% Human](https://www.pangram.com/history/dd2ae229-e037-4ff6-a11f-a2247bada06e) | Human, 60% |
| release notes | 15 | 484 | [100% Human](https://www.pangram.com/history/2cef7bdc-f81b-47df-ac0c-dbf1029aa835) | Human, 60% |
| reply to a complaint | 12 | 435 | [100% Human](https://www.pangram.com/history/3afe1cd9-27d2-49e7-a844-461181549c4a) | Human, 60% |
| minutes | 11 | 320 | [100% Human](https://www.pangram.com/history/81345908-5c0a-4b88-9a11-9f504d526899) | Human, 65% |
| grant summary | 13 | 481 | [100% Human](https://www.pangram.com/history/ba0fd9fb-c6c4-4f31-878a-534444acf129) | AI, 35% |
| lesson for children | 14 | 643 | [100% Human](https://www.pangram.com/history/9f237e6e-3df4-4b03-9e1c-1f004479d32c) | AI, 45% |
| product description (a photo printer) | 14 | 516 | [88% AI](https://www.pangram.com/history/cdb990ca-ca55-4cc3-999a-1a82985d77d6) | AI, 45% |
| FAQ | 14 | 672 | [100% Human](https://www.pangram.com/history/55e66998-f2a6-4f59-a307-918359a745bc) | Human, 50% |

## What this settles

- **By the plan, 9 of 10 means a locked test set next, and training goes to Joel.** The locked test is [wave 21](../locked-test-wave21-20261223/PLAN.md).
- **Version 3 did better than version 2 on the same ten kinds,** nine against six. The subjects differ, so it isn't a clean comparison.
- **Nine of ten isn't proof.** The true rate could be anywhere from about 55% to nearly 100% (95%).

## The miss

The printer description read 88% AI, spread over the paragraphs and most of the list of figures. It's the second product description to fail: wave 17's and 19's binoculars never passed. Both are lists of features with a benefit tied to each, and both have figures written out as sentences. Unlike the others, the two real pieces it was shown were launch articles, not descriptions of the same sort. One of its sentences came from a separate repair writer, but that sentence sits in a stretch that is AI all through, so the repair probably isn't the cause.

By version 3's step 7, it gets a fresh whole text in a later wave, with every fact. It isn't a teaching text yet.

## Changes from the plan

- The complaint took three subject chats: one source was behind a check for humans and one didn't load on the laptop. The case used is an Irish hospital's.
- The coordinator changed a few words in five texts: three before the readers, because the source didn't say it (profile, minutes, grant), and two after (lesson, FAQ). A fresh writer added one sentence to the printer.

## Limits

One detector, one writer model, English, ten kinds, 300 to 800 words. A pass says how the text reads to Pangram, not who wrote it. The coordinator, who checked the facts, knew the earlier results.

## Predictions

7 of 10 right: I called the profile, the grant and the lesson AI, and they passed. Since wave 7, 63 of 88.
