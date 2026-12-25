# Version 17: the text written anew from its facts, before the rewriter gets it (frozen 25 December 2026, before anything is written)

**Question.** The four long texts that pass with every claim kept were written from a list of facts, in [wave 21's](../locked-test-wave21-20261223/prompts.json) way: the facts, Joel's two corrections and two real published pieces of the kind. The four ordinary ChatGPT texts of [version 15](RESULTS.md) weren't, and the rewriter's free pass on them reads 100% AI. If a strong model first takes an ordinary text apart into its facts and writes it anew in that way, does the free pass read Human? Nothing is trained. [Version 11](PLAN-V11.md) did this for two other texts: a guide read 100% AI twice, an explainer 69% AI and Human.

**Texts.** N1 (electricity bills), N2 (headphones), N3 (Porto) and N4 (meetings) of version 15, [sources](long15.json).

1. **Facts.** ChatGPT, latest model at "Très élevé", one fresh temporary chat, [this prompt](v17-facts-packet.json). It is automatic on purpose; Claude only notes what is missing.
2. **Writing.** The same model writes each text from its list, one fresh chat each, with version 11's prompt. The real pieces are version 11's for N1 and N2. For N3: the National Park Service on [a day in Charleston](https://www.nps.gov/tripideas/resilienceandfreedom.htm) and on [a day in Harpers Ferry](https://www.nps.gov/articles/000/plan-like-a-park-ranger-1-day-itinerary-harpers-ferry.htm) (June 2022). For N4: two argued posts of 18F, a United States government office, [on mobile apps](https://github.com/18F/18f.gsa.gov/blob/main/content/posts/2018-02-13-why-your-agency-doesnt-need-a-mobile-app.md) (2018) and, shortened, [on the cloud](https://github.com/18F/18f.gsa.gov/blob/main/content/posts/2019-02-07-the-cloud-is-not-a-virtue.md) (2019). All are public domain ([texts](v17-real.json)). The first complete answer counts. Title, headings and the list after FACTS come out and quotes are made straight.
3. **The free pass,** one seed each at 1.0, as in version 15.
4. **Pangram 4.2, by the API:** the four free passes, once each, about 24 units. Nobody judges them for meaning before that: if they don't pass, meaning doesn't matter.

**What decides**
- **Three or four Human:** the whole method of version 15 on these texts, with the original text as what the claims are compared with. The four rewritten sources are checked once, to see whose work the pass is.
- **Two:** a second seed on all four first.
- **None or one:** this was the last way without training on the list, and it is closed for ordinary prose. That is what goes to Joel.

**At most 50 units in all, $2.50** (about $4.35 left).

**Limits known beforehand.** One text of a kind, one seed. The writer, the prompt and the real pieces change together, as in version 11.

**Prediction:** one of four, N2.

**How it went,** 25 December 2026. Facts at 09:13 UTC, 22, 21, 22 and 22 of them; nothing that matters is missing. The four texts at 09:16, first answers, 583 to 655 words ([as written](v17-raw.json), [as used](long17.json)). The free passes were done at 09:31 and pushed before the check at 09:35: N2 Human, N1, N3 and N4 100% AI. **By the rule above the way is closed for ordinary prose.** [Results](RESULTS.md).
