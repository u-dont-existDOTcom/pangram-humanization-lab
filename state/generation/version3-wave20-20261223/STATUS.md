# Wave 20: where it is

**RUNNING, 23 December 2026, from 08:41 UTC:** the hourly watcher holds the claim (owner-pages `rsi-watch/humanization-rsi.json`). Subject prompts are in subject-prompts.json.

Next: send the two subject prompts, check every source, write the fact lists. Pangram checks used: 0 of 10.

Practical notes from waves 17 to 19:
- The browser opens these without trouble: nature.com, csiro.au, sqlite.org, ombudsman.ie, linton-pc.gov.uk, projects.sare.org, asc-csa.gc.ca, nikon.com, rtings.com, hackaday.com, who.int, spaceplace.nasa.gov, dcceew.gov.au. Auckland Council has a browser check, and the Guardian needs Joel's word. Tell the subject chats to avoid such pages.
- Leaving a page through a redirect to another site can wipe `window.name`. Collect the real pieces in one pass and put them in localStorage on chatgpt.com.
- Pangram's window positions count a blank line as one character, not two.
- The tools in joel-articles (`early_read.py`, `pangram_ledger.py`, the page helpers) aren't open to the scheduled task. Predictions go in predictions.json; each text is pasted into the dashboard's box, checked for equality, and sent once. The page's own history (`/api/check-history/`, then `/api/history/<uuid>/`) gives the windows.

| Sent (UTC, 23 Dec) | Chat | Setting | Expected back by | State |
|---|---|---|---|---|
| 08:44 | Subjects A (K1 to K5), temporary chat, the watcher's tab `seed` | "Très élevé", not personalized | 08:56 | running |
| 08:44 | Subjects B (K6 to K10), temporary chat, the watcher's tab `tab-1` | same | 08:56 | running |
