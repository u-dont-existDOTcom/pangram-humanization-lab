# The sentence checker without Claude: long texts pass 4.2, but some claims still shift (24 December 2026)

[Plan, amendments and predictions](PLAN.md), [readings](results.json), texts in the `batch-*.json` files. Joel, 01:18 UTC: "yes begin work as you stated". Everything ran on his laptop with two open models: the published 4B rewriter (HIP) and Qwen3.5-9B as the judge. No training, nothing for an article.

**Where it stands at 06:40 UTC:** version 2 and 2.1 turn AI text of up to 808 words into text Pangram 4.2 calls 100% Human: 12 of 14 texts that read AI before, or 9 of 11 without the three that straight apostrophes alone turn Human. Claude wrote and chose nothing. **Claims still shift, 13 in 186 sentences by Claude's count besides some fifteen slighter ones, mostly in Joel's conversational lines, so step 1 isn't passed.** The rewriter nearly always offers a version that keeps the claim; the small judge picks the wrong one. Shown all versions side by side it picks better. Version 3, built on that, is running.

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

Judge on the measuring sections: 8 in 10 expected, 13 of 13 got. Sections, first guess 9 of 10 Human: got 9; the later guess that T17, T21, T24 and T25 would read AI was wrong, and T22, expected Human, read AI. K3a, a third AI: got 33%. Apostrophes, first half: T24 right both ways; of the other four, one was expected to turn Human and two did; T26 from the checker was expected to read AI and read Human. Second half: T21 expected Human, got 45% AI; the nibbāna section expected mostly High, stayed Low. Version 2: K3b under 10% AI and K5b Human expected, both got; two claims changed expected, five counted. Version 2.1: 9 of 10 sections expected and got; K3a Human expected and got; K9b Human expected, got 63% AI; three changed claims expected, eight counted.
