# Writing method, version 2 (23 December 2026)

**Superseded by [version 3](WRITING-METHOD-V3.md).**

For non-fiction from facts. It isn't Joel's article workflow, which has its own rules in joel-articles. [Version 1](WRITING-METHOD-V1.md) passed 4 of 8 kinds on the first check and 6 of 8 after one repair ([wave 12](../state/generation/method-v1-wave12-20261223/RESULTS.md), [wave 13](../state/generation/step6-wave13-20261223/RESULTS.md)). What changed is marked **new**.

1. **Take the facts from one real source and check each one.** Open the source, or run the command. Keep its odd details and its gaps. Never fill a gap. Facts a model made up have mostly read AI so far, but those texts never had this whole method, so don't blame the facts.
2. **Brief one fresh writer** (`scripts/wave_brief.py --v1 --kind --real A --real B --form "…"`):
   - who reads it and what for, the numbered facts, the limits, Joel's two corrections, and the sentence on cases;
   - **new:** two real published pieces of the same kind on other subjects, from before 2022;
   - **new:** where the kind has a fixed form, that form in plain words. For a recipe: the ingredients as a list, the steps as short orders, the amounts only in the list. Showing real recipes without saying this gave paragraphs, twice;
   - **new:** for a command, one small example that was really run, from start to finish, opening with what to set up and what to look for.
3. **Give it to one fresh reader** who only says what would stop them.
4. **Take each of their questions to the source first (new), then to the wording.** In wave 12 four of eight fact lists lacked something the reader needed. Repair only what would stop the reader or what is wrong, and check the facts both ways.
5. **Write down the prediction, push the text, check it once.**
6. **If it's mixed,** mark the stretches that read AI and ask a fresh reader what they leave open. Answer from the source. A fresh writer rewrites only the marked stretches. **New:** if the reader has no question about a stretch and it only repeats what the text says elsewhere, cut it. Never cut a fact or a condition (Joel, 23 December: every fact stays). If one repair isn't enough, give a fresh writer the whole text again with room for every fact. Only then is it a [teaching text](../state/generation/full-facts-hedges-20261223/RESULTS.md) for Joel.

## Where it stands

On new subjects, first check, with everything above in the brief: **6 of 6** ([wave 16](../state/generation/method-v2-wave16-20261223/RESULTS.md) and the last recipe of [wave 15](../state/generation/form-wave15-20261223/RESULTS.md)): two rules, two recipes, an abstract, an opinion. These are the kinds version 1 failed. A third rule passed in [wave 14](../state/generation/kind-examples-wave14-20261223/RESULTS.md), and `git diff` passed there after one repair.

**On ten kinds nobody had tried: 6 of 10** ([wave 17](../state/generation/new-kinds-wave17-20261223/RESULTS.md)). Methods, profile, release notes, complaint reply, minutes and FAQ passed. A product review, a grant summary, a lesson for children and a product description didn't.

Before wave 17: six is a small number, and all from kinds already studied. News, troubleshooting, a short life and a letter passed under version 1 and haven't been tried again.

**The page on high hedges** failed four times, twice under a word limit of ours that squeezed its facts. With room for all twelve it passed on the first check ([results](../state/generation/full-facts-hedges-20261223/RESULTS.md)). The word range in a brief has to fit the facts, never the other way round.

Record under a version number. A change to any step is a new version, and is tested on subjects that weren't used to find it.
