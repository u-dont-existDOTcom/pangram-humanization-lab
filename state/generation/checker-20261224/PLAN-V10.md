# Version 10: the same two reviews, under Joel's article rules (frozen 24 December 2026, before anything is written)

**Question.** The whole text in one pass (W) reads Human on K3a and K3b by either writer ([versions 8 and 9](RESULTS.md)) and 100% AI on E09 and E07. The writer isn't the reason, so it is Joel's article rules or the subject. This keeps the writer, the subject and the facts, and changes the rules.

**Sources.** GPT 6.3 Astra at "Très élevé", in a new chat in the "Article Skill Latest" project as in wave 27, rewrites its own two reviews ([long9.json](long9.json)) by [wave 27's brief](../emulate-wave27-20261223/WRITER-BRIEF.md), word for word except that there are two drafts, K3a and K3b, instead of ten ([as sent](v10-brief.md)). One chat writes both, as one chat wrote all ten then. The first complete answer counts. Title and headings are taken out and quotes made straight, as in version 9. A missing or wrong fact is noted, not repaired.

**One way, W:** the whole text in one pass at 1.0, twice on each new text with two seeds. The same way once more, with a new seed, on E09 and E07, because each has had only one run. A diagnosis: nobody checks these for meaning and none is for use.

**Script:** [v10.py](v10.py), version 9's W with other inputs and seeds, run by [v10-quiet.sh](v10-quiet.sh) as unit `hip-v10` on Joel's laptop: capped at 12 GB, only while it is quiet, ends by itself after 10 hours.

**Pangram 4.2:** the six versions, once each. **Only if three or four of the four K3 versions read Human,** the two new sources and Astra's two of version 9, once each, since a pass means nothing if the source already reads Human. **80 credits at most** (151 left). A text that breaks off or is under 500 words isn't sent and isn't written again.

**What decides,** on the four K3 versions
- **Three or four Human, and the sources read AI:** the rules aren't the reason either; the subject or kind is. Next: Astra writes E09 and E07 from their claims in wave 21's way, W only, to see whether any source on those subjects passes.
- **None or one Human:** the rules make a text this rewriter can't move. Next: the same run, Astra writing E09 and E07 from their claims without those rules. If those pass, a long text goes to the rewriter from a plain source, not from one written by the article rules.
- **Two Human:** if one text passes twice and the other never, it is the text, and two more subjects of wave 21 come next. Otherwise it is chance from run to run, and the next run counts it: four more seeds on each.
- **If E09 or E07 now reads Human,** version 7's reading was partly chance, and the next plan starts from several runs per text whatever the K3 versions say.

**Limits known beforehand.** Two subjects of one kind. Wave 27's drafts were by other models; these are Astra's own. The rules in joel-articles may have changed since 23 December.

**Prediction:** three of the four K3 versions Human; E09 and E07 both AI.

**Sent** 24 December 2026, about 23:46 UTC: https://chatgpt.com/g/g-p-6a5d356ea2bc8191b535f9d0a0b13574-article-skill-latest/c/6b2daeb2-7a7c-83e8-a66f-2b251f0a048c, GPT 6.3 Astra, "Très élevé". Expected back within 30 minutes. New chats went back to 6.2 Sol Maximum afterwards (the choice is saved only when the menu is closed with Escape).

**Astra's texts,** first answer, 6 minutes 13 seconds: [as written](v10-astra-raw.md), [as used](long10.json). No title, no headings, quotes already straight, so nothing was changed. All the facts are there by the coordinator's reading. It reordered both: K3a now opens on hanging the speaker, K3b on how much light the reviewer needed. One slip: K3a's first sentence says to hang the speaker "from the shelf", as if there were one named before. It stays.

**Started** 24 December 2026, 23:54 UTC, as unit `hip-v10`, from commit e1a51e5. When `v10-h.log` in `~/claude-work/hip-test` ends in DONE, collect `v10-h.json`, push the texts, then check.

**Collected** 25 December 2026, 00:42 UTC: the run finished at 00:16. [Every try](v10-tries.json), [the six texts as sent](batch-v10.json): 819, 634, 676, 668, 765 and 627 words, none broken off.
