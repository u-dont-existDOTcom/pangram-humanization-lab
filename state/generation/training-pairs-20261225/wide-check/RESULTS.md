# Wide check: 103 texts on Pangram 4.2 (25 December 2026, 19:31 to 19:57 UTC)

**Corrected 25 December, 20:40 UTC. The readings stand; the first conclusion was wrong and is withdrawn.** It said that rewording can't rescue a text ChatGPT thought up. This lab's own records already showed otherwise: WriteHuman turned 10 of 10 such texts Human on 4.2 and Emulate 9 of 10, with nobody adding anything ([wave 27](../../emulate-wave27-20261223/RESULTS-AB.md)). Joel, 20:14 UTC: "no, you're going wrong, none of this is required, check my rules"; 20:15 UTC: "phrasly also is able to beat pangram 4.2 pretty rliably it never asks you to add something". Variant A then did it too, on a short passage ([plain wording](../../plain-wording-20261225/RESULTS.md)). What the table does show: **variant A** fails on whole texts of about 600 words that a model wrote from a bare subject. A test of adding a person's own points to such texts was stopped on Joel's word and isn't to be run again.

[Plan and predictions](PLAN.md), [every reading with its link](readings.json). 103 texts, 435 credits, each text checked once, in the web app on Pangram 4.2. With the readings of 18:18 to 18:55 UTC ([first results](../RUN-1-RESULTS.md)) added in.

| What | Before | After variant A |
|---|---|---|
| **A person's post, as written** | 10 of 10 Human | |
| **A person's post, reworded by GPT-6 Luna** | 0 of 10 AI Generated: 9 AI Assisted, 1 mixed | **10 of 10 Human** |
| **The same, reworded three times,** 4 to 8% left in copied runs | 0 of 6 AI Generated: 4 AI Assisted, 2 mixed | not tried |
| **Luna composes from a person's points** | 0 of 6 AI Generated: 3 Human, 3 AI Assisted (corrected; it said 4 and 2) | **6 of 6 Human** |
| **Luna with nothing but a subject** | **9 of 9 AI Generated**, High | **0 of 8 Human** |
| **The four test texts** (ChatGPT from one sentence) | 100% AI | 0 of 4 Human; three rounds, 0 of 4; free word choice (top_p 1.0), 0 of 4 |
| Texts ChatGPT wrote from given facts (K2b, K5a, E07, E09) | 100% AI | 3 of 4 Human |
| Ten sections of Joel's articles | see [23 December](../../hip-test-20261223/RESULTS.md) | temperature 1.0: **10 of 10 Human**; 0.8: 9; 0.6: 7 |

Variant B on N1, N3 and N4: 100% AI, so none of four.

## What it means

1. **Variant A doesn't get a whole text of this kind through.** Not once, not three times, not with free word choice: 20 of 20 failed, and 7 of 8 for the published rewriter. That is a fact about these two rewriters, not about rewording: tools trained by others do it.
2. **Variant A does undo ChatGPT's rewording of a person's post** every time: 16 of 16. That is what its training pairs were.
3. **How much wording of the person is left matters a little.** The luna and points texts with 25% or more in copied runs read more Human than those with less. But with 4 to 8% left, still none reads as AI Generated.
4. **Joel's sections pass at the free setting, where the claims slip most** (39 differences by the small checker), and not always at the careful one (18). The [sentence checker](../../checker-20261224/RESULTS.md) is what joins the two.

## Limits

One model wrote nearly all the AI texts (GPT-6 Luna without thinking), so "ChatGPT" here means Luna plus the four test texts, which came from the strongest model at "Très élevé". The person's posts are by public bodies and foundations. "Content" is what is said, in how much detail and in what order; which of these counts most isn't separated.

## Predictions

Right: person, luna, A-luna, A-points, topic, A-topic (1 of 8 expected, 0 came), ten at 1.0, 0.8 and 0.6 (10, 9, 7), B, K2b and K5a. Wrong: E07 passes, and one points text was expected to read AI Generated and none did.
