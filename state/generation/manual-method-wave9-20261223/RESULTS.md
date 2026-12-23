# Wave 9 results: `xargs` is fixed, length holds, and invented fact sheets fail again (23 December 2026)

Pangram 4.1, five checks, one each, no second tries. Six fresh ChatGPT chats wrote and read; Claude ran the commands, checked every fact and ran Pangram. All texts are model-written: [read them](TEXTS.md). [Plan](PLAN.md), [targets](targets.json), [readers](readers.json), [results by window](results.json).

| Text | What was tested | Pangram |
|---|---|---|
| X1 `xargs` | wave 8's text (about 67%), only the stretches that read AI rewritten | [100% Human](https://www.pangram.com/history/50c893ab-e517-4ce0-91ba-dfb329c38f12), second try; two short sentences Medium, the rest High |
| L1 `tail` | the command brief at 906 words | [100% Human, all High](https://www.pangram.com/history/f9d44b7a-5fe7-4baa-9bd5-87c1938fff10), first try |
| K2 receiving goods | wave 8's text with every name invented | [100% Human](https://www.pangram.com/history/31c0e6a8-2cc3-4fa4-8f68-98a48c2b2b87); one short sentence Medium, the rest High |
| K3 key desk | wave 4's invented facts, the brief that got receiving goods through | [0% Human, AI High throughout](https://www.pangram.com/history/532aa716-1356-4a6a-a261-bb19847c77b7) |
| K4 timetable holder | wave 4's invented facts, the brief that got the kettle through | [0% Human, AI High throughout](https://www.pangram.com/history/4dd0da31-c8f5-449c-bcb7-375e79cdd774) |

## What this settles

1. **The repair works on `xargs`.** A fresh chat got the text with the four weak places marked, the questions a reader had asked there, and checked notes that answer them. It wrote when each thing happens and what `xargs` does then. Nothing else changed, and it went from about 67% to 100% Human.
2. **Length isn't a limit** at 900 words for a command reference.
3. **Made-up names don't matter.** The same sentences with an invented institute, forms, software and phone number read the same.
4. **It wasn't the old brief that failed the key desk and the timetable holder.** The brief that works on real subjects gave 100% AI on both. What is left is the two fact sheets.

## What it doesn't settle

Those two sheets differ from the ones that passed in two ways at once: a model invented the facts, and the notes are packed commands instead of plain sentences. [Wave 10](../note-style-wave10-20261223/PLAN.md) takes them apart.

## Predictions

5 of 5 right. With waves 7 and 8, 13 of 20.
