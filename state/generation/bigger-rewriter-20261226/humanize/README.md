# One command: AI drafts in, finished texts and their log out

The way of `PLAN-TASTE.md`, parts 7 to 12, for any draft (2 January 2027).

```
mkdir -p jobs/NAME/in            # in ~/claude-work/hip-test/run3 on the laptop
cp my-draft.txt jobs/NAME/in/    # one file a draft, 300 to 1,000 words, plain text
VAST_KEY_FILE=... bash humanize/humanize.sh NAME
```

1. GPT edits the draft with Joel's before/after pairs (three rounds, at most 1.5 times the length), then takes back what an editor may not do.
2. Sonnet makes exact notes in other words, the truest of three.
3. n25 writes 300 tries on a rented GPU (about 25 minutes for ten drafts, given back at once); of the sixty that lean least on the notes the eight truest are kept.
4. GPT puts right what is made up or turned round, then the places where a first reader stumbles, each time with the smallest change.
5. `jobs/NAME/out/ID.md`: the finished text and a log: what was left out, added, moved, and why; every small change with what stood there before; questions for the author with suggestions.
6. `jobs/NAME/checks.json` is what gets read on Pangram. If a text doesn't pass: `python3 humanize/humanize.py next NAME ID` finishes the next truest try.

Needs on the laptop: the `codex` and `claude` command lines (Joel's plans), the files of `run3`, n25 in `claude-train/late29/n25`. No key is printed or stored here.
