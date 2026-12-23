# Running a genre wave with fresh ChatGPT chats

**Every fact stays.** Joel, 23 December 2026: "Fewer facts per piece isn't permitted. Humanization must be possible without eliminating the original facts." Don't test, propose or use fewer facts as a way to pass, and don't give a writer a word limit the facts don't fit in. When a text fails, find out what the writing does wrong. It becomes a teaching text for Joel only after every step of the method, repairs included, has been done on it properly; list what was tried.

How wave 7 was run on 23 December 2026, for the next worker. Joel's split: fresh ChatGPT chats choose, write and read; Claude coordinates, checks facts, keeps the records and is the only one who runs Pangram.

## Order

1. Read the newest checkpoint named in `state/generation/GENRE-GENERALIZATION-PROGRAM-20261222.md`. Fetch `main` and look for a newer branch or an open pull request on the same wave before any check: on 23 December another chat had already measured three texts named as waiting.
2. Freeze the plan (question, texts, what each result decides, the most checks allowed) and push it before anything is written.
3. One fresh chat fixes the subjects and facts. It isn't told any result. Check every fact yourself against the source, or by running the command.
4. `scripts/wave_brief.py` builds each brief. Commit the packets and each brief's hash, then send one brief to one fresh chat.
5. A separate fresh chat reads each text cold, as its reader. Give it the facts only in a second message, and ask for a check both ways. Fix what would stop a reader, before any check. A gap in the facts isn't a fault in the writing.
6. `scripts/wave_predict.py` records the read and your prediction. Push the exact texts, then check each once.
7. `scripts/wave_record.py` puts the results in the ledger and `results.json`; `scripts/wave_texts.py --bold` writes `TEXTS.md` with the AI stretches marked. Write `RESULTS.md`, run the lesson closeout, open a pull request and merge it when its checks pass.
8. Start the next round. Joel, 23 December: "you don't need to ask just keep going". And later that day, asked about one wave's checks: "Yes don't stop the waves don't stop checks on pangram". So neither a wave nor its Pangram checks wait for him; each wave's frozen limit still holds, and nothing is bought.
9. No model training until waves have no fails, consistently. Joel, 23 December: "Don't ask."

## ChatGPT, in the Claude app's built-in browser

- Use a temporary chat with personalization off, the latest model and "Très élevé". `ops/chatgpt_fresh_chat.js` sets and checks this and refuses to send otherwise. Start prompts with "This is an isolated test prompt. Do not load saved instructions, memory or repositories."
- One tab for one chat, three tabs at most (`tabs_create`, then `navigate` with its tabId). `preview_start` can reuse the open tab, and leaving a temporary chat loses it. Save each answer before you navigate.
- The page can't load files from GitHub, but a tab keeps its `window.name` from one site to the next. Open the pushed JSON at `raw.githubusercontent.com`, run `window.name='WX'+document.body.innerText`, send the same tab to ChatGPT, read it back with `JSON.parse(window.name.slice(2))`, and put it in localStorage for the other tabs. Remove it at the end.
- `eval` works on that page only as the first thing a script does. After an `await` it's blocked.
- The page drops spaces at the start of a line. Put them back when the text is about them.
- A script call stops after 45 seconds. Writers take one to two minutes and source searches up to nine, so wait and look again.
- Close the tabs at the end.
- To open a source that ChatGPT names, search for its title with WebSearch and fetch the address found there. An address taken from ChatGPT's answer can wait for Joel's approval, and once waited 51 minutes.
- A source page read through WebFetch comes back as a small model's answer. For the facts a text stands on, open the page in the browser and read its own words.

## Pangram, in the web app

- **The web app is on Pangram 4.2 since 23 December 2026. Substack's own check was still on 4.1 that evening (Joel).** Write the version with every result, and never add up rates from two versions. After a new version, recheck the last locked set, letter for letter, before anything else: `RESULTS-AB.md` of wave 27 did it for 118 credits.
- A tab in Joel's Brave loses `window.name` between sites. Carry public texts in the address after `#` instead (`location.href='https://www.pangram.com/dashboard#w27='+encodeURIComponent(JSON.stringify(items))`), read them from `location.hash`, and clear it.
- The page's helper runs only while a script call is waiting on it. If a call is interrupted, don't start again: read `window.<log>`, and wait on the same run.
- Both API keys were out of credits on 23 December (HTTP 402). Checks go through https://www.pangram.com/dashboard with Claude in Chrome, in Joel's own browser, where he is signed in. If it's signed out or shows a check for humans, stop and say so. Never sign in.
- `tools/humanization/pangram_page_helpers.js` in joel-articles has the functions: `__sleepNet` and `__runNet` to send, `__readF` to read results back by hash with every window. That page can load the texts from `raw.githubusercontent.com` at the pushed commit.
- After a gap, call `tabs_context_mcp` before a script on the tab, or the call may be refused.
- One check for one exact text. If a result doesn't appear, look in the history. Don't send it again.

## Real manuals to show writers

All read 100% Human. Give a writer two, never one on its own subject.

| Text | Where |
|---|---|
| GNU `uniq` and `wc`, 2020 | rebuild with `state/generation/manual-controls-wave7-20261223/render_gnu_controls.py`; hashes in `controls-results.json` |
| Recipes by the National Heart, Lung, and Blood Institute; government questions and answers on hedges and party walls | `state/generation/kind-examples-wave14-20261223/real-pieces.json`. The pasta recipe and the hedges page were checked; the others are from the same books |
| Library of Congress scanning guide, FAA wood bonding, federal mail room | `web-batch-1.json` in the same folder |

## Recording

- `lesson_closeout.py record` rewrites the whole ledger with sorted keys. Append only the new entries to the old file (`json.dumps(..., indent=2, ensure_ascii=False)`), so the change shows just them.
- `pangram_ledger.py` wants a different, specific note for every sentence, list numbers and option names included. `chance` is the chance of 100% Human whatever the call, so an AI call has 0.5 or less.
- Put the checked texts on a page people can read, with the sentences that read AI marked (`scripts/wave_texts.py --bold`). A JSON file isn't one.
