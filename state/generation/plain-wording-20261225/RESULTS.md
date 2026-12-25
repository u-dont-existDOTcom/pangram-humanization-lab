# ChatGPT's own texts with nothing added: a third of short passages pass, no whole text does (25 December 2026, 20:23 to 20:52 UTC)

[Plan and predictions](PLAN.md); texts in `checks1.json`, `checks2.json`, `checks3.json`. Pangram 4.2, web app, one check each, 35 checks, about 102 credits. "A" is variant A, our trained 4B rewriter, at temperature 1.0, one try, nothing chosen. No point was added to any text.

## The four whole texts, two paragraphs at a time

| Text | Passages by themselves | Put back together |
|---|---|---|
| N1, electricity bill | [Human](https://www.pangram.com/history/b3f4ee5a-db30-4247-9f9b-eba55f9c651c), [Human](https://www.pangram.com/history/9a4d8dc8-6a93-4476-bf8d-b05325441f77), [Human](https://www.pangram.com/history/0623e52d-ab90-4ced-b9ae-1b50404c62d2), [AI](https://www.pangram.com/history/271ba3a6-97f7-40dc-8847-817f76a3d1e0) | [100% AI](https://www.pangram.com/history/bb98f78b-0d9e-4907-8ec7-ffc6699e220d) |
| N2, noise-cancelling headphones | [AI](https://www.pangram.com/history/b275903e-c3db-4e63-9ec5-bb8a609ba67c), [Human](https://www.pangram.com/history/477f3d8e-cb72-46df-99b2-044d0ad9a495), [Human](https://www.pangram.com/history/72c6c437-df14-4ae8-8158-86434465ba50), [AI](https://www.pangram.com/history/bae3fe33-40d0-4f8d-95da-2a93383aed00) | [100% AI](https://www.pangram.com/history/f4aa9d63-567c-4004-94d7-1dd8579dfb46) |
| N3, Porto | [AI](https://www.pangram.com/history/c2a87301-b858-430e-ae55-3f46649a7389), [AI](https://www.pangram.com/history/bce53167-2ac7-43ba-93ce-b7af718eb2f0), [AI](https://www.pangram.com/history/15dff73f-23c3-445a-bdb9-e13a2aff3958) | [100% AI](https://www.pangram.com/history/ee35c8d8-7a91-4aba-81df-3095530222be) |
| N4, too many meetings | [AI](https://www.pangram.com/history/4ece525e-0157-4228-9f97-1d1aec18d240), [AI](https://www.pangram.com/history/ffa06807-b502-44cf-a8f0-acbb08b6efcf), [AI](https://www.pangram.com/history/dd879743-5455-49bd-9deb-96ae21139aec), [AI](https://www.pangram.com/history/1bf94fae-7793-45be-85ac-9c7c573f9ffb) | [100% AI](https://www.pangram.com/history/6d6dd3d3-23cc-421b-9b25-a6e9ff36d4a8) |

**5 of 15 passages Human, 0 of 4 whole texts.** Predicted: 5 of 16, and none.

- **A text a model thought up can pass with nothing added,** by our own rewriter too. The explanation withdrawn today (content decides) is wrong by this as well.
- **Passing pieces don't add up.** Three quarters of N1 read Human piece by piece, and the whole reads 100% AI. A longer text shows Pangram more, and one failing piece may be enough; which of the two it is isn't separated here.
- **The kind of text matters:** electricity 3 of 4, headphones 2 of 4, meetings 0 of 4, Porto 0 of 3.
- **The headphones passages keep what they say** (one invented heading, one invented remark). **The electricity ones don't:** the first opens on an invented "Hot summer days?" and says a sentence that makes no sense; "often account for a large portion" became "most households consume the bulk".

## A general model saying it plainly: 0 of 3

Claude said two passages of N1 again in plain words, every point kept, after reading how WriteHuman does it: [AI](https://www.pangram.com/history/67c58262-96ce-4b81-b814-54c7797f544c), [AI](https://www.pangram.com/history/9be3817e-9908-499f-8b8d-4977007a06f2). A third try, reasoning from the reader's side as Joel does: [AI](https://www.pangram.com/history/870e8e32-26e2-4043-9577-7bc9076f89d5). A on the two plain ones: [AI](https://www.pangram.com/history/f55c57a8-f1d3-4ed8-9f9e-8852b5f39e93), [Human, High](https://www.pangram.com/history/a3e61ef8-908c-4cc6-be23-3ccf3b8e8581). General models are now at 1 of 33 on 4.2. ChatGPT's passages as they were: [AI](https://www.pangram.com/history/968bc44e-01bf-42ec-b814-e24ee1bbd3c4), [AI](https://www.pangram.com/history/09a79c96-12cd-424b-bd3d-b8c7dcec15a9).

## What ours does that WriteHuman doesn't

WriteHuman was read on five texts, all Human on 4.2. It drops ChatGPT's figures of speech, packed phrases and slogans and says the same points in flat, slightly loose everyday sentences, in nearly the same order. Ours swaps an ornament for another: on Porto it wrote "swathed in melted cheese", boats that "bob", "sweeping views" and "a magical finish". That is Claude's reading, not a measurement.

**A likely reason, from the pairs.** The AI side of our pairs was a person's post reworded under strict rules, and Pangram calls that AI-Assisted, not AI Generated (0 of 10). So the rewriter never saw ChatGPT's ornaments beside a person's plain sentence. When GPT-6 Luna is asked instead to write the same kind of post up as a polished article, nothing added, the result reads "AI Detected" six times of six, 63 to 78% AI by Pangram's score, mostly at Low confidence ([1](https://www.pangram.com/history/0a9c6417-bff8-4a14-a17c-bf1619514a61), [2](https://www.pangram.com/history/2f181ee2-2bf0-4049-b444-f0c921409126), [3](https://www.pangram.com/history/0992abbe-8f9c-45f7-be35-84748f99b041), [4](https://www.pangram.com/history/ced8d106-72fc-4d89-8499-1d0d4b6dafb2), [5](https://www.pangram.com/history/fd5c35de-8e22-4934-b8a5-f1e60ac73f9d), [6](https://www.pangram.com/history/f6a8a612-fbe0-4dfe-b510-4e9750b56491)). Pairs made that way are closer to what fails, though not all the way there. Whether training on them helps isn't known.

## Joel's offer, 20:26 UTC

"give me any texts you can't pass i can pass them without adding anything, or idk if that would help the training or what is the exact stubmling block". He was given two paragraphs, both 100% AI as they stand and inside passages A failed on: [the cost of meetings](https://www.pangram.com/history/154ac975-81fe-4baa-b04e-ef2926b7f38c) (N4, third paragraph) and [lunch in Ribeira](https://www.pangram.com/history/e291ae87-0396-4957-96e6-0076b7ce68c8) (N3, third paragraph). His versions are to be read beside A's, sentence by sentence.

Of his own earlier rewrites, 116 are heavily changed (19,440 words) and 87 share under half their wording with what they replaced (15,317 words). No training run of this lab has used them. What they replaced was often written by Claude, and Claude's text isn't used for training, so the AI side would have to be made new.

## Next

1. His two paragraphs, when they come.
2. The same posts written up as polished articles for the AI side, his own rewrites added, one more run of the 4B, and the same test: N1 to N4 whole. About $5 on the OpenAI key (needs his yes: $7.89 of the $8 is spent) and about $1 of the Vast credit he has already put in.
