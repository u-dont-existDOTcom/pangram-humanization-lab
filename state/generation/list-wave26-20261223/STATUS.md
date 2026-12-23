# Wave 26: where it is

**STOPPED, 23 December 2026, about 21:45 UTC, before any check (0 of 16 used).** Pangram 4.2 came out today, and version 3's locked twenty went from 17 passes on 4.1 to 1 on 4.2 ([wave 27](../emulate-wave27-20261223/RESULTS-AB.md)). This wave asked how to tune version 3's brief for its hardest kind, so its answer no longer decides anything, and its 65 credits go to finding a method that holds on 4.2. ChatGPT was signed in again at 21:14 and the last two texts (P3C2, P3L2) were written; they weren't read by a second reader or kept. The question about lists can come back once a method passes on 4.2.

What follows is the state before the stop.

**WAITING, 23 December 2026, 14:57 UTC: 14 of the 16 texts are written; ChatGPT in the Claude app's built-in browser got signed out.** Joel has to sign in there again; a worker never does. Once chatgpt.com opens without the login page, go on at once. Pangram checks used: 0 of 16.

Done: fourteen writers, one fresh temporary chat each, latest model, "Très élevé", not personalized, briefs' hashes checked in the page against [brief-hashes.txt](brief-hashes.txt). Their raw answers, copied by script and checked by SHA-256: [answers.json](answers.json).

**15:40 UTC:** still signed out. The fourteen texts are checked against all their facts: [FACT-CHECK.md](FACT-CHECK.md). It replaces the first look in step 2; only P3C2 and P3L2 still need that check.

Next:
1. The two writers left: P3C2 (brief `P3C`) and P3L2 (brief `P3L`). P3C2 was never sent: the page had no message box.
2. Check every text against all the facts. Seen on a first look, not applied yet and not a full check:
   - P3L1 leaves out part of F10: they switch off so that the batteries don't run down if you forget.
   - P3C1: "straightforward to carry" isn't in the facts; "rather than a claim that the image remains completely still" talks about a limit of the brief.
   - P1L2: "designed for everyday equipment with components specified for fitness cycling" isn't in the facts.
   - T3C2: "part of the monitor's display provision for extended desk use" isn't in the facts.
3. Four readers: RA gets T3C1, P1L1, P2C1, P3L1; RB gets T3L1, P1C1, P2L1, P3C1; RC gets T3C2, P1L2, P2C2, P3L2; RD gets T3L2, P1C2, P2L2, P3C2. Then corrections, the count of words in the paragraphs, predictions, the push, and the checks.

Each tab can work through a queue in localStorage: one script call saves a finished answer and opens a new chat, the next call sends the next brief. Read the page's address first; a login page there means the sign-in is gone.

How to do it, all worked in wave 25 in about twenty minutes:
- Copy wave 25's [build_readers.py](../tails-wave25-20261223/build_readers.py) and [finish_texts.py](../tails-wave25-20261223/finish_texts.py) and change the lists. The readers' lines for P1, P2 and P3 are in wave 22's [targets](../product-figures-wave22-20261223/targets.json), T3's in wave 23's. The reader prompt says "three texts" in wave 25 and "four texts" here.
- `[[REAL1]]` and `[[REAL2]]`: in the `innerText` of https://www.specialized.com/us/en/turbo-como-20-650b/p/133846 and https://www.specialized.com/us/en/roubaix-elite/p/128886, take what follows "Product Details" up to `/\*?\s*Weights based/`, trimmed, with "2018 Turbo Como 2.0 650b" or "2018 Roubaix Elite" and a blank line on top: 4,762 and 3,718 characters. The h1 comes back empty in the hidden pane, so type the names.
- Carry everything in `window.name` as one JSON object (the two pages, the pushed prompts, [ops/wave_tab_helpers.js](../../../ops/wave_tab_helpers.js)) through one tab to ChatGPT, then into localStorage for the other tabs. Remove it at the end.
- **A dropped connection looks like a finished answer.** Save only when there's no stop button, "ChatGPT a dit :" is there, "Connexion interrompue" isn't, and the answer has its FACTS list.
- Answers out of the browser: have the page return them with each one's SHA-256, then take them from this session's own log (`/root/.claude/projects/*/*.jsonl`) with a script and compare the hashes. Nothing is retyped.
- On pangram.com's dashboard: fetch the pushed `web-batch-1.json`, set the textarea's value, check its SHA-256, click "Check for AI" with "Check for similarity" off, wait until the credits drop, go on. Twelve took a minute.
- Results: open https://www.pangram.com/history. The page's own request to `/api/check-history/` can be repeated with `credentials: 'include'`; it gives ten at a time, and the next page for the rest. Then `https://web.pangram.com/api/history/<uuid>/` for each, matched on the text with its spacing evened out. Its times are five hours behind UTC. That browser cuts a returned string at 1,000 characters, so return it in pieces, with a hash of the whole.
