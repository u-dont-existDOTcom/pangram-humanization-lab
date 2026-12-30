# Plan, frozen before anything is read: small changes in rounds, always from the best version

30 December 2026, 07:30 UTC. In two tests one round of small changes raised nine of ten texts that were left over (`checks149.json`, `checks157.json`), but turned only one fully Human. Writing sections anew loses as well as wins. Not tried yet (`TRIED.md`): the small changes again and again, as Joel does it, and starting each time from the best version read, not the last.

**Texts:** the nine that aren't fully Human: L02, L03, L09 from `checks157.json`, L10 from `checks154.json` (77% there, 72% later), H06, H07, H09, K02, K10 from `checks149.json`. Start: 59, 61, 93, 77, 84, 96, 87, 74, 77%.

**How** (`smallround150.sh`): GPT-6.2 names three places in each marked passage after three of Joel's fixes and changes each by one sentence at most; all go into the text; the whole text is read. If it is higher, it is the new base; if not, the old one stays and the next round names other places. Up to three rounds. No machine.

**What counts:** fully Human after three rounds; made-up statements before and after (`judge157.py`, Claude Sonnet).

- **5 or more of 9, with at most one more made-up statement a text:** small changes in rounds become the standard step after the editor, before anything is written anew.
- **2 or fewer:** no; what is left then needs another order of its points, not other sentences.
- 3 or 4: undecided.

**Limits:** all nine have been read many times; Pangram chooses. It is a test of the step, not a rate. About 130 credits the first round, less after that, 300 at most.
