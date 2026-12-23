# Wave 13 results: two of four repaired, and real writing of these kinds passes (23 December 2026)

Pangram 4.1, eight checks, one each. [Read the texts](TEXTS.md). [Plan](PLAN.md), [reader and answers](readers.json), [prompts](prompts.json), [results by window](results.json), [controls](controls.json).

| Text | First check | After one repair |
|---|---|---|
| T1 abstract | about 77% | [100% Human](https://www.pangram.com/history/4777eece-5373-4412-ba50-5c11e15b562c) |
| T4 opinion | about 95% | [100% Human, all High](https://www.pangram.com/history/4c3ed4e5-162d-422b-be10-86281e848f67) |
| T6 rule explained | about 75% | [about 76%](https://www.pangram.com/history/7ecff837-ee06-47ad-bf8f-9eb2dc535fcf) |
| T8 recipe | about 40% | [about 47%](https://www.pangram.com/history/842b3d0b-a718-4d8a-ae54-fadd9a46e45e) |

| Real text of the same kind | Pangram |
|---|---|
| The paper's own abstract, 2018 | [100% Human, all High](https://www.pangram.com/history/a76104e3-9c44-4955-867f-a4349fe8c449) |
| The government's page on hedges, 2017 | [100% Human](https://www.pangram.com/history/ab905d57-d874-4952-9a7e-e91fe8206a8d) |
| The recipe as published | [100% Human, all High](https://www.pangram.com/history/9101db52-c13b-4694-93f0-94a615328741) |

G4, `git diff` told on one example that was really run: [about 80% Human](https://www.pangram.com/history/26300036-e952-4415-8845-e8daaba852d5). The best so far. Only the opening read AI: two files listed before anything happens.

## What this settles

- **The abstract needed its cases.** "Eight sold cups and four gave them away" became which café did what, and what a coffee cost each way.
- **The opinion needed nothing added.** The reader had no question about its last sentence, which summed up two things already said. Cutting it was the whole repair. So where a stretch reads AI and leaves the reader nothing to ask, cut it if nothing is lost.
- **The recipe and the rule got longer and no better.** Side by side with the real ones, the difference is form. The real recipe is a list and short orders; ours was a recipe turned into paragraphs.
- **None of these kinds is out of reach.** All three real texts pass.

## Predictions

3 of 5 right, and the three controls as expected.
