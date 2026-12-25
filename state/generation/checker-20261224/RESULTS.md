# The sentence checker without Claude: long texts pass 4.2, but claims still shift (24 December 2026)

[Plan, amendments and predictions](PLAN.md), [readings](results.json), texts in the `batch-*.json` files. Joel, 01:18 UTC: "yes begin work as you stated". Everything ran on his laptop with two open models: the published 4B rewriter (HIP) and Qwen3.5-9B as the judge. No training, nothing for an article.

**Where it stands on 25 December, 09:10 UTC. On texts written from a list of facts the method works: a profile, a letter, a grant summary and an FAQ all read 100% Human on 4.2, and no claim is changed by both readers ([versions 14](PLAN-V14.md) and [15](PLAN-V15.md)). On four ordinary ChatGPT texts, written from one plain sentence as a customer would, the rewriter fails at the first step:** its free pass changes 38% to 72% of the sentences even in its best version, and all four read 100% AI, High. A judge and a repair bring back every claim (16 changed before, 0 after, on the one text taken through) but can't bring a pass that was never there. So a better judge doesn't help there; the reason is most likely what the rewriter was trained on: of its 10,581 example pairs, 126 (1.2%) have a human side that talks to the reader, and none of the collections they come from is of advice, travel or opinion. **Step 1 of [the product route](../PRODUCT-ROUTE-20261224.md) can't be passed on ordinary prose with this rewriter.** [Version 16](PLAN-V16.md), the same pass with less randomness, was called off before its run for that reason. **Writing the text differently first doesn't help enough either** ([version 17](PLAN-V17.md), 09:35 UTC): a strong model takes the ordinary text apart into its facts and writes it anew from them, the way the texts that pass were written, and then the rewriter gets it. One of four reads Human, the explainer. With [version 11](PLAN-V11.md) that makes two of six texts, both explainers, and one of those only on its second seed.

## Version 17: the ordinary texts written anew from their facts first

[Plan](PLAN-V17.md), [facts](v17-facts.json), [prompts](v17-prompts.json), [the texts written from them](long17.json), [the free passes](v17-real1.json). One seed each at 1.0, nobody judged them for meaning. Checked on 25 December, 09:35 UTC, through the API.

| Text | The free pass on 4.2, version 15's source | On the text written anew from its facts | Words by confidence |
|---|---|---|---|
| N1, cutting the electricity bill | [100% AI](https://www.pangram.com/history/2d32f861-f707-496d-9ebf-6fe2a1fbdfea) | [100% AI](https://www.pangram.com/history/4dab2e69-5a96-424d-8c2b-43dde6ac76fc) | AI H 673 |
| N2, how noise-cancelling headphones work | [100% AI](https://www.pangram.com/history/5da8ee8e-34a5-4399-acff-1c3c4bfa4dbb) | [Human](https://www.pangram.com/history/75c1a784-5d09-435b-9417-b275ef46d4be) | H 287, M 152, L 63 |
| N3, a weekend in Porto | [100% AI](https://www.pangram.com/history/8e3b5b4e-b2a3-47ac-bcde-907a33cbd4d5) | [100% AI](https://www.pangram.com/history/e1c80c68-33eb-4242-911c-61c39899c2da) | AI H 573 |
| N4, small teams hold too many meetings | [100% AI](https://www.pangram.com/history/17011a13-9521-4ff1-b96b-abdc2e2636d5) | [100% AI](https://www.pangram.com/history/11ab0984-f319-46a7-b89e-260d82bef586) | AI H 673 |

- **One of four, so by the plan this way is closed for ordinary prose.** How the text is written before the rewriter gets it helps an explainer, and does nothing for advice, travel or opinion.
- **What the rewriter learned from.** Its published pairs, counted on the laptop: Wikipedia (squad and wiki) 3,403, news (xsum, news and cnn) 2,913, summaries 1,608, abstracts 1,576, books 1,081. "Talks to the reader" means "you" or "your" at least three times and in 1.5% of the words: 126 pairs of 10,581. That fits every result since version 7, but it is a comparison, not a test.
- **Not tried, and why.** The same rewriter at 14B has the same pairs, and its download would nearly fill Joel's disk (14 GB free). Steering a bigger model with the small one uses the same pairs too and needs a rented GPU. [EcoHuman Mini](https://huggingface.co/ecogpt/humanizer-mini-9b), published this month and tested by its makers on memos, essays and explainers, may only be used for research not connected to any business, so it isn't used here.
- **Tools trained for this do pass 4.2 on ordinary drafts:** Emulate 9 of 10 and WriteHuman 10 of 10 ([wave 27](../emulate-wave27-20261223/RESULTS-AB.md)). So it can be learned.
- **The rewriter still rewrites these freely:** 10% to 23% of the words stay in copied runs of six or more. It puts stock phrases in where there were none: "stunning blue and white ceramic tiles", "breathtaking views", "a vibrant modern culture". For these kinds it seems to have no human way of writing to fall back on.

**Limits.** One text of a kind, one seed. The source of N2 wasn't checked, so it isn't shown that the pass is the rewriter's work. Predicted: one of four, N2 (right). 25 units, $1.25; about $3.10 of Joel's $10 left.

## Version 15: near-copies left out, and four texts nobody picked for passing

[Plan, counts and how the judging went](PLAN-V15.md), [the judge's counts](v15-judge.md), [finished texts](batch-v15.json), [new sources](long15.json). Checked on 25 December, 08:31 to 09:03 UTC, through the API.

| Text | What was checked | Pangram 4.2 | Words by confidence | Claims changed, second reader: before → after the repair |
|---|---|---|---|---|
| K5a, reply to a complaint | finished, 421 words | [Human](https://www.pangram.com/history/92be377b-437b-482c-94c0-8a2ebfc70816) | H 425 | 4 → 0 |
| N2, how noise-cancelling headphones work | finished, 559 words | [100% AI](https://www.pangram.com/history/5b0c466a-c8ff-4169-9410-1a23110c22d0) | AI H 574 | 16 → 0 |
| N2 | the free pass it was made from | [100% AI](https://www.pangram.com/history/5da8ee8e-34a5-4399-acff-1c3c4bfa4dbb) | AI H 572 | |
| N1, cutting the electricity bill | best free pass | [100% AI](https://www.pangram.com/history/2d32f861-f707-496d-9ebf-6fe2a1fbdfea) | AI H 645, M 13 | stopped: 50% of its sentences changed |
| N3, a weekend in Porto | best free pass | [100% AI](https://www.pangram.com/history/8e3b5b4e-b2a3-47ac-bcde-907a33cbd4d5) | AI H 610 | stopped: 71% |
| N4, small teams hold too many meetings | best free pass | [100% AI](https://www.pangram.com/history/17011a13-9521-4ff1-b96b-abdc2e2636d5) | AI H 607 | stopped: 72% |

- **The near-copy was the reason for K5a in version 14.** With copies left out the judge's next choice, repaired in five sentences, reads Human, High in every word. The limit stays.
- **The free pass treats the two kinds of text differently.** On the fact texts it keeps 27% to 50% of the words in copied runs of six or more (copies aside) and the best version has 3 to 9 problems. On the new ones it keeps 0% to 26%, and the best version has 17 to 39. More rewriting, and still 100% AI.
- **None of the new texts passes, so nothing was lost in the repair.** N2 read 100% AI with its 16 changed claims and reads 100% AI without them.
- **What sets the kinds apart.** The rewriter's training pairs are news, Wikipedia, abstracts, books and summaries ([first test](../hip-test-20261223/RESULTS.md)). A profile, a grant summary, an FAQ and a review are close to that. A blog post, an explainer, a travel piece and a column aren't, and neither was the bicycle guide. This is the likeliest reason, not a tested one: subject, style and writer's prompt changed together.

**By the plan** (none or one of four): more versions and better judges won't change it, and the rewriter itself has to. That is training, which waits for Joel.

**What it would cost to run where it works** (an estimate from version 14's real sizes and [Fireworks' prices](https://docs.fireworks.ai/serverless/specialized-model-inference/overview) as in the product route): about 6 cents per 1,000 words, against the 2 to 3 cents planned, because of eight whole versions and 16 tries a sentence. A user with 50,000 words a month would cost about $3. The judge's length of thinking is a guess in that.

**Limits.** One text of each kind and one reading each. The free passes of N1, N3 and N4 are one version of eight, the most faithful; another might pass. Judge, second reader and writer are the same model. N2 was a close call against the 40% limit and went on, as the plan notes. Predicted: K5a Human (right); N3 and N4 Human (wrong, none); no claim changed by both readers (right). 37 units, $1.85; about $4.35 of Joel's $10 left.

## Version 14: the free pass kept, only the wrong sentences redone

Eight whole-text versions of each text in one pass; a strong judge (ChatGPT, one chat a text) counts what each changed, and the one with the fewest is kept. Each sentence with a problem is then written 16 times by itself, and the judge takes a faithful one or none. [Plan and counts](PLAN-V14.md), [the judge's counts](v14-judge.md), [texts](batch-v14.json). Checked on 25 December, 05:56 UTC, through the API.

| Text | Pangram 4.2 | Words by confidence | Source sentences redone | Claims changed, second reader: before → after | Claude's count, after | Words in copied runs of 6+ |
|---|---|---|---|---|---|---|
| K2b, profile, 417 words | [Human](https://www.pangram.com/history/5eb9c51d-29d3-4bcc-8008-acb8e4da3822) | H 405, M 21 | 7 of 29 | 9 → 1 | 0 | 42% |
| K5a, reply to a complaint, 436 | [100% AI](https://www.pangram.com/history/b9af3144-da40-4f99-a6bb-da37f70803e5) | AI H 291, M 121, L 29 | 3 of 19 | 2 → 1 | 0 | **82%** |
| K7b, grant summary, 450 | [Human](https://www.pangram.com/history/ddaeff39-8b24-401c-94e0-0f84a4216a94) | H 450, M 5 | 3 of 20 | 2 → 0 | 0 | 44% |
| K10b, FAQ, 551 | [Human](https://www.pangram.com/history/8beafd0e-0fdd-4ef3-8c1e-bc8fd83c2ccd) | H 563 | 4 of 38 | 3 → 0 | 0 | 41% |

- **No claim changed by both readers.** The second reader's two: "trying to help the world … and helping people adapt" for two aims (K2b), and "You told us" for "You said" (K5a). Both counts were on record before the checks.
- **Nothing here says that redoing sentences costs the pass.** The text with the most redone (7 of 29) reads Human; the one that fails had 3 of 19, no more than the others.
- **Why the reply fails:** "fewest changes" favours the version that changed least of anything. Seed 2 kept 86% of its words in runs of 6+ from the source; the other seven kept 34% to 57%, and seed 1 of them read Human in version 13. The sentence step has had a near-copy limit since version 2; the whole-text step had none.
- **How far that goes:** [all 98 texts of versions 2 to 14 whose source is on file](v14-copy-all.txt), by copied wording. From 73% up, 4 of 7 read AI. Below that copying says little: the bicycle guide reads 100% AI at 5%.

**Limits.** Four texts known to pass in one pass, one reading each, sources by an earlier ChatGPT model, judge and second reader the same model in different chats. The reason for K5a is a comparison, not yet a test; version 15 tests it. Predicted: three of four Human (right), claims moved in 20% to 30% of sentences (16%: better), one claim changed by both readers (none: better). 21 units, $1.05 at the listed price; about $6.20 of Joel's $10 left.

## Version 13: nine long texts of seven kinds, one pass each

A count, not a product: the whole text in one pass at 1.0, one seed each, nobody judged them for meaning. [Plan](PLAN-V13.md), [texts](batch-v13.json). Checked on 25 December, 03:36 to 03:38 UTC, through Pangram's API with the model `pangram-4.2`.

| Text | Source on 4.2, with headings | One pass | Words by confidence |
|---|---|---|---|
| K2a, profile | 64% AI | [Human](https://www.pangram.com/history/b2188989-0f71-4f64-8907-1d1c168f6639) | H 607 |
| K2b, profile | 76% AI | [Human](https://www.pangram.com/history/4a587e3c-e9cf-4a45-9027-22028b092101) | H 464 |
| K4a, release notes | 100% AI | [Human](https://www.pangram.com/history/5b654fcf-b94e-4338-9002-2859b3dcb5e1) | H 402, M 54 |
| K5a, reply to a complaint | 100% AI | [Human](https://www.pangram.com/history/1d836274-e3e1-4a3a-aa4e-1515681bf20b) | H 380, M 51, L 32 |
| K7b, grant summary | 95% AI | [Human](https://www.pangram.com/history/bf0a4a86-adb4-47a1-9fc1-0a844c506a7f) | H 430 |
| K8a, lesson for children | 100% AI | [Human](https://www.pangram.com/history/aaf02503-1964-42b2-8c52-bad7f9dce10f) | H 90, M 326, L 46 |
| K9a, product description | 100% AI | [Human](https://www.pangram.com/history/ca7e7dc8-cba7-41bf-92f6-235b64b00b5f) | H 495 |
| K10a, FAQ | 97% AI | [Human](https://www.pangram.com/history/168e3b45-6d21-4557-bb61-66bfc915566b) | H 664 |
| K10b, FAQ | 92% AI | [Human](https://www.pangram.com/history/4df6b9a7-b27d-4ffe-9f59-f92659872c34) | H 441, M 62, L 13 |

- **Nine of nine read 100% Human.** By the rule fixed in advance (7 or more) one pass works on most kinds, and the bicycle guide E09 is the exception.
- **Control:** K7b's source, untouched, went through the same key and reads [95% AI](https://www.pangram.com/history/49fa6084-1df8-4c7c-b144-d16b8cfc1774). So the API isn't lenient, and that pass is the rewriter's work. The other eight sources weren't checked again without their headings.
- **None is usable.** Claude read them beside their sources, without counting. The release notes got 17 invented bug numbers. The profile K2a says the oil is drawn to the solvent (the solvent is drawn into the oil) and leaves out where the train derailed. The lesson has the water growing "as it came down". The FAQ K10b loses question marks and makes a heading out of half a sentence.

**Limits.** One seed and one reading each, all nine sources by an earlier ChatGPT model, so this says nothing about Astra's texts or Joel's. Predicted: 6 of 9 (wrong, better). 55 units of 100 words, $2.75 at the listed price.

## Version 12: the same claims, told through one named, fictional person

A diagnosis only: Joel says a fictional person isn't necessary, so nothing is built on it. Nobody checked these for meaning. W only: the whole text in one pass at 1.0.

| Text | First seed | Second seed | Astra's text, before the rewriter |
|---|---|---|---|
| E09, wet-weather bicycle | [100% AI](https://www.pangram.com/history/440a1888-ecc7-4b2b-ae0f-dd19de305a89): H 713 | [100% AI](https://www.pangram.com/history/5947fa8f-5d6a-4ed8-8d4c-58267da99b07): H 715 | [100% AI](https://www.pangram.com/history/4bc31c30-ad94-445e-a0d2-63d9f8f22823): H 649 |
| E07, vaccination | [Human](https://www.pangram.com/history/a9f497d6-ce32-4738-930b-d70823c2d67b): H 99, M 233, L 360 | [Human](https://www.pangram.com/history/bb7c0885-9bd6-421b-909e-0dea53046cca): H 723 | [100% AI](https://www.pangram.com/history/6f0be18c-8679-4b81-9b32-9400d5bbd6e1): H 686, M 27 |

- **E09 never Human.** By the rule fixed in advance a person in the text doesn't help it, and work on these two texts stops. E09 has now read 100% AI in all of its one-pass runs since version 10.
- **E07 Human twice is a lead only,** as fixed in advance. Its source reads 100% AI, so here the passes are the rewriter's work. One of the two is mostly at Low confidence.
- W drops things here too: the first E07 no longer says that Marta Lindqvist is fictional, and it left out that vaccination doesn't always protect.

**Limits.** One subject of each kind; one reading each. Predicted: two of four, both E07 (right). 44 credits used, 3 left.

## Version 11: the guide and the explainer, written anew from their claims

A diagnosis, as before: nobody checks these for meaning and none is for use. W only: the whole text in one pass at 1.0.

| Text | First seed | Second seed |
|---|---|---|
| E09, wet-weather bicycle | [100% AI](https://www.pangram.com/history/21803cc0-5a19-4dcb-b7f2-92db352d47e2): H 683 | [100% AI](https://www.pangram.com/history/2c042d86-83bf-446b-9011-e4cf7ec743f0): H 689 |
| E07, vaccination | [69% AI](https://www.pangram.com/history/a8761804-8407-4bdf-b8ef-ef86aed8c412): Human H 86, M 81, L 66; AI H 209, M 183, L 150 | [Human](https://www.pangram.com/history/b2b85dfc-ceb5-4231-aadb-a896888afd53): H 389, M 159, L 116 |

- **One of four Human.** By the rule fixed in advance the rewriter can't be relied on for this kind of text, one that explains or instructs without people, names or figures, and [version 12](PLAN-V12.md) tells the same claims through one named person. So how the two texts were written wasn't what stopped it.
- **The two aren't alike.** E09 reads AI at High in every word, whoever wrote it and whatever the seed. E07 moves with the seed: 100%, 19%, 69% and 0% AI in this way so far, over two sources. A single pass on E07 says little.
- **The sources weren't checked,** because the plan allowed that only from two Human up. So it isn't known that Astra's E07 reads AI by itself, and the one pass isn't proven to be the rewriter's work.
- W changes facts here too. In E09 "broken glass" came from "broken glass roofs", and "a grinding paste" became "a nasty grease paste".

**Limits.** One subject of each kind; one reading each. Predicted: one of four, an E07 (right). 29 credits used, 47 left.

## Version 10: the same two reviews, under Joel's article rules

A diagnosis, as before: nobody checks these for meaning and none is for use. W only: the whole text in one pass at 1.0.

| Text | First seed | Second seed | Astra's text, before the rewriter |
|---|---|---|---|
| K3a, a speaker, article rules | [Human](https://www.pangram.com/history/3f4c6c4e-e133-4c2d-bd3b-b73fca02e657): H 841, M 7 | [Human](https://www.pangram.com/history/d9a8bf02-6c4b-4302-94b8-1251ca79defe): H 794 | [100% AI](https://www.pangram.com/history/5907d5ed-1ae5-4218-a93e-e9c9dfa6d903): H 380, M 269, L 37 |
| K3b, a bicycle light, article rules | [Human](https://www.pangram.com/history/73a0b811-efd2-4276-b05a-10d2696ed665): H 663 | [Human](https://www.pangram.com/history/d63c6118-d96d-4e36-9191-dd8b019763be): H 650, M 8 | [100% AI](https://www.pangram.com/history/3274ef15-f303-467e-8b9d-9752342e6f4f): H 509, M 115, L 89 |
| E09, wet-weather bicycle | [100% AI](https://www.pangram.com/history/6e795db7-f383-4507-8ab7-f9111fb1d273): H 687, M 6 | | known: 100% AI |
| E07, vaccination | [19% AI](https://www.pangram.com/history/0dfc443d-38db-4723-ac56-fba9b31765fb): Human H 452, M 30, L 73; AI L 116 | | known: 100% AI |

Version 9's two sources, checked now: K3a [100% AI](https://www.pangram.com/history/8fde4bd3-fdb9-4eb8-991b-1e897baf4f62) (H 474, M 240, L 49), K3b [100% AI](https://www.pangram.com/history/0e0702e5-ab1c-4b74-9d52-7850ff631cfe) (H 751, M 6).

- **Four of four Human and all sources AI:** by the rule fixed in advance the article rules aren't the reason either; the subject or the kind is. This also settles version 9's open point: its passes were the rewriter's work.
- **E07 moved from 100% to 19% AI with another seed,** and only its last part reads AI, at Low confidence. So one run on such a text is partly chance, and later runs take two seeds.
- **E09 stays at 100%,** High in nearly every word.
- W changes and invents facts. In K3a's first seed it made up a quotation by the reviewer. Nothing here is usable as it is.

**Limits.** Two subjects of one kind; one reading each. Predicted: three of four, E09 and E07 both AI (four; the second part right). 75 credits used, 76 left.

## Version 9: the same two reviews, written by Astra

A diagnosis, as before: nobody checks these for meaning and none is for use.

| Way | K3a, a speaker | K3b, a bicycle light |
|---|---|---|
| W, whole text in one pass at 1.0 | [Human](https://www.pangram.com/history/e6fcc7c8-c123-4ab9-9421-50fd8aa85d03): H 725, M 8, L 53 | [Human](https://www.pangram.com/history/d54f06cd-92d8-4359-9465-846add4bc998): H 731 |
| L, sentence by sentence at 1.0, first version the rules let through | [21% AI](https://www.pangram.com/history/e0ef09e8-3992-46ff-95f9-d81883238d14): Human H 606, L 31; AI H 63, M 40, L 70 | [16% AI](https://www.pangram.com/history/2fc91160-7155-4038-96f3-ff5d0615e1b1): Human H 191, M 162, L 286; AI M 29, L 94 |

- **Two of four, and the two ways split cleanly.** By the rule fixed in advance the next run uses W.
- **Astra as the writer doesn't stop W.** Against E09 and E07, what still differs is Joel's article rules and the subject.
- **It may cost L something:** L read Human on the same reviews by the earlier model, and AI in part here. One run each, so this is a lead.
- **The two sources weren't checked,** because the plan allowed that only from three Human up. So it isn't known that Astra's own two reviews read AI. Version 10 can check them.
- W changes facts. In K3a, for example, a price list became "US retail list prices", and it says the reviewer had "no problems finding ways to hang" the speaker.

**Limits.** Two subjects of one kind, one run and one reading each. Predicted: one of four, an L (wrong: two, both W). 32 credits used, 151 left.

## Version 8: the same free run on two long texts that passed before

The control for version 7. As there, nobody checks these for meaning and none is for use.

| Way | K3a, a speaker | K3b, a bicycle light |
|---|---|---|
| W, whole text in one pass at 1.0 | [Human](https://www.pangram.com/history/ecc44b34-6ec3-4777-b30d-22cc9e1c57cb): H 849 | [Human](https://www.pangram.com/history/c87abc43-6165-486e-8886-458118db7096): H 713 |
| L, sentence by sentence at 1.0, first version the rules let through | [Human](https://www.pangram.com/history/2be2e222-29c9-45f4-ba0f-e55b0f7e5ccf): H 742, M 63 | [Human](https://www.pangram.com/history/f5d2cbd8-d041-476d-a460-87b7381aa7c8): H 578, M 83, L 178 |

- **Four of four, against none of four on E09 and E07 by exactly the same two ways.** These texts are longer (824, 685, 779 and 805 words), so length isn't what makes E09 and E07 fail, and neither is the way.
- **What is left is the source:** E09 and E07 were written by GPT 6.3 Astra under Joel's article rules, K3a and K3b by an earlier ChatGPT model from a list of facts; and the subjects and kinds differ (advice and an explanation, against reviews full of names and figures).
- **By the rule fixed in advance:** Astra writes K3a and K3b from the same facts and briefs, and both go the same two ways: [version 9](PLAN-V9.md).

**Limits.** Two sources, one run and one reading each. Predicted: L Human on both (right), W on one of the two (wrong, both). 33 credits used, 183 left.

## Version 7: the rewriter left free on the same two texts

A diagnosis: nobody checked these for meaning, claims shift and some are invented, and none is for use.

| Way | E09, bicycle | E07, vaccination |
|---|---|---|
| W, whole text in one pass at 1.0 | [100% AI](https://www.pangram.com/history/0517af25-234a-4997-9100-e5552eb5fd66): H 730 | [100% AI](https://www.pangram.com/history/bbbe9ea7-7cc5-433e-89c7-fb8f9cce8284): L 176, M 11, H 434 |
| L, sentence by sentence at 1.0, first version the rules let through | [100% AI](https://www.pangram.com/history/26fca613-db29-4980-8cd6-d7eeb70c65b8): H 658 | [25% AI](https://www.pangram.com/history/3b123f82-4a2a-4e59-980f-ffb2992a2a4a): Human H 352, M 77, L 92; AI H 87, M 34, L 37 |

- **The strong judge isn't what costs the pass on E09:** free, it reads just as AI. On E07 choosing may cost something, since the free version is Human for its first three quarters.
- **One pass at 1.0 gave 10 of 10 on Joel's sections** of 60 to 180 words. On these two long texts it gives 0 of 2. Length and source both differ, so this doesn't say which.
- **By the rule fixed in advance** (not both W Human): no more judging work on these two sources. Find out whether it is the source. [Version 8](PLAN-V8.md) first makes sure the same way still passes on K3a and K3b, the long reviews that passed.

**Limits.** One run and one reading each. Predicted: W Human on both (wrong), L Human on one (wrong, 25% AI at best). 29 credits used, 216 left.

## Version 6: two whole texts it had never seen

| Text | Source | Version 6 | Words by confidence |
|---|---|---|---|
| E09, a bicycle for wet weather | 100% AI | [100% AI](https://www.pangram.com/history/524388cc-c8ee-45c5-83d0-cbd5ed633f36) | AI H 641 |
| E07, how vaccination creates memory | 100% AI | [100% AI](https://www.pangram.com/history/b81ec37c-77c3-4a76-810c-732449f82e2d) | AI H 630, L 26 |

- **Every claim stayed.** 70 of the 71 sentences are new; for one the source stays. The blind reader marked 69 the same, two with a shade moved (E09-3 "biggest change" for "biggest improvement"; E07-28) and **none changed**; of the first round's unjudged text it marked 16 changed. My own count, pushed before: none changed, 13 slight. Every figure and name is right.
- **The rewriter offered enough.** The judge took a version for 66 of 71 sentences in the first round and for four of the last five in the second. Two of those five had been blocked by a fault in the rules: the small model had listed "clip-on kind" and "complete change of clothes" as fixed terms.
- **Not one stretch reads Human,** so the comparison fixed in advance is with the long texts that passed ([script](v6-compare.py)):

| Text | Reading | Words in runs of 3 or more from the source | Runs of 5 or more |
|---|---|---|---|
| E09, version 6 | 100% AI | 64% | 50% |
| E07, version 6 | 100% AI | 67% | 52% |
| K5b, version 2 | Human | 71% | 56% |
| K3a, version 2.1 | Human | 59% | 36% |
| K3b, version 2 | Human | 56% | 38% |
| K9b, version 2.1 | 63% AI | 65% | 41% |

- **Copying alone doesn't explain it:** K5b copies more and passes. Three things differ at once and can't be told apart from this run: the strong judge picks the version that says exactly the same; each version was written after a text so far nobody had chosen, the one nearest the source; and these two sources are by GPT 6.3 Astra under Joel's article rules, the passing ones by other ChatGPT models.

**By the rule fixed in advance** step 1 of [the product route](../PRODUCT-ROUTE-20261224.md) isn't passed, so the hosted judge isn't put to Joel. Next was [version 7](PLAN-V7.md), which lets the rewriter go free on the same two texts.

**Limits.** Two texts, one reading each; judge and blind reader are the same ChatGPT model. Predicted: E09 Human (wrong), E07 mixed (wrong, all AI), 12 sentences without a version after the first round (got 5) and 4 after the second (got 1), 1 claim changed by my count (got 0). 14 credits used, 245 left.

## Version 5: 32 more tries for the 29 sentences without a good version

| Text | Version 4 | Version 5 | Words by confidence |
|---|---|---|---|
| P05M | Human | [Human](https://www.pangram.com/history/6b94371d-bc26-458a-b40d-cd4a9061157d) | H 108, M 9 |
| P06M | Human | [48% AI](https://www.pangram.com/history/6849c668-6bb3-4191-8586-5ee691ffb02a) | Human L 39, H 27; AI L 53 |
| P07M | 100% AI | [Human](https://www.pangram.com/history/22a609c0-5f04-4c9d-9dcf-3aad61a66039) | M 26, L 87 |
| P12M | 64% AI | [Human](https://www.pangram.com/history/635f58d3-8888-4ddb-b731-ffee8fbda419) | H 24, M 34, L 82 |
| T18 | 100% AI | [Human](https://www.pangram.com/history/4ae65c2f-d4af-4efe-ba57-eb5319670abd) | H 26, M 11, L 94 |
| T19 | Human | [Human](https://www.pangram.com/history/f9509949-0f90-4960-bb2b-b142ea59ab3d) | H 110 |
| T20 | Human | [Human](https://www.pangram.com/history/79617f03-763c-4e99-888a-2c238d09500e) | H 165 |
| T21 | Human | [Human](https://www.pangram.com/history/ef3a3249-aa0b-43b5-a577-1804a3a47202) | H 164 |
| T22 | 96% AI | [Human](https://www.pangram.com/history/50de6663-b3cd-4418-a0e3-a957d432afdd) | H 66 |
| T23 | Human | [Human](https://www.pangram.com/history/bdb74700-916f-4576-a98f-73ad0bf0b82f) | H 131, L 20 |
| T25 | Human | [Human](https://www.pangram.com/history/08ae28b8-d6fe-40b0-b8ce-d2a4ab5c32c8) | H 100 |

P08M (100% AI), P10M, T17, T24 and T26 (Human) didn't change and weren't sent again.

- **Sections: 10 of 10 Human** (version 4: 8). **Paragraphs: 4 of 6** (version 4: 3), one short of the bar.
- **21 of the 29 sentences got a new faithful version**; for eight the judge took none of 32. Predicted 19.
- **No new sentence changed a claim**, for either reader. The fresh ChatGPT chat, blind to the order, marked all 21 "same"; I had six with a shade moved, written down before ([plan](PLAN-V5.md)). It did mark one sentence kept from version 4 as changed: P07M-2, where "you get dizziness, palpitations" became "makes you dizzy, palpitate". Version 4's reader called that a shade and I call it broken English, so no claim counts as changed by both, but it isn't clean.
- **P06M went from Human to 48% AI** on one sentence, where "3 a.m. waking" became "waking up at 3 a.m.". In version 4 that stretch was already Human only at Low. Its last two sentences now read AI at Low.
- **P08M, the list of medical signs,** stays AI. As with K9b's parts list, a list of terms leaves the rewriter little to change.
- **How much is copied doesn't explain the two failures:** 56% and 60% of their words stand in runs of three or more from the source, against 58% to 82% in the texts that pass.

**By the rule fixed in advance** the method doesn't pass (4 of 6, needed 5), though 21 sentences got a version (needed 15), so the step was to look at what reads AI; that is the two points above. Next: [version 6](PLAN-V6.md), the same method on two whole texts it has never seen, about 600 words each.

**Limits.** These sixteen texts have now been worked on in three versions and the retries went to the sentences that had failed, so 10 of 10 is a result on known texts, not a pass rate. One reading each, and three of the passes (P07M, P12M, T18) are mostly Low. Judge and blind reader are the same ChatGPT model. Predicted: 9 of 10 sections (got 10), 4 of 6 paragraphs (got 4), 1 claim changed by my count (got 0). 20 credits used, 259 left.

## Version 4: a strong judge chooses from the same versions

| Text | Reading | Words by confidence | Source kept or near-copied |
|---|---|---|---|
| P05M | [Human](https://www.pangram.com/history/63b2f845-a668-482e-a7d2-dfb9d27a56ff) | H 74, M 29, L 9 | 47% |
| P06M | [Human](https://www.pangram.com/history/74c54d52-06b1-415b-a21b-9238fad86d0a) | H 27, M 15, L 74 | 19% |
| P07M | [100% AI](https://www.pangram.com/history/cd902828-342e-44d5-8336-a0bc71a4dcd1) | AI H 105 | 77% |
| P08M | [100% AI](https://www.pangram.com/history/4575827d-d669-4ab0-beba-26ac7eec419e) | AI H 105, L 8 | 0% |
| P10M | [Human](https://www.pangram.com/history/ccfc82b8-912c-4540-a081-1bc86fb2700f) | H 59, M 10, L 7 | 41% |
| P12M | [64% AI](https://www.pangram.com/history/3b29b796-55c4-4b55-adf1-e1f28da5770b) | Human L 48; AI M 25, L 63 | 40% |
| T17 | [Human](https://www.pangram.com/history/5bbda0ef-5226-43d8-9792-b668a5a67952) | H 71 | 48% |
| T18 | [100% AI](https://www.pangram.com/history/e9cc0b8e-3db1-48d5-bf42-2b7859400fc9) | AI L 134 | 72% |
| T19 | [Human](https://www.pangram.com/history/83084970-1e0c-411b-9ba7-f4e163e5e66a) | H 112 | 59% |
| T20 | [Human](https://www.pangram.com/history/0662af0e-d748-46a8-be5c-cc9c68501b54) | H 168 | 49% |
| T21 | [Human](https://www.pangram.com/history/7008dda4-8759-4b7c-b4c2-51d03adda0b9) | H 159 | 36% |
| T22 | [96% AI](https://www.pangram.com/history/f2836ba1-910a-4643-bba8-656f08e673d6) | AI M 50, L 16 | 72% |
| T23 | [Human](https://www.pangram.com/history/7bce77b2-597d-4a96-b5ab-5d4eb1225309) | H 135, M 14 | 36% |
| T24 | [Human](https://www.pangram.com/history/dee34958-d706-4c6f-950a-a7a093a1182a) | H 121 | 30% |
| T25 | [Human](https://www.pangram.com/history/7acb437e-e17b-4709-bd63-fd5afc5fa92a) | H 81, M 18 | 84% |
| T26 | [Human](https://www.pangram.com/history/a1c96789-1a6e-4fb3-862c-616a06e8417f) | H 102 | 0% |

The last column is the share of the text's words in sentences where the judge kept the source or took a near-copy.

- **No claim changed by both readers, in 83 sentences.** The fresh ChatGPT chat that compared every sentence blind, without knowing what the texts are for, found **none** changed in version 4 and 10 with a shade moved; in version 3 it found 17 changed and 23 with a shade. My own count, pushed before that, had 2 changed in version 4 (T21-4 and T21-5: "I'd lean toward" became "that's likely"); the chat calls both a shade. Every figure and name is right. Two sentences are broken English: "makes you … palpitate" (P07M) and "who to marry up to the elders" (T18).
- **Sections: 8 of 10 Human** (version 3: 10), seven of the eight almost wholly High. **Paragraphs: 3 of 6** (version 3: 4). Under both bars.
- **Why it fails:** in 19 sentences of 83 none of the versions was faithful, so the source stayed, and in 10 more only a near-copy was. T18, T22 and P07M, Human in version 3 and AI now, are 72% to 77% source or near-copy. But T25 is 84% and passes, so the share alone doesn't decide it. P08M, the list of medical signs, has no kept sentence at all and is still 100% AI: there the rewriter itself changes too little.
- **What it decides** (rule fixed in advance): claims kept, fewer Human, so faithful choice costs the pass. The judge's size was the reason claims shifted; the shortage of faithful versions is the reason texts now fail. Next: [version 5](PLAN-V5.md), more versions for those 29 sentences, same judge.

**Limits.** Judge and blind reader are the same ChatGPT model in separate chats, so they may share blind spots; I'm the only other reader and I knew which was which. One reading each. In my note before the checks, "In 6 of the 10 from C or A the wording is nearly the source's own" was badly put: the point was only that 29 sentences are the source or nearly so. Predicted: 2 claims changed by my count (got 2), 9 of 10 sections (got 8), 4 of 6 paragraphs (got 3), 10 sentences from B, C or the source (got 30).

## Version 3: the 9B judge compares versions side by side

| Text | Reading | Words by confidence |
|---|---|---|
| P05M | [Human](https://www.pangram.com/history/5302bbb4-324f-4eb6-91d1-e8051728c3c5) | M 39, H 75 |
| P06M | [Human](https://www.pangram.com/history/6241a6c6-7fd9-455b-8245-cf1d37e6a985) | M 39, H 42, L 50 |
| P07M | [Human](https://www.pangram.com/history/70df154e-35ed-4f9c-aac7-c9745a41decb) | H 126 |
| P08M | [100% AI](https://www.pangram.com/history/44da5ac8-72a8-43b2-89a9-91ee1134543e) | L 39, M 35, H 33 |
| P10M | [Human](https://www.pangram.com/history/3bacd687-fceb-4c8e-aee4-66d26cd44cd0) | H 75 |
| P12M | [37% AI](https://www.pangram.com/history/5251498e-e736-486d-8796-cd51c9a8e28d) | Human L 56, M 24; AI L 53 |
| T17 | [Human](https://www.pangram.com/history/3fe390a7-2585-4ff1-a5d6-0f31f05efe17) | H 66 |
| T18 | [Human](https://www.pangram.com/history/72fe82b9-c6b2-465c-8435-0ea163e082cd) | H 121 |
| T19 | [Human](https://www.pangram.com/history/ad03c7bd-028c-4ba7-808a-a5ce0fc53c9d) | H 106 |
| T20 | [Human](https://www.pangram.com/history/f1697f9d-8e16-490e-8034-b92094048fcb) | H 164 |
| T21 | [Human](https://www.pangram.com/history/fdac56c9-842c-40a3-a205-15c8180314a5) | H 166 |
| T22 | [Human](https://www.pangram.com/history/a921824f-2be7-4b36-82bf-c5fff8e7ccb5) | L 71 |
| T23 | [Human](https://www.pangram.com/history/3afb85e3-37a4-47cc-a4da-c816cde6c699) | H 135, M 6, L 14 |
| T24 | [Human](https://www.pangram.com/history/8e5dc242-4ea1-40c4-a598-0d869ee149f7) | H 125 |
| T25 | [Human](https://www.pangram.com/history/bdf2ae3c-057a-4167-9418-1f244edb0702) | H 104 |
| T26 | [Human](https://www.pangram.com/history/b1da5801-ec05-48da-ac97-cde752adda48) | H 105 |

- **Sections: 10 of 10 Human**, nine of them all or nearly all High (version 2.1: 9 of 10). All sections, sources too, have straight apostrophes, and three of the sources pass with those alone.
- **Unseen paragraphs: 4 of 6 Human**, under the bar of 5. P08M, a list of medical signs, stays 100% AI: a list of terms leaves the rewriter little to change, as with K9b's parts list. P12M is 37% AI.
- **Claims changed: 5 in the 34 sentences of the paragraphs and 9 in the 49 of the sections**, by one reader who knew which side was which. The list was pushed before the checks ([plan](PLAN.md)). Every figure and name is right. Version 2.1 had 8 in 126. The two counts come from different sessions, so the direction is safer than the size.
- **Where the faithful version went**, for the 13 sentences:
  - offered and passed over in nine. For "I don't think activism *alone* will ever get the village back" five offered versions kept "alone"; the judge took one without it.
  - refused by the word rules in one: "some people" for "a few people" (P07M).
  - never written, near enough, in three (T20's first sentence, T21's "I'd lean toward shadow", T23's wound going underground).

So picking side by side makes the text pass better and the meaning drift more: with the hints from its own mistakes taken out, the small judge goes for the smoother sentence.

## Version 2 on two texts it hadn't seen

| Text | Reading | Words by confidence |
|---|---|---|
| K3b | [Human](https://www.pangram.com/history/f09f4e85-9a21-40b5-9ade-532188087c94) | H 618, M 147, L 88 |
| K5b | [Human](https://www.pangram.com/history/e4ec7ab4-e4a7-4780-9b5c-cabcba685663) | H 369, L 5 |

K3b is a review of a bicycle light, 802 words, full of figures; K5b a reply to a complaint, 401 words. Every figure, name, sign and unit is right in both. The shifts:

1. "about another two hours" became "another two hours".
2. "a few other lights" became "a couple of other lights" (three follow).
3. "a couple of hundred lumens" became "a few hundred lumens".
4. "the quoted run-time is 3 hours 15 minutes" became "is good for three hours and 15 minutes", without saying it's the maker's figure. The sentence before does say so.
5. "this need not have prevented us from agreeing" became "this did not necessarily mean that we were not able to agree".

This is Claude's own comparison, and Claude knew which text was which. Nobody has checked it blind.

**How it works:** one source sentence at a time. The rewriter offers versions until one gets through plain code (figures, names, the text's own terms, signs, small words such as "most" and "may", no near-copy) and then the judge. 214 versions for 60 sentences, about 48 seconds a sentence on the laptop.

## Version 2.1: Joel's ten sections and two product texts

| Text | Reading | Words by confidence |
|---|---|---|
| T17 | [Human](https://www.pangram.com/history/ca0f2ca3-aef0-4856-bc81-70446755c09d) | H 71, M 3 |
| T18 | [Human](https://www.pangram.com/history/f3107d0d-2cd5-4aaa-a72d-620ceefadb0a) | H 137 |
| T19 | [Human](https://www.pangram.com/history/3f445c80-de29-4da2-b977-7bcd12ee80e6) | H 51, M 15, L 48 |
| T20 | [Human](https://www.pangram.com/history/76bce194-bee6-4f93-90ac-c60aeb040ee1) | H 147, M 11 |
| T21 | [Human](https://www.pangram.com/history/45fdd2bf-576e-45d0-8972-330fb79eea4e) | H 176 |
| T22 | [19% AI](https://www.pangram.com/history/05cafedd-97a6-45bd-8706-75db457081b3) | both windows Human L, 71 |
| T23 | [Human](https://www.pangram.com/history/1e481f30-35ce-4c0c-98e6-df9974c7831f) | H 108, M 19, L 17 |
| T24 | [Human](https://www.pangram.com/history/0a5b6319-a196-4203-b13b-b327e66edb17) | H 89, M 29 |
| T25 | [Human](https://www.pangram.com/history/e6e6e8ff-5533-4254-932f-643c50a08912) | H 58, M 27, L 19 |
| T26 | [Human](https://www.pangram.com/history/a65c3fbb-3ae9-467c-b803-e7f7d024b16c) | L 98 |
| K3a | [Human](https://www.pangram.com/history/ada59891-af98-4932-b518-34a1045ca584) | H 661, M 143, L 29 |
| K9b | [63% AI](https://www.pangram.com/history/35c235f9-5473-43f2-8427-54cc7760fc73) | AI H 92, M 69, L 150; Human M 23, L 168 |

- **Nine of ten sections Human**, seven of them mostly High. T22's page says "AI Detected", 19%, although both its windows say Human at Low.
- **K3a, 790 words, went from 33% AI in version 1 to 100% Human** once near-copies were refused.
- **K9b, a bicycle's specification sheet, fails**: 63% AI, all of it in the first two thirds, a run of parts and sizes.
- **Eight claims changed in 126 sentences**, six of them in the 47 sentences of T17 to T25. The counts were written down before the checks ([plan](PLAN.md)). Every figure and name is right in all twelve.

**The judge is what fails, not the rewriter.** For all six the rewriter had written a version that kept the claim, though for one of them only near-copies. For "I'm not saying RC's path is wrong", the judge refused "Just to be clear, I'm not saying that RC's choice is wrong" (0.205, limit 0.20) and took "I'm not saying that it's wrong for RC" (0.12).

**Side by side it does better.** Asked to compare all versions of a sentence, say what each changes and name the best or none, the same model got four of its six wrong picks right and refused a fifth. Two hints in that prompt came from those very mistakes, so version 3 is tested without them, on six paragraphs it hasn't seen and then on the ten sections.

## Version 1, and why it wasn't enough

| Text | Reading | Words by confidence |
|---|---|---|
| T17 | [Human](https://www.pangram.com/history/9a9e80bd-ba11-475f-8e62-2368c3300019) | M 13, H 29, M 25 |
| T18 | [Human](https://www.pangram.com/history/2d347ace-438c-43cd-bfba-700f4dca65cf) | H 143 |
| T19 | [Human](https://www.pangram.com/history/5f2ad1f8-fdff-423d-8986-0f9283d76774) | H 112 |
| T20 | [Human](https://www.pangram.com/history/81fe4cb1-f1ba-4c7e-a72c-5bc0ada91a3b) | H 148, L 11 |
| T21 | [Human](https://www.pangram.com/history/2c497780-3171-4718-98fb-645a36591c30) | H 98, M 22, L 54 |
| T22 | [76% AI](https://www.pangram.com/history/a374da8c-45cd-4be0-aa3b-b37c7f4267f4) | Human L 15; AI L 53 |
| T23 | [Human](https://www.pangram.com/history/ab5b9a26-7810-4da8-aa68-d2373e7106b9) | M 29, H 91, L 37 |
| T24 | [Human](https://www.pangram.com/history/82719905-defe-4f9c-9c89-deae3068e124) | H 85, M 26 |
| T25 | [Human](https://www.pangram.com/history/3b529f87-86f6-4697-9f05-2874e290652b) | M 96 |
| T26 | [Human](https://www.pangram.com/history/8ab32fab-2ac5-4934-b5ac-81987cfd7dba) | L 92 |
| K3a | [33% AI](https://www.pangram.com/history/32ec9099-56cf-434d-9c13-7da014637f0f) | Human H 214, M 150, L 201; AI L 229, H 24 |

Nine of ten sections Human, but about five claims shifted ("most cultures" to "almost every culture", "learn early" to "are taught", "I'd lean toward shadow" to "I would say that's shadow", "undermine" to "have taken away", "let somebody pressure you" to "someone tries to pressure you"). One pass at temperature 0.6 had done as well last night. Two causes:

- **The judge prefers near-copies.** 38 of the 80 sentences it accepted were at least 75% the source's own words. In K3a the AI windows are 85% copied wording, the High ones 58%. Once a source sentence was put back, the rewriter copied the rest.
- **It doesn't see small words go.** On 28 hand-labelled versions it hadn't been tuned on it caught all 13 changed ones, but the slips above scored as low as good versions. Allowed to think first it did notice them, at almost three minutes a sentence and without reaching a verdict. A list of words in plain code catches most of them for nothing.

## The apostrophes: a flaw in last night's test

Eight of the ten sections have curly apostrophes and the rewriter types straight ones. With nothing else changed:

| Text | Reading | Words by confidence |
|---|---|---|
| T24 source as it was, again | [100% AI](https://www.pangram.com/history/34e87acc-3864-4dd1-8d2b-cd94e848ef00) | L 88, M 23 |
| T17 straight | [Human](https://www.pangram.com/history/718ca2ee-33c6-4745-9dd5-f123e6f9f767) | M 12, H 32, L 26 |
| T18 straight | [100% AI](https://www.pangram.com/history/10321418-cd81-41e9-87b4-8754f0c15040) | L 125, M 14 |
| T19 straight | [100% AI](https://www.pangram.com/history/4b0ec861-c009-42c4-abac-20ac7aaaa558) | L 14, M 30, H 60 |
| T20 straight | [83% AI](https://www.pangram.com/history/92366f38-f131-458d-bc65-896067c276db) | Human L 42; AI L 116 |
| T21 straight | [45% AI](https://www.pangram.com/history/58edb514-f891-4ff5-8edc-6421575aad87) | Human M 37, L 46; AI L 74 |
| T23 straight | [100% AI](https://www.pangram.com/history/ab5cc9ad-51df-4a2c-802c-1c6a84955f2b) | L 140 |
| T24 straight | [Human](https://www.pangram.com/history/233994ba-817f-4e77-bd44-5ef2abf8ec29) | H 33, M 36, L 42 |
| T25 straight | [Human](https://www.pangram.com/history/3224a13c-6680-49c7-9952-38b8920bd68b) | L 96 |
| T19 HIP 1.0, curly | [Human](https://www.pangram.com/history/7ade903a-d769-488e-89df-9c7a5acc995d) | H 133 |
| T20 HIP 1.0, curly | [Human](https://www.pangram.com/history/ed931691-5215-45db-9c53-c58984c40c63) | H 171, M 11 |
| T23 HIP 1.0, curly | [Human](https://www.pangram.com/history/ae95f08a-e74c-470d-94e0-e1c6d1f88993) | H 136 |
| nibbana section straight | [Human](https://www.pangram.com/history/710be297-3971-47cf-8b84-28151333c4c6) | L 141, M 69, H 21 |

- **Straight apostrophes alone turn 3 of the ten sections Human** (T17, T24, T25). T24 as it was read 100% AI a second time, so this isn't noise.
- **They don't explain the rewriter.** Its rewrites with curly quotes put in still read Human, nearly all High.
- **They don't explain Phrasly** on Joel's nibbāna section: straight quotes alone left it mostly Low, and Phrasly's versions were all High.
- From now on both sides of a comparison use the same quotes. The pairs of [wave 29](../pairs-wave29-20261223/RESULTS.md) already did.
- For his articles, straight quotes might clear some borderline paragraphs without a word changed. It is a quirk of this release and could be gone in the next.

## Limits

One run and one reading each. K3a, K3b, K5b and K9b were written by ChatGPT models. Pangram only, as Joel wants for now. The adapter is for tests: its authors ask that it not be used to get round authorship checks.

At 02:30 UTC, during version 1, the laptop ran short of memory with both models loaded and its system closed the Claude app, which restarted by itself. Runs now go in a unit capped at 12 GB, with weights left on disk (`--no-repack`) and a guard that stops both models when less than 3.5 GB is free.

## Predictions

Judge on the measuring sections: 8 in 10 expected, 13 of 13 got. Sections, first guess 9 of 10 Human: got 9; the later guess that T17, T21, T24 and T25 would read AI was wrong, and T22, expected Human, read AI. K3a, a third AI: got 33%. Apostrophes, first half: T24 right both ways; of the other four, one was expected to turn Human and two did; T26 from the checker was expected to read AI and read Human. Second half: T21 expected Human, got 45% AI; the nibbāna section expected mostly High, stayed Low. Version 2: K3b under 10% AI and K5b Human expected, both got; two claims changed expected, five counted. Version 2.1: 9 of 10 sections expected and got; K3a Human expected and got; K9b Human expected, got 63% AI; three changed claims expected, eight counted. Version 3: 5 of 6 paragraphs and 9 of 10 sections expected, got 4 and 10; two and three changed claims expected, five and nine counted.
