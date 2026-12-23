# Wave 8 results: `uniq` wasn't luck, and a real desk procedure passes (23 December 2026)

Pangram 4.1, four checks, one for each text, no second tries. Eight fresh ChatGPT temporary chats did the rest (two chose the subjects, four wrote, two read), with memory, plugins and custom instructions off. Claude checked the facts and ran Pangram. All four texts are model-written: [read them](TEXTS.md). [Plan](PLAN.md), frozen before any draft.

## Answers

1. **The brief that got `uniq` through works on other commands, not on all of them.** `cut` and `grep` read 100% Human, High throughout. `xargs` read about 67% Human.
2. **A desk procedure passes when its facts are real.** The receiving procedure read 100% Human with nothing in its brief but Joel's two corrections. The key desk procedure in wave 6, about an invented workplace, read 0%.

| Text | Brief | Pangram, first check |
|---|---|---|
| D1 `cut` | two corrections, two real manuals, "describe what the program does" | [100% Human, all High](https://www.pangram.com/history/9bb4586d-6900-40e6-898e-dbf4101e183d) |
| D2 `grep`, context lines | same | [100% Human, all High](https://www.pangram.com/history/bcb5d0d7-9729-444b-8624-0ff8cbee35c3) |
| D3 `xargs` | same | [about 67% Human](https://www.pangram.com/history/021fe382-a44a-4e4b-8a20-e76455bcfa51) |
| K1 receiving goods, University of Arizona | two corrections only | [100% Human, High but for one four-word sentence at Medium](https://www.pangram.com/history/6a803074-a4ae-4e2f-a7c3-cb7ce43d7bc9) |

The percentages are 100 minus Pangram's AI likelihood. The one change made before checking: two sentences cut from `cut`, repeats that its reader found a drag ([drafts](drafts.json), [readers](readers.json), [results by window](results.json)).

## What separates `xargs` from the two that passed

The plan asked for this if only some passed.

- **What reads AI in it:** five windows, all Low, 122 of 359 words. They are the paragraph on how input is split, and the sentences on how one option acts on another: "stops if the limit would be exceeded with -x in effect", "honors only the last one given and issues a warning", "This option turns on -x, so xargs stops if the size limit would be exceeded", "It overrides an earlier -n or -I, with a warning". The lines that say what an option does, and the example, read Human.
- **What `cut` and `grep` do there:** where another option matters, they give the case and the result ("unless -s is given", "With -o, grep prints no context lines"). `xargs` names the mechanism and leaves the reader to work out the case.
- **The cold reader had stopped at the same places.** Before any check it quoted a sentence from every one of the five AI windows, and from three of the eight Human ones.

This is a lead from one text. The three options of `xargs` really do cancel each other, so its subject is harder too. The reader also stopped at places in `cut` and `grep`, and those read Human High.

**Familiarity isn't what passes.** `cut` and `grep` share no seven-word run with their real manuals. `xargs`, the one that didn't pass, shares six.

## Where manuals stand

Eighteen model-written manuals measured since 22 December: 7 Human, 1 Mostly Human, 4 mixed, 6 AI.

| Kind | Results, % Human |
|---|---|
| How-to or desk procedure from a real published source | Firefox 98, Preview 100, photo scanning 69, kettle 100 and 100, receiving 100 |
| Invented object or workplace | card stand 0, timetable holder 0, key desk 0 |
| Command, written before the current brief | `wc` 0, `uniq` 0, `git diff` 0 and 34 |
| Command, current brief | `uniq` 100, `cut` 100, `grep` 100, `xargs` 67, `git diff` 45 |

The split between real and invented now holds nine times out of nine. It still isn't a test of invention itself, because the subjects and writers differ too.

## Predictions

1 of 4 right. `cut` was called Human. The misses: `grep` and the desk procedure were called AI, `xargs` was called Human. With wave 7, 8 of 15. The calls for `grep` and the desk procedure leaned on even, complete sentences and repeated lines as signs of AI, and both read Human High. Those signs count for less in a manual than they were given.

## Next

1. **`xargs` again, changing only the five stretches that read AI.** Each gives the case and the result in place of the mechanism; the reader's questions decide the wording. If it passes, `git diff` gets the same treatment. Up to 2 checks.
2. **The invented-facts guess, tested directly.** The receiving procedure as it stands, with an invented organization, form and software in place of the real ones. If it still reads Human, invention isn't the cause and the fault was in how the earlier three were written. 1 check.
3. **A longer command reference**, about 900 words, with the current brief. 1 check.

The `git diff` paragraph doesn't go to Joel yet: the plan sends it only if no command had passed.

## Found on the way

- The `grep` manual says context options have no effect with `-o` and that `grep` warns. GNU grep 3.11 gives no warning and still prints the separator between groups. The text follows the program.
- `early_read.py` in joel-articles refused any text with a line that has no word in it, such as the `--` that grep prints. Fixed there with a test ([PR 931](https://github.com/u-dont-existDOTcom/joel-articles/pull/931)).
- 2,105 credits were left in Joel's Pangram account after the four checks.
