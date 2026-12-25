# Version 13: what share of long texts passes in one pass (frozen 25 December 2026, before the rewriter runs)

**Question.** Long reviews read Human in one pass, eight of eight. The bicycle guide (E09) has never passed and the vaccination explainer (E07) passes sometimes. Those are three subjects. So this is a count: which kinds of long text pass in one pass, and what share? Nobody is added to a text who isn't in its facts (Joel, 25 December).

**Sources.** Nine texts of [wave 21](../locked-test-wave21-20261223/TEXTS.md), of seven kinds: two profiles (K2a, K2b), release notes (K4a), a reply to a complaint (K5a), a grant summary (K7b), a lesson for children (K8a), a product description (K9a) and two FAQs (K10a, K10b). They were written from checked facts with nobody added, and the rewriter has never had them, so nothing new has to be written. Chosen before any run, by this rule: every wave 21 text at 60% AI or more on 4.2 that the rewriter hasn't had. **Left out:** the four already used (K3a, K3b and K5b, and K9b, which an earlier version rewrote sentence by sentence), the five texts at 8% to 43% AI and the one already Human, and K4b, because it contains database commands that a rewriter of prose would break. That makes nine.

Titles, headings, a letter's greeting and close, and the list of technical figures are out; a FAQ's questions stay; quotes are straight. [Script](v13-build.py), [texts](long13.json), 418 to 699 words.

**One way, W:** the whole text in one pass at 1.0, one seed each. [v13.py](v13.py), run by [v13-quiet.sh](v13-quiet.sh) as unit `hip-v13` on Joel's laptop: only while it is quiet, ends by itself after 10 hours. A diagnosis: nobody checks these for meaning and none is for use.

**Pangram 4.2:** each version once, **nine checks and 55 credits at most.** The sources aren't checked again: [wave 27](../emulate-wave27-20261223/RESULTS-AB.md) has their readings on 4.2 with headings, 64% and 76% AI for the profiles and 92% to 100% for the others. A version that breaks off or is under 300 words isn't sent and counts as a fail. This account has 3 credits left, so the checks wait until Joel has signed in to his other one. Nothing is bought.

**What decides.** A pass is Human for the whole text.
- **7 or more of 9:** one pass works on most kinds, and E09 is the exception. Next: keep the claims, by letting a strong judge choose among whole-text versions.
- **4 to 6:** it depends on the kind. A second seed on every text, then name the kinds that pass. Only those go on to the work on claims.
- **3 or fewer:** one pass is a way for reviews, not for long texts. Stop building on it for the product, and compare what Emulate and WriteHuman do to these texts instead.

**Limits known beforehand.** One seed each, and one or two texts of a kind. The sources were written by an earlier ChatGPT model. Taking out headings and lists changes the text a little from the one that was read. The two profiles started below 100% AI, so they are counted apart as well.

**Prediction:** 6 of 9: both profiles, the lesson, the grant summary, the reply and one FAQ.

**Started** 25 December 2026, 02:46 UTC, as unit `hip-v13`, from commit f767d47. When `v13-h.log` in `~/claude-work/hip-test` ends in DONE, collect `v13-h.json`, push the texts, then check once Joel has signed in to his other Pangram account. Expected about 03:20 UTC; later if the laptop is busy.

**Amended before any check, 25 December 2026, 03:36 UTC.** The rewriter finished at 03:09 UTC; all nine stopped by themselves, 426 to 637 words. Joel gave an API key with $10 on it (03:34 UTC), so the checks go through Pangram's API instead of his other account's web app: model `pangram-4.2`, one POST a text, never repeated, with a public result page. 50 units of 100 words, about $2.50. Nothing else in the plan changes. This session does the checks.

The texts as the rewriter left them in `v13-h.json` (start of each sha256, words): K2a 5ffd915b7f77d4cd 603, K2b ffae5fede3895404 454, K4a c8ebcf692d325d76 444, K5a 68e8c9e02c06fa86 459, K7b 536da31474aff367 426, K8a 543e37c759e317f7 461, K9a 3a0929c2966ae493 486, K10a ba452c4917e47157 637, K10b 53ff316f45f43763 508.
