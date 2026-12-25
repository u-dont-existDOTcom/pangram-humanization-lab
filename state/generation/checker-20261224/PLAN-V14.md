# Version 14: keep the free pass, redo only the sentences where a claim moved (frozen 25 December 2026, before the rewriter runs)

**Question.** One pass over the whole text reads Human (17 of 17 on reviews and seven other kinds) but changes and invents facts. Chosen sentence by sentence with a strong judge, every claim stays and long texts can read 100% AI ([version 6](PLAN-V6.md)). Between the two: does a whole-text version stay Human when only its wrong sentences are redone, and are there few enough of them?

**Texts.** Four of version 13's nine, the shortest of its kind where there were two: a profile (K2b), a reply to a complaint (K5a), a grant summary (K7b) and an FAQ (K10b). They have read Human once, so this asks what repairing costs, not whether they pass. Release notes, the lesson and the product description stay out to keep the judging small. [Sources](long13.json).

1. **Whole-text versions (free, laptop).** Seven more seeds of the same one pass at 1.0, eight a text with version 13's. [v14.py](v14.py), run by [v14-quiet.sh](v14-quiet.sh) as unit `hip-v14`: only while the laptop is quiet, ends by itself after 10 hours.
2. **Choosing.** ChatGPT, latest model at "Très élevé", temporary chat, personalization off, as in versions 4 to 6, one chat a text. It gets the source and the eight versions in random order and lists for each every claim changed, lost, added or made up, quoting both sides. The version with the fewest is taken; equal ones by lowest seed. Pangram isn't asked, so nothing is chosen by its reading.
3. **Repairing.** For each sentence of that version with a listed claim, and each source claim that is missing, the same rewriter writes 16 versions of the source sentence it belongs to, eight at 0.8 and eight at 1.0, with the finished text up to that point in front of it. The plain-code rules of [version 6](v6.py) apply. The judge, in a fresh chat, takes a faithful one or none. If none, the source sentence goes in. Invented sentences are cut. One round.
4. **Counting.** Claude counts the claims before the second reader and before any check. The second reader is a fresh chat, blind, as in version 6. The hash of its order is pushed first.
5. **Pangram 4.2,** by the API: each finished text once, 21 units, 25 at most (about $1.25). A text identical to one already checked isn't sent.

**What decides**
- **All four Human and no claim changed by both readers:** step 1 of [the product route](../PRODUCT-ROUTE-20261224.md) is passed on these kinds, with ChatGPT standing in for the judge. Next, the same on four unseen texts, and a hosted open judge is put to Joel.
- **Two or three Human, no claim changed:** compare the share of repaired sentences in those that pass and fail.
- **None or one Human:** repairing destroys what the free pass gives. The rewriter itself then has to keep claims, which is training, and that waits for Joel's rule.
- **More than 40% of the sentences need repair in the best version of two texts or more:** stop before step 3 and write that down; it is then version 6 again under another name.

**Limits known beforehand.** Texts known to pass, so four of four isn't a pass rate. The sources are by an earlier ChatGPT model. Judge and second reader are the same model in different chats.

**Prediction:** the best versions have claims moved in 20% to 30% of their sentences; three of four Human after repair; one claim changed by both readers.

**Started** 25 December 2026, 03:41 UTC, as unit `hip-v14`, from commit 9b55831. When `v14-h.log` in `~/claude-work/hip-test` ends in DONE, collect `v14-h.json` and go on with step 2. Expected about 05:00 UTC; later if the laptop is busy.
