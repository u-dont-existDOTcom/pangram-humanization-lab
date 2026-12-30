# Plan, frozen before any writing or reading: do the points decide?

29 December 2026, by the RSI watcher. On its 22 texts from people's points the writer n23 read fully Human every time; on 24 AI drafts 15 times. Subjects and lengths differed, so that doesn't show that the points do it. This test holds subject, length, settings and writer the same and changes only whose points they are.

- **Subjects:** the 13 people's advice texts of `plan106.py` (`human12.json` without the havenhealth one).
- **Arm P, a person's points:** the 13 prompts `hq|people|…` of `gen107.json`, letter for letter.
- **Arm M, a model's points:** for each subject a model gets only the request line of the same prompt and the length of the person's text, and writes its own article (all by Claude Sonnet, see the change below). Notes are taken with the same instruction by the same model and put together with the same instruction (`coarse65.py`) to the number of notes the person's side has, within a quarter. Request, settings and number of words asked for are copied from arm P. `plan126.py` does this.
- **Writer:** n22, the clearer one. `near94.py` chooses among 8 tries by length alone. No repair, no loop, no detector.
- **Checks:** Pangram 4.2, web app, one reading a text, at most 26 checks and 380 credits (405 are left). None is sent twice.
- **What counts:** fully Human or not, pair by pair. A pair counts only if both texts exist.
- **Reading of the result, fixed now.** Pairs where only P is fully Human minus pairs where only M is: **5 or more, and one-sided sign test at most 5%:** the points decide; next come ways to get a person's points into a draft with nothing cut. **2 or fewer:** the points don't explain the gap at these subjects and lengths; next compare lengths. **Otherwise:** undecided.
- **Known limits.** 13 pairs and one reading each: only a big difference can show. A person's notes may also carry more facts, own experiences or an odd order; this test can't tell those apart. The texts of these people were never in n22's training as far as `plan106.py` says for n23; that isn't checked again here.

**Changed at 14:55 UTC, before the writer wrote anything and before any reading:** seven of the model's articles were to come from GPT through Codex. They came with a date stamp on top, because Codex loads Joel's standing instructions (`~/.codex/AGENTS.md`) even for this. So they aren't plain model drafts; they are put aside and Claude Sonnet, which is called without his instructions, writes all 13. The earlier GPT drafts (H and K, `fresh60.py`) show no stamp, but were made the same way; whether the file coloured them isn't known.

**What it needs:** one rented GPU for the writer, as before (the last one was $1.43 an hour; loading and writing should take about an hour). The watcher may not rent, so the writing waits for Joel or for the lane's own session.
