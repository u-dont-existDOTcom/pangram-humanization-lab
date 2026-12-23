# Wave 7 results: real manuals read Human, and ours can too (23 December 2026)

Pangram 4.1, 11 checks, one per exact text, no repeats. Twelve separate fresh ChatGPT temporary chats did the rest (two chose sources, six wrote, three read, one compared), all with memory, plugins and custom instructions off. Claude coordinated, checked the facts and ran Pangram. Everything the chats wrote is model-written. [Plan](PLAN.md), frozen before each stage.

## Answers

1. **Pangram has no trouble with manuals.** Five of five real ones, published 1998 to 2020, read 100% Human, High on every sentence. Two of them cover the same facts as manuals of ours that read 0% Human. Our manuals failed on the writing.
2. **A model-written physical how-to can pass on its first check.** The kettle section read 100% Human both ways.
3. **Command manuals were the ones still stuck, and `uniq` now passes.** With the same facts that read 0% Human in wave 6, it read 100% Human once the writer was told to describe what the program does and was shown real manuals. `git diff` went from 0% to about 34% to about 45% Human and hasn't passed.

## Real manuals

| | Text | Pangram |
|---|---|---|
| C1 | GNU `uniq` section, 2020 | [100% Human, all High](https://www.pangram.com/history/4756f277-591f-4511-9623-5e7cb34237ee) |
| C2 | GNU `wc` section, 2020 | [100% Human, all High](https://www.pangram.com/history/f50aa4a0-8940-4c8b-9f68-ac007af5dc30) |
| C3 | Library of Congress on scanning photos, 2014 | [100% Human, all High](https://www.pangram.com/history/2ae43aaa-31a7-4ade-8d35-81d2020bd047) |
| C4 | FAA on preparing wood for bonding, 1998 | [100% Human, High but for list letters](https://www.pangram.com/history/f08a98f7-0f68-43b7-999f-61dbb19e1047) |
| C5 | Minerals Management Service mail room, 2008 | [100% Human, High but for list letters and numbers](https://www.pangram.com/history/fe453cef-7f11-46df-ad9b-da15c52040e1) |

C4 is the selecting chat's named backup: the Forest Service site refused its first choice. C1 and C2 were checked through the API, whose links may open only from the API's own account.

## Our manuals

| Same facts, different brief | Joel's two corrections only | plus two real manuals | plus "describe what the program does" |
|---|---|---|---|
| `git diff` | [0% Human](https://www.pangram.com/history/b1c60e2b-d522-4633-a25b-5bd41d220fb4) | [about 34%](https://www.pangram.com/history/ad467583-fe06-4b6a-a3a7-c2c8a79460e6) | [about 45%](https://www.pangram.com/history/ee89d7f2-e740-4481-a94e-eaef2b060e47) |
| Kettle | [100% Human](https://www.pangram.com/history/b7a8ff21-c6a1-47eb-982f-46cb49903b5f) | [100% Human](https://www.pangram.com/history/b789be44-f029-44fa-85bb-78104b24c24a) | not needed |
| `uniq` | 0% Human (wave 6, MT) | not run | [100% Human](https://www.pangram.com/history/220c0722-9a4f-4f70-aad6-470b891c14cd) |

Every one of these is a first check of a new text by a new writer. The percentages are 100 minus Pangram's AI likelihood. Texts: [drafts](drafts.json). Readers' findings and the three small repairs: [readers](readers.json), [drafts](drafts.json).

The `uniq` pass is Human throughout, with High and Medium windows and two Low ones. In both kettle texts the last sentence is Low. In `git diff` the opening and the two entries for staged changes read Human, Low to Medium. The rest reads AI, most of it Low or Medium. The one High window holds the sentences that generalise over the commands, such as "Git accepts -- followed by the path in any of the three comparisons".

## What not to conclude

- `uniq` is one text. Its brief changed two things at once from MT's (real examples and the instruction), and its writer was new. `git diff` had both too and didn't pass.
- Part of `uniq`'s pass could be familiarity: three seven-word runs in it also occur in the real GNU section, which its writer wasn't shown but may know. MT has none.
- Writing around the reader's goal isn't a fault in itself. The kettle, Apple Preview and Firefox texts all do it. The difference is only shown for command references: [side by side](SIDE-BY-SIDE.md).
- The samples are small and hand-picked.

## Where manuals stand

Fourteen model-written manuals measured since 22 December: 4 Human, 1 Mostly Human, 3 mixed, 6 AI. By kind, which nobody planned as a comparison:

| Kind | Results, % Human |
|---|---|
| How-to from a real published source | Firefox 98, Preview 100, photo scanning 69, kettle 100 and 100 |
| Invented object or workplace | card stand 0, timetable holder 0, key desk 0 |
| Command-line tool | `wc` 0, `uniq` guide 0, `git diff` 0, 34 and 45, `uniq` reference 100 |

All three invented ones failed and none of the real how-tos did worse than 69. The invented facts may be part of why those failed. That is a guess to test, not a finding.

## Predictions

7 of 11 right. All five real manuals and A1 were called right, and `uniq`. The misses: both kettle texts were called AI, and `git diff` A2 and A3 were called Human. Physical how-tos do better than I expected, `git diff` worse.

## Next

1. Three new command tools, facts fixed first by a chat that knows none of this, written with the stage C brief. This says whether `uniq` was luck. 3 checks.
2. One real desk procedure in place of the invented key desk, written with the current brief. This tests the guess about invented facts. 1 check.
3. `git diff` waits for 1. If the new tools pass and it still doesn't, its paragraph on staged and unstaged changes goes to Joel to correct.

Wave 6's stuck check is closed: [why](../manual-fiction-wave6-20261222/MR-RECONCILED-20261223.md). Both API keys are out of credits (HTTP 402 on 23 December, 00:46 UTC); checks go through the web app in Joel's Brave.
