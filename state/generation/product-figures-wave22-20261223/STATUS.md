# Wave 22: where it is

**FINISHED, 23 December 2026, 10:56 UTC:** four of seven. [RESULTS.md](RESULTS.md). Next: [wave 23](../technical-products-wave23-20261223/STATUS.md).

Pangram checks used: 7 of 7.

Where things are:
- The old briefs: P1, R1 and R2 are K9b, K3a and K10a in wave 21's [targets](../locked-test-wave21-20261223/targets.json); P2 is K9 in wave 20's [targets](../version3-wave20-20261223/targets.json); P3 is in wave 19's [targets](../full-facts-wave19-20261223/targets.json). What the readers asked is in each wave's readers.json.
- The real pieces aren't kept in this repository. Their addresses are in the targets; collect them again in the built-in browser.
- Wave 21's [notes](../locked-test-wave21-20261223/STATUS.md) say which sites open and how to keep the tabs apart.

| Sent (UTC, 23 Dec) | Chat | Setting | Expected back by | State |
|---|---|---|---|---|
| 10:42 | Subjects (P4, P5 and second choices), temporary chat, tab `seed` | "Très élevé", not personalized | 10:52 | answered; the second choices are used ([why](targets.json)) |
| 10:46 | Seven writers, one temporary chat each, three at a time | same | 11:05 | all seven back at 10:50; in [drafts](drafts.json) |
| 10:52 | Two readers (RA, RB), three and four texts | same | 11:05 | both back at 10:53; in [readers](readers.json) |

Practical notes from this wave:
- Open without trouble: tanita.asia, rapesco.com, oxo.com, specialized.com, dnp, nikon.com, techradar.com. novus-dahle.com shows a bot check first: don't use it.
- `window.name` carried the real pieces and prompts between sites without loss. Text helpers kept in localStorage on chatgpt.com can be run with `eval` as the first thing in a script; remove them at the end.
- On pangram.com, `/api/check-history/` answers again: call it with the address the history page itself used, match each check to its text by the whole prompt, then read `/api/history/<uuid>/`.
- `scripts/wave_texts.py` wants three items for each text in the batch file; these batch files hold two. Give it a copy with an empty third.
