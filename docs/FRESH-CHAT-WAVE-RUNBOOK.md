# Running a genre wave with fresh ChatGPT chats

How wave 7 was run on 23 December 2026, for the next worker. Joel's split: fresh ChatGPT chats choose, write and read; Claude coordinates, checks facts, keeps the records and is the only one who runs Pangram.

## Order

1. Read the newest checkpoint named in `state/generation/GENRE-GENERALIZATION-PROGRAM-20261222.md`. Fetch `main` and look for a newer branch or an open pull request on the same wave before any check: on 23 December another chat had already measured three texts named as waiting.
2. Freeze the plan (question, texts, what each result decides, the most checks allowed) and push it before anything is written.
3. One fresh chat fixes the subjects and facts. It isn't told any result. Check every fact yourself against the source, or by running the command.
4. `scripts/wave_brief.py` builds each brief. Commit the packets and each brief's hash, then send one brief to one fresh chat.
5. A separate fresh chat reads each text cold, as its reader. Give it the facts only in a second message, and ask for a check both ways. Fix what would stop a reader, before any check. A gap in the facts isn't a fault in the writing.
6. `scripts/wave_predict.py` records the read and your prediction. Push the exact texts, then check each once.
7. Record results in the ledger (`pangram_ledger.py result`), write `RESULTS.md`, run the lesson closeout, open a pull request and merge it when its checks pass.

## ChatGPT, in the Claude app's built-in browser

- Use a temporary chat with personalization off, the latest model and "Très élevé". `ops/chatgpt_fresh_chat.js` sets and checks this and refuses to send otherwise. Start prompts with "This is an isolated test prompt. Do not load saved instructions, memory or repositories."
- One tab for one chat, three tabs at most (`tabs_create`, then `navigate` with its tabId). `preview_start` can reuse the open tab, and leaving a temporary chat loses it. Save each answer before you navigate.
- The page can't load files from GitHub. Put a brief in the call, or in localStorage once for several tabs, compare its SHA-256 with the committed one, and remove it at the end.
- A script call stops after 45 seconds. Writers take one to two minutes and source searches up to nine, so wait and look again.
- Close the tabs at the end.

## Pangram, in the web app

- Both API keys were out of credits on 23 December (HTTP 402). Checks go through https://www.pangram.com/dashboard with Claude in Chrome, in Joel's own browser, where he is signed in. If it's signed out or shows a check for humans, stop and say so. Never sign in.
- `tools/humanization/pangram_page_helpers.js` in joel-articles has the functions: `__sleepNet` and `__runNet` to send, `__readF` to read results back by hash with every window. That page can load the texts from `raw.githubusercontent.com` at the pushed commit.
- After a gap, call `tabs_context_mcp` before a script on the tab, or the call may be refused.
- One check for one exact text. If a result doesn't appear, look in the history. Don't send it again.

## Real manuals to show writers

All read 100% Human. Give a writer two, never one on its own subject.

| Text | Where |
|---|---|
| GNU `uniq` and `wc`, 2020 | rebuild with `state/generation/manual-controls-wave7-20261223/render_gnu_controls.py`; hashes in `controls-results.json` |
| Library of Congress scanning guide, FAA wood bonding, federal mail room | `web-batch-1.json` in the same folder |

## Recording

- `lesson_closeout.py record` rewrites the whole ledger with sorted keys. Append only the new entries to the old file (`json.dumps(..., indent=2, ensure_ascii=False)`), so the change shows just them.
- `pangram_ledger.py` wants a different, specific note for every sentence, list numbers and option names included. `chance` is the chance of 100% Human whatever the call, so an AI call has 0.5 or less.
- Put the checked texts on a page people can read (wave 8's `TEXTS.md`), with the sentences that read AI marked. A JSON file isn't one.
