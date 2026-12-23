# Wave 10 results: it's the invented facts, not how they were noted (23 December 2026)

**Corrected later on 23 December:** point 3 below went too far. The two invented sheets never had version 2's brief, room for their facts or a repair, so they stay open: [list](../full-facts-hedges-20261223/RESULTS.md).

Pangram 4.1, four checks, one each. All texts are model-written: [read them](TEXTS.md). [Plan](PLAN.md), [notes in both styles](targets.json), [readers](readers.json), [results by window](results.json).

| | Plain notes | Packed notes |
|---|---|---|
| **Real facts** | receiving goods, wave 8: [100% Human](https://www.pangram.com/history/6a803074-a4ae-4e2f-a7c3-cb7ce43d7bc9) | P3: [100% Human, all High](https://www.pangram.com/history/91ddc756-5b0c-42f8-b180-b82a98a743f0) |
| **Invented facts, key desk** | P1: [0%, AI High throughout](https://www.pangram.com/history/5cc64972-d3ca-49f5-93c7-a6226bbd91f0) | wave 9: [0%, AI High throughout](https://www.pangram.com/history/532aa716-1356-4a6a-a261-bb19847c77b7) |
| **Invented facts, timetable holder** | P2: [0%, AI High throughout](https://www.pangram.com/history/12a2b25a-02d0-4ecc-8c5f-305a60c06801) | wave 9: [0%, AI High throughout](https://www.pangram.com/history/4dd0da31-c8f5-449c-bcb7-375e79cdd774) |

G2, `git diff` with its weak stretches rewritten: [about 52% Human](https://www.pangram.com/history/6696813b-31cc-428f-8a94-e64692a4a3f6), up from about 45%. Third text on these facts, not passed.

## What this settles

1. **The style of the notes doesn't matter.** Real facts pass from plain or packed notes. The two invented sheets fail from both.
2. **What fails is what the two sheets say.** Same brief, same kind of writer, same length, same reader. Wave 9 showed it isn't the names either.
3. **Texts from invented fact sheets can't tell us whether the writing method works.** Six texts on these two sheets, each by another writer, have read 0%. Texts written on real facts by the same method pass. Practice pieces and test sets need real, checked sources from here on. Earlier failures on made-up news and notices (Old Mill Bridge, Darnham, the council forms) belong with these, not with the method.

It doesn't show what in the sheets does it. A made-up sheet can pass: two invented news items did on 21 December. The next wave checks two real sheets on the same two subjects, so that the subject itself is ruled out.

## `git diff`

The repair that fixed `xargs` moved it a little. The parts about `-- path` and `--stat` now read AI High. Those entries grew the most, and they still close with "Git accepts this option with any of the three comparisons", a sentence about the options as a group. The next try is a fresh text from the fuller notes, not another patch.

The reader caught a mistake in the coordinator's own notes before the check: `git diff -- path` does print something when a tracked file was deleted.

## Predictions

3 of 4 right (`git diff` was called Human). Since wave 7, 16 of 24.
