# Wave 25: where it is

**HANDED OFF, 23 December 2026, about 13:05 UTC: planned, and the briefs are locked, but nobody is working on it. The next check should start the writers at once,** however recent the last commit is.

Next: twelve writers, one fresh temporary chat each, three at a time, from [prompts.json](prompts.json). Each brief goes to two chats: T3B1 and T3B2 get `T3B`, T3C1 and T3C2 get `T3C`, and so on. Then four readers: RA gets T3B1, T4C1, S4B1; RB gets T3C1, T4B1, S4C1; RC gets T3B2, T4C2, S4B2; RD gets T3C2, T4B2, S4C2. Then corrections, the count of tails, predictions, the push, and the checks. Pangram checks used: 0 of 12.

How to do it, all worked in wave 24 in about fifteen minutes:
- Copy wave 24's [build_readers.py](../padding-wave24-20261223/build_readers.py) and [finish_texts.py](../padding-wave24-20261223/finish_texts.py) and change the lists.
- `[[REAL1]]` and `[[REAL2]]` are the two bicycle pages named in wave 23's [targets](../technical-products-wave23-20261223/targets.json). In the page's `innerText`, take what follows "Product Details" up to `/\*?\s*Weights based/`, with the h1 ("2018 Turbo Como 2.0 650b", "2018 Roubaix Elite") and a blank line on top: 4,762 and 3,718 characters.
- Carry everything in `window.name` as one JSON object (the two pages, the pushed prompts, [ops/wave_tab_helpers.js](../../../ops/wave_tab_helpers.js)) through one tab to ChatGPT, then into localStorage for the other tabs. Remove it at the end.
- **A dropped connection looks like a finished answer.** With no stop button, look for "ChatGPT a dit :" and no "Connexion interrompue" before you save. If it's still waiting, wait; don't reload.
- On pangram.com's dashboard: fetch the pushed `web-batch-1.json`, set the textarea's value, check its SHA-256, click "Check for AI" with "Check for similarity" off, wait until the credits drop, go on. Eight took two minutes. The history gives the texts back with other spacing, so match them by order and first words.
