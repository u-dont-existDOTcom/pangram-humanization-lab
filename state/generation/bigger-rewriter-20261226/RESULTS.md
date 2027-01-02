# Is the direction right? The answers (26 December 2026)

**Before planning a test: [what has been tried already](TRIED.md).**

[Plan, written before the results](PLAN.md). Pangram 4.2, web app, one check each.

## 1. The rounds work: 14 of 61 passages Human before them, 26 of 61 after

The rewriter before any round (number 20) and after the last one (number 47) on the same 61 passages of 106 to 241 words, from 16 texts by six models. One try each, nothing chosen.

| | Before the rounds | After the rounds |
|---|---|---|
| Fully Human | **14 of 61** | **26 of 61** |
| Mean Human share | 25% | 49% |
| Claims different a passage (strict check) | 6.9 | **3.9** |
| Broken places a passage | 1.4 | 1.7 |

19 passages pass only after the rounds, 7 only before (one-sided p 0.014). By the plan (at least 8 more), the rounds go on. **They bettered passing and facts together.** Passages that pass are no less faithful than those that don't (3.7 against 4.1 claims).

By kind, after the rounds: ordinary questions to ChatGPT 9 of 15 (before: 9 of 15), case study 3 of 4, workplace report 2 of 4, technical explainer 2 of 4, how-to 6 of 13, science 1 of 3, opinion 3 of 12, argumentative essay 0 of 3, research explainer 0 of 3. By the model that wrote the source: GPT-6.1 Sol 7 of 12, DeepSeek 2 of 4, Grok 3 of 9, Gemini 4 of 16, Claude Sonnet 1 of 5.

**Choosing the best of 32 tries adds nothing.** The fifteen ordinary passages: 8 of 15 at noon with the best of 32 by our detectors, 9 of 15 now with one try. So the 8 against 5 of noon was no proof of progress; this comparison is.

## 2. The bigger detector can't lead: 0.52 to 0.61 at telling passes from fails

0.50 is a coin toss. Trained on everything our rewriters wrote, it knows our rewriters' fingerprint and not what Pangram sees; it calls number 47 worse than number 20, and Pangram says the opposite. The same goes for our small detectors that were trained again after every round:

| Detector | tells 20's passes from fails | 47's |
|---|---|---|
| the first one, never retrained | 0.63 | 0.52 |
| the six retrained ones, one per round | 0.56 to 0.61 | 0.33 to 0.42 |
| the bigger one | 0.57 | 0.49 |

(Over half Human counts as a pass here.) So **retraining the detector on our own rewriter every round was the wrong part of the method**. What helped was the first detector, which had seen people's texts, ChatGPT's and one early rewriter's, and by now it gives nearly everything from number 47 a person's score. The third arm of the plan (best of 32 by the bigger detector) was stopped after 9 of 61 checks: with a coin toss for a judge it could show nothing.

## 3. The 4B isn't too small: the 14B passes 13 of 61

Qwen3-14B-Base, the same recipe and the same 8,003 pairs, no rounds, one try each, read at 17:20 to 17:31 UTC:

| | Number 20 (4B, no rounds) | 14B, no rounds | Number 47 (4B, after the rounds) |
|---|---|---|---|
| Fully Human | 14 of 61 | **13 of 61** | 26 of 61 |
| Mean Human share | 25% | 26% | 49% |

Against number 20: 8 passages only the 14B passes, 9 only number 20 (a tie). Against number 47: 3 and 16 (p 0.002). By the plan (at least 8 more, or a third fewer claims) size alone brings nothing; the only check there is for its claims is the open model's below, 1.7 against 1.9 for number 20, so no difference there either. **The rounds are what helps, and they go on from number 47.**

The 14B's readings: N1: 0 [AI](https://www.pangram.com/history/264ac092-8389-48a5-8b80-017382c7eea8), 1 [AI](https://www.pangram.com/history/00da021c-7b7a-4c95-b0e6-a6ba5af0d96e), 2 [Human](https://www.pangram.com/history/e21882d8-82bf-407d-a9aa-d0e720bd431a), 3 [AI](https://www.pangram.com/history/be038571-7485-4ce7-af13-69aeca0a4703); N2: 0 [AI](https://www.pangram.com/history/dbf1313f-f15f-478f-9ab7-2d2dde60e67e), 1 [64%](https://www.pangram.com/history/0ec3b185-7f92-48da-af2d-84f9bdba41da), 2 [Human](https://www.pangram.com/history/39ff6904-0e2c-48c3-a516-1b3d93748c7a), 3 [AI](https://www.pangram.com/history/4e436182-fbde-4f4c-9d7e-0d184cb5fe86); N3: 0 [38%](https://www.pangram.com/history/4bf8aafb-3d8c-419b-9477-44cbe2f0abfa), 1 [AI](https://www.pangram.com/history/cd9e00b5-6894-49fb-8773-6eff204e7deb), 2 [AI](https://www.pangram.com/history/afcdd965-6e29-4c0c-ac9f-797492bffa0f); N4: 0 [AI](https://www.pangram.com/history/64e31ef4-a637-4a24-95e7-fc54ab3a8b33), 1 [71%](https://www.pangram.com/history/054ed607-d203-4401-8ba6-da84891d8887), 2 [AI](https://www.pangram.com/history/3d23dc2a-159b-45e5-b0de-68fe930fa68a), 3 [Human](https://www.pangram.com/history/8e3e1b70-54be-41c4-b7a3-e21e5b8d3abf); B003: 0 [AI](https://www.pangram.com/history/76d396e5-fedd-415e-867e-ad414644563b), 1 [AI](https://www.pangram.com/history/8f768c87-f402-4dc3-a0c3-a19862def5fe), 2 [AI](https://www.pangram.com/history/fa4d37d0-4a51-4aa9-9393-f42c9716cb0b); B007: 0 [AI](https://www.pangram.com/history/29f2d7d1-5fd8-4df6-a299-2f750f67b581), 1 [AI](https://www.pangram.com/history/b44e23c3-3d30-4a6b-8fe1-ad637936a5a0), 2 [AI](https://www.pangram.com/history/07f5a8bf-87af-439f-aa88-7dfb00778e41), 3 [Human](https://www.pangram.com/history/757842bc-361d-4815-80bf-f135f0128748); B014: 0 [Human](https://www.pangram.com/history/07ced682-8ee4-4668-bd1d-3cc3dde1d9ca), 1 [AI](https://www.pangram.com/history/5dfd6ca9-342b-45be-a3ba-e1102e6cb0a2), 2 [AI](https://www.pangram.com/history/1ccb2cda-6a6f-4b0e-8d6c-237d53182068), 3 [62%](https://www.pangram.com/history/b9b6cfdb-20ae-4349-bac1-0bf105adcf62); B018: 0 [AI](https://www.pangram.com/history/9532fc90-5d97-48b0-9ca7-4ba55137838b), 1 [AI](https://www.pangram.com/history/681462cb-ca4e-49cf-854f-91cfc9d71de5), 2 [AI](https://www.pangram.com/history/3c635f31-a4c4-40f9-9e06-905300b06b38), 3 [AI](https://www.pangram.com/history/c47e33e0-8676-4c77-b70c-47ca6bfb2fcf); B019: 0 [AI](https://www.pangram.com/history/81ef91a9-b41a-45a4-8fd9-5b8c3d77a8c3), 1 [AI](https://www.pangram.com/history/163fe7d3-c54e-4f5c-890d-d8bf569f320f), 2 [AI](https://www.pangram.com/history/81cd22aa-ef88-4180-99b2-6cdd3c325faa), 3 [AI](https://www.pangram.com/history/3401bcb4-df10-4626-9181-bcbd89621608), 4 [68%](https://www.pangram.com/history/11bf97c3-7daf-430e-a383-f7556098438e); B020: 0 [AI](https://www.pangram.com/history/4b32a24d-ad68-4083-867b-f79dca960c6e), 1 [AI](https://www.pangram.com/history/ddf3bc5f-1d20-4a78-8af6-6a71f4097091), 2 [AI](https://www.pangram.com/history/5db523e5-074d-4015-8e63-2df6b3f99b20); B027: 0 [AI](https://www.pangram.com/history/ab9eb665-35e6-4c8c-9f22-1575e602a625), 1 [Human](https://www.pangram.com/history/cff0a3c6-76da-4cca-9c89-d7e0d2452030), 2 [AI](https://www.pangram.com/history/aed281a6-677e-48ac-9579-0fd679368d2b); B031: 0 [AI](https://www.pangram.com/history/100e63d8-b812-4955-bdbe-8337aaecbe09), 1 [AI](https://www.pangram.com/history/cf1da136-68d3-4169-b8ac-c268864d851c), 2 [AI](https://www.pangram.com/history/37f2883b-5a89-4167-8b12-c85dd94d417b); B036: 0 [AI](https://www.pangram.com/history/dd9a12c6-7966-496c-8e23-add10741b900), 1 [AI](https://www.pangram.com/history/f0402b25-1a62-4477-8008-518ffae27405), 2 [Human](https://www.pangram.com/history/be75dc07-1282-41f5-8c86-80f8fc29670e), 3 [AI](https://www.pangram.com/history/23ea0210-fde2-4d5d-88d8-dae101a856ab); B041: 0 [Human](https://www.pangram.com/history/b8d82744-4aa2-40c8-aa23-a258c71a3c12), 1 [AI](https://www.pangram.com/history/6a9c9f64-4775-465c-a1b2-dbcab11d0e5c), 2 [AI](https://www.pangram.com/history/2a79aac9-7c14-48ad-b731-408d14549f45), 3 [AI](https://www.pangram.com/history/55f5e5e8-d21c-4e25-bbd7-fb21fcbcbb2c); B042: 0 [Human](https://www.pangram.com/history/6fd14bcf-2b5d-4e20-a49b-13cce26d7543), 1 [Human](https://www.pangram.com/history/d5ca7f42-94d9-4496-94a5-ab7b6c477b4f), 2 [Human](https://www.pangram.com/history/7b931fe5-22df-486a-92bf-835fab9bacbc), 3 [AI](https://www.pangram.com/history/a3eae87c-e6c2-4508-9880-75ed54cddff3); B045: 0 [Human](https://www.pangram.com/history/3459edab-89b8-4481-bc69-c10c0789918c), 1 [AI](https://www.pangram.com/history/db819bb4-3f1f-4808-bc8d-a4eb300921fb), 2 [AI](https://www.pangram.com/history/6d5058f7-7138-4266-96a4-6a48ce1cd957), 3 [Human](https://www.pangram.com/history/09fd055a-b4de-4305-b84a-6ef54ba7200d), 4 [AI](https://www.pangram.com/history/1d25fb2c-d60c-4af3-b92d-e76ef108cf63).

## What the commercial tools do with the facts

The same strict check on twenty rewrites from HumanizerEval's December test, ten inputs, whose results on 4.2 are known ([wave 27](../emulate-wave27-20261223/RESULTS-AB.md)): **WriteHuman 23.9 claims different a text (all 10 Human), Emulate 23.0 (9 of 10 Human)**, of 465 to 568 words each; about 13 of them are left out. Ours at the same length: 8.6. The check is strict and counts too much for everybody (it called one point missing that was there), so what counts is the comparison. The texts carry no licence and stay on Joel's laptop.

## New pairs: the AI side as ChatGPT writes it by itself

Until now the AI side was a person's text reworded, sentence by sentence. `notes.py` makes bare notes of a person's text and lets ChatGPT write its own article from a request and those notes: 3% copied instead of 13%, its own order. On Pangram nine of them read AI, none of them Human: 6 AI Assisted, 3 AI Detected ([94% AI](https://www.pangram.com/history/fef0f0e2-21d6-4b27-aa58-c80db2d208d8) for general advice; accounts of somebody's own case read Assisted). So general subjects are what our pairs lack. New people's texts for that: the openly licensed part of Common Crawl ([Common Pile](https://huggingface.co/datasets/common-pile/cccc_filtered)), dated before 30 November 2022, 97,000 different ones gathered, sorted by kind by GPT-6 Luna (`gather.py`, `pool.py`, `kinds.py`).

## Next

1. A detector that isn't trained on our rewriter: many more people's texts of every kind, against ChatGPT's texts in many dresses (from nothing, from notes, "make it sound human", casual, simple English, `aiside.py`).
2. Rounds against that one, never retrained on the rewriter it leads, from the better of the 4B and the 14B.
3. The measure after every few rounds: the same 61 passages, one try each. Whole texts can only pass when nearly every passage does, since small traces add up ([why](../polished-pairs-20261226/WHY-WHOLE-TEXTS-FAIL.md)).

## Every reading

| Passage | Before the rounds | After the rounds |
|---|---|---|
| N1.0 | [Human](https://www.pangram.com/history/c0f2e923-36f8-4df5-8fa9-b603d17ffb98) | [Human](https://www.pangram.com/history/1b7f935c-9d88-4b7d-9629-588c43cc8dd2) |
| N1.1 | [AI](https://www.pangram.com/history/be2547ec-7dbd-40be-a247-76a5eb954c55) | [AI](https://www.pangram.com/history/45595a3f-f74c-4b87-860c-c4e9137e1a8a) |
| N1.2 | [Human](https://www.pangram.com/history/16a7c70c-d762-4733-a7a7-04342eb3f111) | [Human](https://www.pangram.com/history/fc3ecbc9-9591-4714-a9cc-915c65e8e808) |
| N1.3 | [AI](https://www.pangram.com/history/aa082d25-592b-42c9-adfd-2f1873b21156) | [52% Human](https://www.pangram.com/history/280e12aa-4dfa-4cec-b35e-67c5f33ca9b5) |
| N2.0 | [Human](https://www.pangram.com/history/1fcb9a47-8907-4819-89b1-8eb86fc7d340) | [Human](https://www.pangram.com/history/e359cd7f-ad6e-445e-93cb-3ffa509df86b) |
| N2.1 | [Human](https://www.pangram.com/history/70268a2d-46a6-4477-bfa0-653a2c15acbe) | [Human](https://www.pangram.com/history/155e3e88-a32b-467c-9225-8b9325588db7) |
| N2.2 | [Human](https://www.pangram.com/history/e6e5c4cc-6547-46ef-9c68-dde9228f2138) | [Human](https://www.pangram.com/history/beda6eb6-1dcc-47cb-b617-2142db5a5094) |
| N2.3 | [Human](https://www.pangram.com/history/55ac30fb-a82c-4f33-bfd4-230a7c77d311) | [40% Human](https://www.pangram.com/history/badea3ab-d4db-41aa-8d1f-b0d73a8a9a96) |
| N3.0 | [Human](https://www.pangram.com/history/f0a56f2f-00d8-4cc5-ba6b-01d0685990a3) | [AI](https://www.pangram.com/history/e74a99f2-b10a-4961-9585-9bf55cadd460) |
| N3.1 | [AI](https://www.pangram.com/history/1198c973-e1bc-42b5-bacb-4f35548cd082) | [AI](https://www.pangram.com/history/f3fc29a2-a057-4243-a29c-f2a692434348) |
| N3.2 | [AI](https://www.pangram.com/history/ee0d18e3-0ad0-4a33-b0e1-48e12e414cbd) | [AI](https://www.pangram.com/history/dec05c6a-c989-49b8-8a4c-087ef838e48f) |
| N4.0 | [AI](https://www.pangram.com/history/39d73e1b-461d-4db4-83b1-4961dfb74c2b) | [Human](https://www.pangram.com/history/a803fcad-ebd2-4de5-b444-547ef42e3672) |
| N4.1 | [Human](https://www.pangram.com/history/0e977780-80ce-4d11-8689-c640f3177f4a) | [Human](https://www.pangram.com/history/d5e74652-7e88-4390-8612-273b24119aef) |
| N4.2 | [AI](https://www.pangram.com/history/23d3629f-55ba-47d2-89a1-552e40f7d9ac) | [Human](https://www.pangram.com/history/15eaff31-d92a-428a-a167-474b92e1dd65) |
| N4.3 | [Human](https://www.pangram.com/history/4ddc2739-4e96-40cd-89df-b3ebc682965f) | [Human](https://www.pangram.com/history/e5d55479-2f74-43bc-9456-cf4d39e6c20f) |
| B003.0 | [AI](https://www.pangram.com/history/4fa6fd77-f2b8-452c-93e9-c9c3d41c3449) | [AI](https://www.pangram.com/history/a14e8cc2-f064-49b1-9531-43b02b312420) |
| B003.1 | [AI](https://www.pangram.com/history/8defeac1-3192-493a-a9a2-d1434a15b713) | [AI](https://www.pangram.com/history/fa9fbac4-0eba-4b41-b9b7-8a727c166e84) |
| B003.2 | [AI](https://www.pangram.com/history/092c2696-abf2-4b53-a1dd-64efe1ea6cfc) | [AI](https://www.pangram.com/history/68743d20-a686-4544-b8d3-51084a137c0c) |
| B007.0 | [AI](https://www.pangram.com/history/f45630a4-dbdc-40e2-b684-634bb3485e54) | [Human](https://www.pangram.com/history/de177db4-df0c-4ba4-ab53-a2f24c1e98dd) |
| B007.1 | [AI](https://www.pangram.com/history/3be5bfe4-ccc7-4631-8f78-0b9b2c32a750) | [58% Human](https://www.pangram.com/history/6e9cedc5-1705-44e1-9a5b-be01d49f4dc0) |
| B007.2 | [AI](https://www.pangram.com/history/7e3ceade-c24c-438a-9914-e87fdb18f146) | [19% Human](https://www.pangram.com/history/a9391844-ec21-43a5-9619-6fa571e0295b) |
| B007.3 | [AI](https://www.pangram.com/history/f847abed-8ac4-4e1c-b377-1c998f507d44) | [Human](https://www.pangram.com/history/8ad48f52-8a70-4b74-b3de-252b264988b6) |
| B014.0 | [AI](https://www.pangram.com/history/256a170b-65e0-4d40-975e-91d89dc9d7d0) | [Human](https://www.pangram.com/history/292b8e3e-5872-4642-a9c5-a9a9b2cada63) |
| B014.1 | [AI](https://www.pangram.com/history/c974f3df-e74d-485a-a3f0-ab289fa6b91b) | [Human](https://www.pangram.com/history/b89e8c60-0952-44f5-9804-6e356c6d7cc9) |
| B014.2 | [AI](https://www.pangram.com/history/9a3c2ef1-6ec3-4504-8fff-f81ace014fe8) | [Human](https://www.pangram.com/history/b7b064a1-c1a7-45a5-aefa-3a91b3c857e3) |
| B014.3 | [Human](https://www.pangram.com/history/0be8926e-f6c4-419d-be9b-127bd28053ea) | [AI](https://www.pangram.com/history/d845bc64-add8-487e-87fd-486f89b23741) |
| B018.0 | [AI](https://www.pangram.com/history/7276099c-de5c-4d03-ac1f-32032bb2774b) | [AI](https://www.pangram.com/history/0bc12e70-00ee-43f6-bc69-c565cc94ccfc) |
| B018.1 | [AI](https://www.pangram.com/history/f3de9680-c043-4d52-a4b7-dde93f5aa2a3) | [AI](https://www.pangram.com/history/55d5c011-a6e9-44ee-99f8-169e9f022e81) |
| B018.2 | [AI](https://www.pangram.com/history/699e1849-7b27-4bb9-827f-95f40603bb51) | [80% Human](https://www.pangram.com/history/d02050bd-379a-46a2-b1b7-5c4ab439ec07) |
| B018.3 | [AI](https://www.pangram.com/history/0132f0f3-286a-441f-af12-00a25a25a76e) | [Human](https://www.pangram.com/history/7f8371fa-3415-4d79-9044-bbe4dcb00ff0) |
| B019.0 | [AI](https://www.pangram.com/history/ee18c48e-8d45-4f04-b476-5dca7047e3d7) | [AI](https://www.pangram.com/history/db195195-ea7d-456b-bfba-bf768d831456) |
| B019.1 | [AI](https://www.pangram.com/history/f9f5b4b0-5be5-4867-96c8-1d929a82abdf) | [AI](https://www.pangram.com/history/c6bf86a5-be49-4c9b-b99f-69f0030557bd) |
| B019.2 | [Human](https://www.pangram.com/history/0d36c114-5231-448d-b2de-8c9f8d863758) | [25% Human](https://www.pangram.com/history/12d1d4cb-e49f-49f3-bf7d-3d229fece70c) |
| B019.3 | [AI](https://www.pangram.com/history/04799a9e-23f0-4997-8e13-ea258526ece8) | [AI](https://www.pangram.com/history/09b68cec-5d37-4fb4-b1f6-4cae9ed03af5) |
| B019.4 | [AI](https://www.pangram.com/history/ebdfe66a-7f41-4c59-ba41-067cadfc76df) | [Human](https://www.pangram.com/history/090c6c9d-f1c9-4f4e-918e-b6f8ba58d3ce) |
| B020.0 | [AI](https://www.pangram.com/history/d2b59b8e-cea4-4dc7-b873-24acb32ce9d8) | [25% Human](https://www.pangram.com/history/9d401445-479c-454e-8fea-695a74429615) |
| B020.1 | [AI](https://www.pangram.com/history/5d30bdad-f5f4-430d-9ec9-924dcd5f7f2d) | [Human](https://www.pangram.com/history/9c8f5deb-39c4-4c68-be19-0f4c5ab373cf) |
| B020.2 | [AI](https://www.pangram.com/history/544a576d-3aaa-472d-a5e1-877f895317d8) | [AI](https://www.pangram.com/history/a11c4b56-9220-482e-83ec-a65dbc56a2ab) |
| B027.0 | [AI](https://www.pangram.com/history/3f19966b-5b46-4a01-b497-574bbf1633c5) | [AI](https://www.pangram.com/history/74caf6ce-5e12-48a1-9127-7dfd3bf6bbed) |
| B027.1 | [AI](https://www.pangram.com/history/f5539f26-f952-4620-826d-06242bfd8f2c) | [AI](https://www.pangram.com/history/a63a4e1c-84b0-400e-a134-885627efb6ee) |
| B027.2 | [38% Human](https://www.pangram.com/history/6117c98c-c9f2-416d-b6b8-7602457aaff3) | [AI](https://www.pangram.com/history/66f0bf4e-2c65-4098-a42d-247c60c0f6d9) |
| B031.0 | [AI](https://www.pangram.com/history/97e709b8-0b8b-[card number redacted]ee14621) | [AI](https://www.pangram.com/history/0ac61422-a110-457b-8c83-3434aefea804) |
| B031.1 | [AI](https://www.pangram.com/history/a1d92cef-103b-4ed7-a362-722165596fa2) | [AI](https://www.pangram.com/history/e61d86c0-cd07-4d61-be00-e8178703de7f) |
| B031.2 | [AI](https://www.pangram.com/history/c6d0c63b-a2ad-451f-a3d2-eb53a5c57bac) | [Human](https://www.pangram.com/history/b6c4588f-ef12-422f-8f35-304e44db1e82) |
| B036.0 | [AI](https://www.pangram.com/history/b0568f53-87fa-4ffa-9aeb-e566288be902) | [AI](https://www.pangram.com/history/8a1e8045-d4df-4a60-bb6b-debedf749cfd) |
| B036.1 | [65% Human](https://www.pangram.com/history/5deeba5a-0345-4d50-b793-1dc1fd7f503c) | [AI](https://www.pangram.com/history/156dd8db-6569-40a1-aa4d-405c5be83fc4) |
| B036.2 | [AI](https://www.pangram.com/history/905e2ffc-37f5-4856-aecb-059cf7c92921) | [Human](https://www.pangram.com/history/b664d3d8-375e-4cf2-adf0-fb82ce22dfba) |
| B036.3 | [AI](https://www.pangram.com/history/649db971-6b89-4bd6-9e48-3b3c70478e78) | [Human](https://www.pangram.com/history/fcd3b135-3a2a-4c88-8208-d41ddec6afa7) |
| B041.0 | [AI](https://www.pangram.com/history/2ba06c79-2fd0-47c7-bc7a-0de1e6284fc7) | [Human](https://www.pangram.com/history/35107545-6523-49ca-b58d-54ec843bb0ab) |
| B041.1 | [AI](https://www.pangram.com/history/5bef787a-e707-4cbe-9529-7bfa448ca5b0) | [AI](https://www.pangram.com/history/eab2dd01-72d8-47a3-9e30-97643813235f) |
| B041.2 | [Human](https://www.pangram.com/history/5586993d-4ac2-46a8-af77-a7da3222a415) | [AI](https://www.pangram.com/history/142a24a0-73fb-4814-8b49-8bcce817b247) |
| B041.3 | [AI](https://www.pangram.com/history/5ed1adf2-54e3-48ae-9050-0f9c3c90483c) | [Human](https://www.pangram.com/history/d1e06584-0a01-437f-8f20-586249322fe7) |
| B042.0 | [Human](https://www.pangram.com/history/af76ff73-9545-4cb9-bb46-63456c188e41) | [54% Human](https://www.pangram.com/history/b1210072-c89e-433d-b446-d67ddfcffb4f) |
| B042.1 | [AI](https://www.pangram.com/history/925fff59-8bf5-4f9d-8653-6e0fcaf11eff) | [Human](https://www.pangram.com/history/dc5f4a7f-cd08-47da-840d-c197d9485959) |
| B042.2 | [AI](https://www.pangram.com/history/0de0fbd2-254d-4f2a-aa2f-b8689b44adb1) | [Human](https://www.pangram.com/history/13c05475-3f6e-4788-afc4-d6cf544d254f) |
| B042.3 | [AI](https://www.pangram.com/history/ec210a91-8b8c-44fc-ae3d-5221e4bd94d7) | [Human](https://www.pangram.com/history/886f84ff-70db-47f6-b814-c6aa3b4b4286) |
| B045.0 | [26% Human](https://www.pangram.com/history/ec8a04c5-8409-4dd0-8fea-bd8e3555c656) | [Human](https://www.pangram.com/history/92b4693e-666f-4853-8c93-670f47232fe1) |
| B045.1 | [AI](https://www.pangram.com/history/f19a159c-5c94-4a94-9c06-7a50bfafa87a) | [AI](https://www.pangram.com/history/d9e5ed75-8623-4fc3-92ea-62fffd2f27a7) |
| B045.2 | [AI](https://www.pangram.com/history/d1ec3f84-0bd3-4ce3-a7e8-002e6763d9c0) | [58% Human](https://www.pangram.com/history/eeeaeb79-6a32-4407-a917-6a58d26e1d12) |
| B045.3 | [Human](https://www.pangram.com/history/f49be0bc-1a33-405f-9694-bb197cfd003a) | [AI](https://www.pangram.com/history/330bd718-67e7-41fa-b743-a27bbe0a5960) |
| B045.4 | [AI](https://www.pangram.com/history/ff7ff0f0-b21a-49a5-b561-b867f62270ba) | [AI](https://www.pangram.com/history/b9b85f67-fde7-4688-819e-afc94704f7d6) |

## Stopped at 14:05 UTC: both accounts are out of credit

Vast stopped both machines at about 14:05 (credit 0, its automatic top-up isn't switched on), with the 14B at step 546 of 1,334 and the general detector just begun. OpenAI answers "You have no credits remaining" since about 14:03: 6,191 of 13,159 new pairs and 1,842 of about 10,900 varied AI texts are there. Nothing written is lost; the 14B starts its training again from zero (about 75 minutes) and saves its state every 200 steps from now on. `resume.py` runs on Joel's laptop, looks every two minutes and starts everything again once there is credit.

## Claude judges from now on (15:25 UTC)

Joel, 26 December, in the watcher's session: "Use gemini or Claude instead of gpt then for judging" and "Vast reloaded". `claudefacts.py` asks the same strict check, word for word, of Claude Sonnet 5.6 (low effort) on his own Claude plan; no paid key. So that later versions have something to be compared with, it read again all 183 passages GPT-6 Luna had checked (61 a row; claims different a passage):

| Version | Luna | Claude | Agreement passage by passage (correlation) |
|---|---|---|---|
| 20, before the rounds | 6.9 | 6.7 | 0.70 |
| 47, after the rounds | 3.9 | **3.4** | 0.52 |
| 47, best of 32 by the bigger detector | 4.3 | 3.5 | 0.26 |

Same conclusion: the rounds about halve the claims that differ. Single passages are judged rather differently, so compare averages, and never Luna's numbers with Claude's. The 14B is to be compared with Claude's 6.7 for number 20.

`claudefacts2.json` and `claudefacts3.json` hold Claude's readings; the check inside the rounds can be compared with them as well as with Luna's. The checks inside the rounds (thousands each) don't go to Claude: see the next section.

## Going on since 15:50 UTC

Vast has credit and tops itself up now. The two stopped machines had been let to others in the meantime, so both were given back (everything that counts from them is on Joel's laptop; the 14B's unfinished training is lost) and two new RTX PRO 6000 were rented. OpenAI still has no credit, so its part is done by open models on the rented machine:

- **AI texts for the detector:** five makers' models (Qwen3-14B, gpt-oss-20b, phi-4, Mistral Small 24B, Gemma 3 12B) write 12,500 texts from nothing and say 12,000 again in the sixteen ways people ask for (`job/genlocal.py`). Better than before in one way: the texts customers bring come from many makers' models, and until now our AI side was ChatGPT's only.
- **The claim check inside the rounds:** gpt-oss-20b with the same words (`job/claims.py`). It has to be compared with GPT-6 Luna's counts on the 122 passages before anything is chosen by it.
- **The rounds** run on the machine from beginning to end (`job/rounds3.sh`), led by detectors that never see the rewriter they lead.

## Which open model can check the claims?

On the 183 passages GPT-6 Luna has judged (its own counts are strict and not free of mistakes, so 1.00 isn't to be expected): rank agreement of the number of claims different, and how often the open model finds the same one of two versions of a passage more faithful when Luna sees two or more claims between them.

| Model | Judged | Rank agreement | Same one of two |
|---|---|---|---|
| gpt-oss-20b, little thinking | 178 | 0.22 | 60% |
| gpt-oss-20b, medium thinking | 160 | 0.44 | 71% |
| Qwen3-14B | 64 | 0.12 | 53% |

Being tried: Mistral Small 24B, Qwen3-32B, gpt-oss-120b. The rounds start only with one that is good enough, or with Luna again.

## Also running

- The 4B from the bare model on the old pairs and 4,084 of the new ones (ChatGPT's own prose on the AI side, at most two claims different), 12,087 in all: do they make a better start than number 20?
- The general detectors, as soon as the fifth model has written.

## Joel's questions, 18:34 UTC: cost, facts, long texts, and why not Claude or Gemini

**Claude Haiku 5.5 is the checker from now on.** Same words, same 183 passages, Claude Sonnet 5.6 as the reference:

| Checker | Agreement with Sonnet | Same one of two versions |
|---|---|---|
| Claude Haiku 5.5 | 0.78 | 87% |
| Gemini 3.8 Flash | 0.75 | 87% |
| GPT-6 Luna (used until now) | 0.58 | 78% |
| gpt-oss-20b, medium thinking | 0.56 | 76% |
| Gemini 3.5 and 3.1 Flash-Lite | 0.40, 0.38 | 72%, 70% |

Haiku costs a sixth of Gemini 3.8 Flash here ($0.15 against $0.92 for the 183). The open models on a rented machine were a detour of about $2.

**The facts, everything counted by Haiku** (passages: 61, one try; whole texts: 16, three tries, 650 words on average):

| | Claims different, passage | Claims different, whole text | Broken places, passage | Broken places, whole text |
|---|---|---|---|---|
| Number 20 (4B, no rounds) | 3.7 | 8.4 | 1.8 | 4.0 |
| 14B, no rounds | 3.2 | 7.0 | **0.5** | **1.7** |
| Number 47 (4B, after the rounds) | **1.3** | **3.2** | 1.4 | 3.9 |

- The bigger model keeps a little more and writes clearly better English: less than half the broken places. That was not looked at when it was put aside for its passes alone.
- Long texts on Pangram: the 14B 0 of 8, all 100% AI ([N1](https://www.pangram.com/history/3cd890d9-8702-4cda-ad76-a9baec1e30b4), [N2](https://www.pangram.com/history/1d9f16a5-3c8e-4cc2-9424-3b862b001594), [N3](https://www.pangram.com/history/a7a17f8b-f10b-47f3-be65-547d39973bc3), [N4](https://www.pangram.com/history/eb5244bb-ed85-41db-b030-d900d5b87147), [B003](https://www.pangram.com/history/2b074f38-1ef1-464c-a20e-b9993a554e7f), [B014](https://www.pangram.com/history/cc2f004a-bb47-45d4-b6c3-8dae18011d21), [B031](https://www.pangram.com/history/484eeea1-6485-4569-ab8d-f1ad1320c428), [B042](https://www.pangram.com/history/b5093372-c3dc-4e53-9b45-dad63094290b)). No better at length.
- The rounds' gain in facts holds with three checkers that had no part in choosing the pairs: Sonnet 5.5 to 2.7 a passage, Gemini 3.8 Flash 4.0 to 1.9, Haiku 3.2 to 1.4 (over all it judged).

**Why facts change.** The training pairs themselves differ by 1.1 claims (blogs), 2.0 (posts) and 1.1 (from notes) a text, 0.2 to 0.5 per 100 words. Before the rounds the 4B makes 1.3 per 100 words in whole texts, three to six times what it was shown. So the pairs are a small part. Nothing in the first training punishes a changed fact; it only teaches the manner. The rounds do punish it and bring it to 0.5 per 100 words, the level of the pairs. People's own texts have 1.7 to 2.3 broken places each by the same count, so the slips are learned from them.

**Machines.** Two RTX PRO 6000 cost $3.01 an hour, 4.9 times one RTX 5090, for about 2.8 times its speed (Vast's own speed figure: 283 against 200 each). They were needed for the 14B and for the open models of up to 24B, which don't fit on 32 GB, and one of them was kept more than an hour too long. It went back at 18:41. A 5090 at $0.59 took over the 4B on the new pairs at 18:48; the second PRO 6000 goes back when the detectors are done, about 19:30. The rounds run on the 5090. From now on: the cheapest machine the job fits on.

## 19:10 UTC: the rounds bought their passes with a forum voice, and no more paid API for checking

**A new measure: would the author use it?** Claude Haiku read all 183 rewritten passages beside their sources (`voice.py`, answers in `voice.json`): is it still the same kind of text, and would the author use it with one or two small corrections?

| 61 passages, one try each | Before the rounds (4B) | After the rounds (4B) | 14B, no rounds |
|---|---|---|---|
| Fully Human on Pangram | 14 | **26** | 13 |
| Same kind of text / a bit looser / now something else, like a forum post | 16 / 39 / 6 | 0 / 38 / **23** | 17 / 41 / 3 |
| Usable with small corrections | 8 | 4 | **30** |
| Passes **and** usable | 1 | 2 | **4** |

Casual marks ("First off", "folks", exclamation marks, quotes around words) went from about 0.2 to about 2 per 100 words in the rounds. So section 1's gain in passes is real, but the texts got worse to use, and the judge of the rounds never looked at that. One judge, not yet compared with a person's view; Haiku may be strict.

**It comes from the pairs.** The person's side of our own training pairs, read the same way against its AI side: usable 23 of 50 (blogs), 25 of 49 (web opinion and advice), 19 of 50 (from notes), 7 of 50 (forum answers). Emulate 1 of 10 and WriteHuman 2 of 10 whole texts (whole texts, not passages, so not a like-for-like comparison).

**What follows:** pairs whose human side is well written and the same kind of text as the source; the 14B as the base, because it writes better at equal passes; and any later round also has to keep the kind of text.

**Money.** Joel's OpenAI key: $78.91 for 144,267 calls, nearly all of it claim checks and AI sides on 26 December (own count, `spent.json`). From now on the checks go through the `claude` command line on his laptop, signed in with his plan, without any API key (`ccheck.py`; `rjudge.py` is the listener that answers the rented machine):

| Haiku 5.5, same 183 passages, Sonnet as the reference | agreement | same one of two | time |
|---|---|---|---|
| through the API, one pair a call | 0.78 | 87% | |
| command line, one pair a call, 12 at once | 0.72 | 83% | 137 s |
| command line, eight pairs a call, 8 at once | 0.73 | 83% | 118 s |

A round of about 3,000 checks would take about 32 minutes that way. The command line reports what its use would have cost at API prices: $0.13 for the 183.

## 19:20 UTC: new pairs from well-written articles, for the bigger model

**The pairs.** 2,759 openly licensed published texts from before November 2022 (969 essays and opinions, 456 workplace, 350 news, 301 science and health, 250 personal, 151 reviews, 128 how-to, 154 others), 489 words on average: prose rated 9 or 10 of 10 at noon, whole, few marks of slips or forum talk by rule (`wellwritten.py`), at most 60 from one site. Rules alone hardly tell usable from not (0.58), so the noon rating does most of the choosing. The AI side is made on the rented machine by five open models from bare notes, with a claim check and one repair (`notesl.py`, `pairs.sh`), no API. Running on machine B beside the second detector since 19:15.

**Then:** the 14B on the older blog pairs, the web pairs and these, without the forum answers. The measure: of the 61 passages, how many pass Pangram **and** are usable (14B now: 4; small model after the rounds: 2). Machine B stays for that instead of being given back at 20:02.

**What a training costs.** The 14B's took 73 minutes on a $1.47 machine, $1.80. Vast's own count of everything spent since 25 December: $21.64.

## 19:32 UTC: Joel's two questions, one loss found

**Are trained models saved?** Every one is copied to Joel's laptop as soon as it is trained. Checked now: the 4B rewriter with all its rounds (c0, m41 to m47) and the detectors are whole. **The 14B is not: 469 of 2,055 MB came home before its machine was given back at 18:41.** The copy step took a broken-off transfer for a finished one. Its texts, Pangram readings and scores are all here, so no result is lost, but nobody can go on from that model. It would have been trained again from the start on the new pairs anyway ($1.80 for the lost one).

Mended: `safehome.py` compares each file with the machine's own by checksum, makes a second copy on the laptop's other disk, and only then lets a machine go. The rounds' models have that second copy too.

**Who keeps the facts right in the new pairs?** The person's text stays as it was published; the AI version beside it is what may be wrong. Until 19:28 an open model checked it (76% agreement with the reference, against 83% for Claude through the command line). Now Claude Haiku checks every pair through Joel's plan (`pairsjudge.py`), an open model mends the AI version from the list of differences, Claude checks again, and pairs that still differ are left out. Claude writes no training text itself.

## 20:25 UTC: more varied pairs help a little (19 of 61), and how AI versions can keep the facts

**The 4B on 12,087 pairs** (the 8,003 and 4,084 made from notes; `m50`), against the same 4B on 8,003 (`m20`), no rounds in either:

| 61 passages, one try | Fully Human | Mean Human share | Usable | Both | Claims different | Broken places |
|---|---|---|---|---|---|---|
| 8,003 pairs | 14 | 25% | 15 | 3 | 4.0 | 1.4 |
| 12,087 pairs | **19** | 37% | 17 | **6** | 4.7 | 1.5 |
| 8,003 pairs and seven rounds | 26 | 49% | 8 | 3 | 1.9 | 1.3 |
| 14B, 8,003 pairs | 13 | 26% | 31 | **6** | 3.5 | 0.7 |

13 passages pass only with the new pairs, 8 only without (one-sided p 0.19), so the gain isn't proven. Usable, claims and broken places are read by Claude Haiku through the command line, all four rows with the same words on the same evening. It is a noisy judge: its first reading had 8, not 15, usable in the first row, and 4, not 8, in the third.

**AI versions of the 2,759 good articles.** Through bare notes the small open models lose or invent too much: 8.5 to 11.7 claims differ a text; one of them brought 10.9 down to 9.1 by mending; stopped. Straight from the person's text (60 test texts, `direct.py`, `djudge.py`):

| Model | At once or in pieces of at most 200 words | Claims different, mean (median) | At most two differ | Six-word runs copied | Length |
|---|---|---|---|---|---|
| Mistral Small 24B | at once | 4.0 (3) | 25 of 60 | 22% | 0.83 |
| Mistral Small 24B | pieces | 2.4 (2) | 33 of 60 | 12% | 0.92 |
| Gemma 3 12B | at once | 0.9 (0) | 54 of 60 | 59% | 1.00 |
| Gemma 3 12B | pieces | 2.2 (2) | 40 of 60 | 17% | 0.98 |
| Qwen3-14B | at once | 0.8 (0) | 53 of 60 | 78% | 0.99 |
| Qwen3-14B | pieces | 0.7 (0) | 56 of 60 | 86% | 0.98 |

Qwen, and Gemma at once, keep the facts because they mostly copy, which is useless as an AI version. In pieces, Gemma and Mistral reword and keep most facts. gpt-oss-120b is next.

**Saved:** the new 4B is on the laptop's hard disk, its checksum the same as on the machine; the RTX 5090 was given back at 20:21.

Every reading of the 12,087-pair rewriter. Fully Human: [B014.1](https://www.pangram.com/history/bb812a2b-2ed1-4ba7-b3dc-748bf5c37c48), [B014.2](https://www.pangram.com/history/7f5d62d2-74a5-4393-9242-c06b947729f9), [B018.3](https://www.pangram.com/history/03ef88b0-d451-4f78-8531-4534dd0eaae3), [B019.0](https://www.pangram.com/history/fecb09ef-adb9-4251-a8c1-fa5ce5f9a7e4), [B019.1](https://www.pangram.com/history/ab3283cc-85ed-4973-996e-5c55668760f0), [B027.0](https://www.pangram.com/history/372d26f5-b042-4b18-86d6-799d8bb8ab35), [B031.0](https://www.pangram.com/history/48fc7a76-6e9a-41d3-a866-fdd579362277), [B036.3](https://www.pangram.com/history/55d2ad56-35b7-43d7-adb7-9e542e1e5e48), [B041.3](https://www.pangram.com/history/a7f3d5f6-e62c-4c5c-b805-2cb2ba74a8ad), [B042.0](https://www.pangram.com/history/ac888063-739c-4586-aae6-faf35dff8953), [B042.1](https://www.pangram.com/history/3dd53363-6475-4bc4-9c74-d7e51b137fb1), [B042.2](https://www.pangram.com/history/bd23d992-601f-4bfe-8266-d5ff00ca5cc1), [B045.4](https://www.pangram.com/history/b592390a-642e-4352-a668-a23c0fc71a82), [N1.2](https://www.pangram.com/history/573cf2b7-3eae-4424-89c1-0636c7479d6c), [N2.0](https://www.pangram.com/history/2fd1f761-76b6-4c33-a990-ffff39469292), [N2.1](https://www.pangram.com/history/bd6aea78-08f4-41da-9345-44b2e0829a60), [N2.2](https://www.pangram.com/history/a9ade719-4b8a-4ca1-8540-9865495aa063), [N4.1](https://www.pangram.com/history/57680c2c-3924-4748-a94e-1a1be28d178c), [N4.2](https://www.pangram.com/history/6b4e2883-26c7-4d2f-b9fe-57a06452dce1). More than half Human: [B019.4](https://www.pangram.com/history/36ae2b79-d31f-4192-a0e0-21986677ac0c), [B031.2](https://www.pangram.com/history/1bb47116-66ca-41ab-89df-6d1cc22a10fc), [B045.2](https://www.pangram.com/history/72bf3f5e-5e1b-4f40-9058-e318e9485b52). The rest: [B003.0](https://www.pangram.com/history/47abe729-a4b9-48c1-8c5f-12d9314b821b), [B003.1](https://www.pangram.com/history/ebea79cd-39fc-46cc-839d-3d8863427e66), [B003.2](https://www.pangram.com/history/347e9573-35a2-4975-9079-055b5ca1b7a5), [B007.0](https://www.pangram.com/history/0674fefb-32b4-4c11-9f17-725c848b5d4e), [B007.1](https://www.pangram.com/history/33450451-436e-42a7-ace9-702e7eaccf47), [B007.2](https://www.pangram.com/history/1d0fefc3-e288-4d25-b024-251b43a1e12d), [B007.3](https://www.pangram.com/history/ea3ad40f-6ac0-4672-bc6b-df72a7c197ce), [B014.0](https://www.pangram.com/history/187cfea6-36f0-4afc-ae8d-ab7eefa74a24), [B014.3](https://www.pangram.com/history/00ff68c5-5e3a-4e6d-8342-a444ac023ce2), [B018.0](https://www.pangram.com/history/b9ece31e-c664-483d-916b-8d2186692432), [B018.1](https://www.pangram.com/history/72fd61c3-d1b2-4a2f-88b9-0331bde93b78), [B018.2](https://www.pangram.com/history/70e5e44a-8ed0-44ec-84f1-e1e715f278ab), [B019.2](https://www.pangram.com/history/ae0106c6-bdc9-480e-bb9a-e3f9b4c5463e), [B019.3](https://www.pangram.com/history/bbf27e78-ea9e-42d9-989e-a9073ad3049f), [B020.0](https://www.pangram.com/history/eb23e661-f0a8-4c83-9ebb-890d89046f92), [B020.1](https://www.pangram.com/history/c646efff-47ca-46a5-a350-ac3dca9efebc), [B020.2](https://www.pangram.com/history/18ddc27d-3818-48ef-abc5-78a9f494ccf4), [B027.1](https://www.pangram.com/history/487b7553-eea7-4307-a3e3-8e783791bfc7), [B027.2](https://www.pangram.com/history/fea9f26d-26cf-4b9c-a020-e07567ad1aa9), [B031.1](https://www.pangram.com/history/da35c72d-3134-4dd4-beb2-74eec5004187), [B036.0](https://www.pangram.com/history/4c22e27d-ac22-4b4e-ac69-ef6483d33117), [B036.1](https://www.pangram.com/history/871735a9-f283-4e9e-8929-e658393b3004), [B036.2](https://www.pangram.com/history/9fb69330-f14c-46d1-ba7a-3ef53477e8ad), [B041.0](https://www.pangram.com/history/9217cdf1-8178-42d4-abb0-a35d36484fbf), [B041.1](https://www.pangram.com/history/e2b4fe9a-5d7c-4bc9-85e8-33d080437edf), [B041.2](https://www.pangram.com/history/b433c50b-c064-4cf4-bec4-d470bf3a5181), [B042.3](https://www.pangram.com/history/2f6686bf-9c81-482d-aa31-4d62b5fa833d), [B045.0](https://www.pangram.com/history/1484d3c1-175c-4cd7-a8df-d2cc82f8eea2), [B045.1](https://www.pangram.com/history/34d2d7fa-0bfa-4107-9224-a2df20289ace), [B045.3](https://www.pangram.com/history/d122b736-ad8a-45bc-940b-61b755bcdd6a), [N1.0](https://www.pangram.com/history/d0f49891-7c5c-485d-b9a1-2540185f9b45), [N1.1](https://www.pangram.com/history/d3dd66e0-e8b5-4336-b4dc-a50ce52ebcf8), [N1.3](https://www.pangram.com/history/9782695d-4a1b-4dfc-89a9-d12bac357265), [N2.3](https://www.pangram.com/history/4fb6b349-555a-4da3-8c2b-ae3756d97362), [N3.0](https://www.pangram.com/history/f146874f-6af5-46e3-9e93-a50fcf8af508), [N3.1](https://www.pangram.com/history/0a6527c2-5481-4b35-a317-f5b08c1bdd5c), [N3.2](https://www.pangram.com/history/c2eb5c91-7a3f-4705-8476-becd54542ae3), [N4.0](https://www.pangram.com/history/cd07bb7a-0ccf-4bd4-b2b3-b429115658ee), [N4.3](https://www.pangram.com/history/fc791102-9a98-4e7d-87b0-27fd7c9d7a29).

## 20:50 UTC: a passage that passes says little about the whole text

GPT-6.3 Astra Pro reviewed the [strategy](STRATEGY.md) (Joel's request; what we take from it is in [REVIEW-ASTRA.md](REVIEW-ASTRA.md)). Its first experiment, run at once with the readings we already had (`wholes.py`, number 47, 143 credits):

**The same words, alone and joined.** Nine texts whose passages cover them completely. Every passage had been rewritten and read alone; here the same rewritten passages stand one after the other, nothing changed:

| Text | Human share of each passage, read alone | Weighted by words | The same words as one text |
|---|---|---|---|
| N1 | [100%](https://www.pangram.com/history/1b7f935c-9d88-4b7d-9629-588c43cc8dd2), [0%](https://www.pangram.com/history/45595a3f-f74c-4b87-860c-c4e9137e1a8a), [100%](https://www.pangram.com/history/fc3ecbc9-9591-4714-a9cc-915c65e8e808), [52%](https://www.pangram.com/history/280e12aa-4dfa-4cec-b35e-67c5f33ca9b5) | 62% | [0%](https://www.pangram.com/history/514bc4a6-b844-4882-907d-b0bd5cc55d46) |
| N2 | [100%](https://www.pangram.com/history/e359cd7f-ad6e-445e-93cb-3ffa509df86b), [100%](https://www.pangram.com/history/155e3e88-a32b-467c-9225-8b9325588db7), [100%](https://www.pangram.com/history/beda6eb6-1dcc-47cb-b617-2142db5a5094), [40%](https://www.pangram.com/history/badea3ab-d4db-41aa-8d1f-b0d73a8a9a96) | 88% | [0%](https://www.pangram.com/history/ad62c2fe-7ac4-4368-8e86-34b9141419a6) |
| N3 | [0%](https://www.pangram.com/history/e74a99f2-b10a-4961-9585-9bf55cadd460), [0%](https://www.pangram.com/history/f3fc29a2-a057-4243-a29c-f2a692434348), [0%](https://www.pangram.com/history/dec05c6a-c989-49b8-8a4c-087ef838e48f) | 0% | [0%](https://www.pangram.com/history/3876dfd4-d55c-456b-8e0b-9e1ecd7aa995) |
| N4 | [100%](https://www.pangram.com/history/a803fcad-ebd2-4de5-b444-547ef42e3672), [100%](https://www.pangram.com/history/d5e74652-7e88-4390-8612-273b24119aef), [100%](https://www.pangram.com/history/15eaff31-d92a-428a-a167-474b92e1dd65), [100%](https://www.pangram.com/history/e5d55479-2f74-43bc-9456-cf4d39e6c20f) | 100% | [0%](https://www.pangram.com/history/efc94b20-b656-42ab-a896-115da914033b) |
| B003 | [0%](https://www.pangram.com/history/a14e8cc2-f064-49b1-9531-43b02b312420), [0%](https://www.pangram.com/history/fa9fbac4-0eba-4b41-b9b7-8a727c166e84), [0%](https://www.pangram.com/history/68743d20-a686-4544-b8d3-51084a137c0c) | 0% | [0%](https://www.pangram.com/history/2ab3c06b-539d-43b3-9a1b-1245af3b8f67) |
| B020 | [25%](https://www.pangram.com/history/9d401445-479c-454e-8fea-695a74429615), [100%](https://www.pangram.com/history/9c8f5deb-39c4-4c68-be19-0f4c5ab373cf), [0%](https://www.pangram.com/history/a11c4b56-9220-482e-83ec-a65dbc56a2ab) | 42% | [0%](https://www.pangram.com/history/486d20a9-67f4-4789-8369-fe40da12d241) |
| B041 | [100%](https://www.pangram.com/history/35107545-6523-49ca-b58d-54ec843bb0ab), [0%](https://www.pangram.com/history/eab2dd01-72d8-47a3-9e30-97643813235f), [0%](https://www.pangram.com/history/142a24a0-73fb-4814-8b49-8bcce817b247), [100%](https://www.pangram.com/history/d1e06584-0a01-437f-8f20-586249322fe7) | 45% | [0%](https://www.pangram.com/history/f31c7705-45f7-411e-8ffb-652a4c69b0cf) |
| B045 | [100%](https://www.pangram.com/history/92b4693e-666f-4853-8c93-670f47232fe1), [0%](https://www.pangram.com/history/d9e5ed75-8623-4fc3-92ea-62fffd2f27a7), [58%](https://www.pangram.com/history/eeeaeb79-6a32-4407-a917-6a58d26e1d12), [0%](https://www.pangram.com/history/330bd718-67e7-41fa-b743-a27bbe0a5960), [0%](https://www.pangram.com/history/b9b85f67-fde7-4688-819e-afc94704f7d6) | 32% | [0%](https://www.pangram.com/history/f7e78d60-f98b-466c-a4f9-b462e437a1c1) |
| B019 | [0%](https://www.pangram.com/history/db195195-ea7d-456b-bfba-bf768d831456), [0%](https://www.pangram.com/history/c6bf86a5-be49-4c9b-b99f-69f0030557bd), [25%](https://www.pangram.com/history/12d1d4cb-e49f-49f3-bf7d-3d229fece70c), [0%](https://www.pangram.com/history/09b68cec-5d37-4fb4-b1f6-4cae9ed03af5), [100%](https://www.pangram.com/history/090c6c9d-f1c9-4f4e-918e-b6f8ba58d3ce) | 21% | [0%](https://www.pangram.com/history/6e993dc0-6b15-4471-97db-18c979a83ab9) |

**Whole rewrites, whole and cut into parts:**

| Text | Whole | The same words in parts |
|---|---|---|
| N1 | [0%](https://www.pangram.com/history/49c59635-271b-41c0-9a89-919e137f7487) | [100%](https://www.pangram.com/history/fd1de747-2a40-4a83-b2c8-01189510da0b), [68%](https://www.pangram.com/history/e0200bde-6152-45e4-80c7-17db07aa5e87), [100%](https://www.pangram.com/history/c712dbcb-866b-4789-a2c9-5c88d5b3fa01), [0%](https://www.pangram.com/history/29394b5c-8f68-4b25-ba3e-c61aaf1a9fea) |
| N3 | [0%](https://www.pangram.com/history/fbc4c750-ba34-4503-bac8-5b0acbbf3efe) | [100%](https://www.pangram.com/history/b12967c2-34e7-4b4e-9acc-8b19ae91b6eb), [0%](https://www.pangram.com/history/40d51388-687b-4411-9ef1-12fcdd876a25), [0%](https://www.pangram.com/history/77478dc8-950f-47d0-a91e-c6ffea5ff660) |
| B003 | [0%](https://www.pangram.com/history/fc8b484a-2036-47e7-9f48-4d6ac39f0d06) | [0%](https://www.pangram.com/history/a338b84e-1b22-4358-868e-265e28e122d2), [0%](https://www.pangram.com/history/2afffc9a-81b3-45b6-bba2-8e479715515d), [0%](https://www.pangram.com/history/2e8c36e4-67c3-4bd1-af8a-aceb9923847c) |
| B041 | [0%](https://www.pangram.com/history/d1345f43-3166-4de1-b205-4450acc8fb43) | [0%](https://www.pangram.com/history/b4732b9f-89e7-4f5a-bf71-0fda91a7d70d), [100%](https://www.pangram.com/history/4105c8cf-8a42-40e4-b257-d0c7ce20ef7d), [0%](https://www.pangram.com/history/25fc719d-277b-416d-8518-fbf1b5eb34df), [0%](https://www.pangram.com/history/1d05ba89-fbca-4981-a7ca-5fbd49a0c2ae) |
| B020 | [0%](https://www.pangram.com/history/0d7c0acf-9056-43e9-a20c-21386ec567b8) | [0%](https://www.pangram.com/history/535e4942-0d56-47af-b3c2-ed7c912b3972), [0%](https://www.pangram.com/history/3fb597f7-8744-4358-8687-6248f5afdc51) (the last part not read back yet) |

N4 is the clearest: four passages, all fully Human alone, and the whole is AI from the first word to the last. So whole texts don't fail because some passages are weak. Pangram judges the same sentences differently when it sees more of them. It also isn't that the model writes worse at length: texts put together from single passages do no better.

**What this changes.** The 61 passages of about 150 words are too easy a test, for every number above. From now on the measure is whole texts. That they can pass is shown by the two commercial tools: 19 of 20 of their rewrites of about 520 words read Human, though with 23 claims changed a text. Our pairs have a median of 420 words and none over 900, so the model has hardly seen how a person keeps a longer text going.

## 21:25 UTC: at length Pangram reads what is said, not only how

Six small tests (449 credits, all whole texts of 450 to 800 words unless stated), first try, nothing chosen. The rewriter is number 47 unless stated.

| What was rewritten | Human share of each whole text |
|---|---|
| **A person's content**, written up by ChatGPT from bare notes (ChatGPT's own plan and words; the two drafts we checked read 0%) | [100%](https://www.pangram.com/history/d0aca6ba-3e6c-4a1e-b998-8a09c82dc28e), [100%](https://www.pangram.com/history/aa557a41-b5bf-4bef-be14-c1f7bd3c2f54), [100%](https://www.pangram.com/history/9c3d1295-37a4-429d-9c52-9f632438c35d), [100%](https://www.pangram.com/history/833b7103-057f-4e50-b574-e9ce1aa22001), [100%](https://www.pangram.com/history/1f3b23b8-1900-4a4b-8ee7-06420e394f02), [100%](https://www.pangram.com/history/d678aee4-7d61-4082-af64-ee51eece4072), [100%](https://www.pangram.com/history/60406e9d-8aa3-46ec-9a64-9a42a576b005), [100%](https://www.pangram.com/history/c7d57187-ae25-42da-8c19-55446499cdd4) |
| The same six, by the 4B **without any rounds** (12,087 pairs) | [100%](https://www.pangram.com/history/46142b37-1aaf-4341-b9db-b12230a72905), [100%](https://www.pangram.com/history/b8271e9a-66f8-487d-b18a-cc9885af5b28), [100%](https://www.pangram.com/history/5329e885-0b0a-4e86-bb75-0d8ea85d24f3), [100%](https://www.pangram.com/history/3e097bb8-f989-4a9f-ab3c-aae4a66181ac), [100%](https://www.pangram.com/history/b18bb8fb-2f20-4160-a876-36aeba0b5fa6), [100%](https://www.pangram.com/history/a9c36807-b992-43de-871a-b43462f7dd2b) |
| **A person's article**, reworded by Gemma, so the person's content and plan | [100%](https://www.pangram.com/history/dbba2f25-692e-4752-ac50-d2660f10a8b4), [100%](https://www.pangram.com/history/b17815a7-5c23-406f-b92d-e15d1696ae07), [100%](https://www.pangram.com/history/89f419e1-ca4d-4275-a1d7-67077993b93d), [100%](https://www.pangram.com/history/9b2ab15b-e617-4634-a7cd-f4994cbb8889), [100%](https://www.pangram.com/history/9e29bbc0-1b79-4bf4-834e-be4b08c885a5), [100%](https://www.pangram.com/history/d0906564-d4ef-476d-8f7f-b67f16f1d269), [100%](https://www.pangram.com/history/0a377034-8537-4791-a75c-b8c0c229eb5a), [100%](https://www.pangram.com/history/05b83abd-b6d4-4600-a130-614ea54b7cd3) |
| **ChatGPT's own content** (our usual test texts), a new plan by Mistral first | [0%](https://www.pangram.com/history/64cad328-fc84-4d65-a53b-fbd68fa508ad), [0%](https://www.pangram.com/history/c9b49ddf-c75b-4631-9340-a3d861c82361), [0%](https://www.pangram.com/history/a3c81ba8-47cd-4b8c-80ce-8bd58832eb0a), [0%](https://www.pangram.com/history/bcc0826d-e51d-421e-9671-84be89ffdaf5), [0%](https://www.pangram.com/history/93d86a9a-ec98-437e-a74c-61c320897f06), [0%](https://www.pangram.com/history/e51b5bdb-0877-4b19-915d-ef88eddee295), [0%](https://www.pangram.com/history/e04ebfd3-dd54-4682-97c7-8a4bbd47f441), [0%](https://www.pangram.com/history/27fcf6ed-5305-48c5-9b16-04b1c8e088e7) |
| ChatGPT's own content, paragraphs shuffled first | N2 [70%](https://www.pangram.com/history/9a07c3f1-c643-4ec0-931e-82c58113260e), N4 [0%](https://www.pangram.com/history/aa5a0702-8b98-4e32-b736-a0184c885087), B003 [0%](https://www.pangram.com/history/19c6310a-2300-4ef5-aad8-3759e519acd0), B036 [0%](https://www.pangram.com/history/31969349-eff4-4e80-a595-5aa7fbdbcf19) |
| ChatGPT's own content, joined from passages (above, 20:50) | 0 of 9 |

So **22 of 22 whole texts with a person's content read fully Human, and none of 26 with content a model made up** (8 with a new plan, 4 shuffled, 9 joined, 5 rewritten whole; the best is N2 shuffled). The words come from the same model, and in the second row not even the plan is a person's. The rewriter doesn't remember the originals: 0 to 3% of its six-word runs are in them (ChatGPT drafts).

Two people's articles, untouched, as a control: [100%](https://www.pangram.com/history/1aab4769-a28e-4d4a-8d2b-541e9764a2ad), [100%](https://www.pangram.com/history/79334955-d14d-4c8c-814c-45079c3e39be).

**How the verdict turns with length** (N4, the text whose four passages all pass alone): A [100%](https://www.pangram.com/history/2db5755e-cc22-4813-a546-0e000539d79d), B [100%](https://www.pangram.com/history/ab03c489-3c6e-49cd-b3d7-6aa8df79db24), C [100%](https://www.pangram.com/history/68b4fdff-160a-408d-8e8e-9fe2f332ed2b), D [100%](https://www.pangram.com/history/3a7b20b2-0405-4206-b059-fd5ebd594051); two together AB [0%](https://www.pangram.com/history/a22f8a23-b8a9-4426-b823-78956d9738c2), BC [100%](https://www.pangram.com/history/774cb12a-2287-472a-b0c3-0f6c95199f43), CD [82%](https://www.pangram.com/history/8f466264-431c-46bb-b702-d0613de7d11a); three ABC [0%](https://www.pangram.com/history/70d8bd8a-c55f-4627-835b-49d3e0851919), BCD [15%](https://www.pangram.com/history/de151774-7a81-44a5-81ee-8f237a79b7c3); all four [0%](https://www.pangram.com/history/037702be-ddb3-4021-a58f-096e39a7a43d). It turns at about 300 words already, inside one of Pangram's windows. N1 (whole rewrite): AB [0%](https://www.pangram.com/history/717b3e22-41b5-4207-b04b-13fd196a5d01), BC [25%](https://www.pangram.com/history/1b52b8a0-c078-4b8b-8132-dc79da66f725), CD [0%](https://www.pangram.com/history/c871352d-e034-4fbd-ae2a-fadfe99eb71f), ABC [0%](https://www.pangram.com/history/f9dabd6b-3e50-40ed-9366-4f634189e8d0), BCD [0%](https://www.pangram.com/history/666ab460-d99b-4927-aa91-fa11002f20e5).

**It isn't the sheer length.** Four passages from four different texts, each Human alone, joined to 626 to 757 words: [100%](https://www.pangram.com/history/4a30d3a5-6846-4d2e-8d3f-583523289312), [100%](https://www.pangram.com/history/b437cabb-3e71-4bfb-a84b-d2ce428d827d), [100%](https://www.pangram.com/history/a9421f9d-e8e8-49a8-8a20-c708e4444136). Four from the same text: 0%. The same words of one text in another order: N4 [31%](https://www.pangram.com/history/6260fdd6-d422-4f88-a5ca-d5cfeee3e65e) (passages), [15%](https://www.pangram.com/history/12a13e1f-4ace-412c-be2b-c2bb70646401) (paragraphs); N2 [63%](https://www.pangram.com/history/c9fa3e53-41cc-41e2-897c-4f6bcf71b1d7), [88%](https://www.pangram.com/history/a790e81a-6326-4a3a-a4a5-2bea02800574); N1 [0%](https://www.pangram.com/history/8d790868-a704-4bf4-be3f-28d97ac4ee53), [0%](https://www.pangram.com/history/f7441031-a37a-4377-8617-d0f70723d5f1). So the order counts for something, but a new order alone doesn't do it.

**Joel's own drafts** (sections he wrote with AI; draft, then rewritten by the 4B without rounds): software and hardware [16%](https://www.pangram.com/history/5d3d4f2c-0ba6-4148-807d-ece4da690119) to [74%](https://www.pangram.com/history/9ef38ed3-98b6-4e3a-91e7-efe7cd81c219); overheating CPU [9%](https://www.pangram.com/history/fcc228c0-b09f-424d-a808-99ad7a8e5cbe) to [54%](https://www.pangram.com/history/e86068f2-6a68-42e6-8fd2-7d9b7da1be1d) (number 47: [61%](https://www.pangram.com/history/a92bf2b7-3ec6-43d6-a1b2-62de7d4693b3)); children [0%](https://www.pangram.com/history/74fb6140-1f45-46ec-9a2f-8326f364d000) to [13%](https://www.pangram.com/history/0bf09010-1ba8-49ef-8f1b-a42804f7186c); federation [0%](https://www.pangram.com/history/0338db60-9091-43ed-bfbd-0e79ceedaa33) to [0%](https://www.pangram.com/history/eba42db8-05b5-4f52-ab30-bb25ed325a54); Black Tax [0%](https://www.pangram.com/history/bbbe9919-2c7a-4943-9f8c-7846ac727350) to [0%](https://www.pangram.com/history/67256e70-8e29-4e05-af9e-39aac8294eae). In between, as his ideas and the AI's are mixed there.

**What stays open.** (1) The persons' texts are from before November 2022 and public; Pangram may have learned from the same pages. The test for that: content written this year and never published. (2) Quality: of the 16 texts by number 47 none is usable as it is (3 broken places a text), the facts are nearly right (1.1 and 2.1 claims differ a text). The 14B wrote far better sentences. (3) For drafts whose content a model made up, no way is found yet that keeps every claim; the two commercial tools pass those, and change 23 claims a text.

**What follows.** The words are good enough for Pangram as soon as the content is a person's; there the work is now facts and well-made sentences, so the 14B, on article pairs only. Tests from now on use both kinds of drafts, counted apart.

## 21:28 UTC: Joel's two other explanations, tested

Joel (21:25): a few weak parts can flip a text from 100% to 0%, and human paragraphs strung together can flip it too when they don't connect well. Both can happen; for our texts we checked whether they are the reason (`joins.py`, 36 credits):

| Test | Result |
|---|---|
| N4 (four passages, each 100% Human alone, joined 0%) with its joins mended: the repeated "First off" and "Secondly" at the seams taken out | [0%](https://www.pangram.com/history/10b89bfd-83f6-4b6f-916d-8e048814e745); its first two passages alone, mended: [0%](https://www.pangram.com/history/3f7f4b6e-5608-46dc-8bad-e3e5b2e07ede) |
| Four texts with a person's content that read 100% Human, their 7 to 11 paragraphs shuffled so that no two neighbours stay together | [100%](https://www.pangram.com/history/7f733aa9-3e16-4b02-9f39-e6f26690f571), [100%](https://www.pangram.com/history/daf60dbe-fab8-4ea1-98ff-212d3ef3f952), [100%](https://www.pangram.com/history/6d823411-ce53-4cbc-878d-0bf7845a6fca), [100%](https://www.pangram.com/history/1f9b8c8b-8811-4419-b200-9bd5b76c0c7d) |

Together with the three texts joined from passages about four different subjects (100% each) and the whole rewrites made in one go, with their own transitions (0% each): bad connections don't flip a text whose content is a person's, and good ones don't save a text whose content a model made up. Weak parts don't explain N4 either, since none of its four passages is weak alone. Mended joins were tested on one text only.

## 21:46 UTC: Joel's point about the flow holds; "whose ideas" was too strong

Joel (21:33): the AI shape can come out of the flow over several paragraphs though no single paragraph shows it.

**A mistake of ours first.** At 21:25 we wrote that the texts with a person's content passed although ChatGPT had made "its own plan". It hadn't: read side by side, all eight ChatGPT drafts bring the points in the person's order (0 to 2% of all pairs of points turned round). So those texts had a person's ideas *and* a person's flow, and couldn't tell the two apart. Two new tests can (`flow.py`, `flow3.py`; the new versions by Claude Sonnet through the command line, for this test only, never for training; then number 47; one try, 84 credits):

| Ideas | Flow | Human share of the whole text |
|---|---|---|
| a person's | **a model's own outline** (points shuffled, sorted by theme, thesis first, conclusion last; 15 to 70% of the pairs turned round) | [100%](https://www.pangram.com/history/c4dfb1a7-e6f5-45e3-b016-7d5be027ed78), [100%](https://www.pangram.com/history/966e66bc-690a-4503-b55e-a875d4fc92b4), [100%](https://www.pangram.com/history/70110370-5e94-4bda-a28e-63c3aee4f7df), [100%](https://www.pangram.com/history/cf8e6d26-a780-4088-afbf-d0fa353f419d), [100%](https://www.pangram.com/history/2f933bf0-445e-4c50-b6c5-a55d579fa553), [100%](https://www.pangram.com/history/12d45b8e-a7c6-41aa-84c0-973d1d855898), [100%](https://www.pangram.com/history/091e1da5-5fdb-4bff-a5c8-73b1842cf843), [100%](https://www.pangram.com/history/5a082e15-ace4-4d1d-85e7-0b59aa4ab2ae) |
| a model's | **changed to move like a person's piece** (thoughts running over paragraph ends, points of unequal weight, no rounding off, no summing-up; no claim added) | N4 [100%](https://www.pangram.com/history/eb9277b2-4def-49d6-826d-9f1830af44ab), N2 [60%](https://www.pangram.com/history/06bd8cfb-2b13-4c16-88e8-ae36b2af1370), N1 [0%](https://www.pangram.com/history/ad912653-9f77-455d-82eb-8b98dbf91b34), B003 [0%](https://www.pangram.com/history/3bbf837a-d2e6-4cde-ab07-ec2134822949), B041 [0%](https://www.pangram.com/history/67639c14-4550-4d6f-82f6-47bf2d406ea0) |

**What it says.** Both matter. A person's ideas pass even in a model's outline. For a model's ideas the flow is a real lever: N4 and N2 read 0% before, and N4 is the first whole text with a model's content that reads fully Human. That fits the earlier signs: N4's four passages pass alone and fail together, and the same words in another order gained up to 88%. Three of five stay at 0%, so either the flow wasn't changed enough or the ideas alone suffice there.

**Not a product yet:** N4's text is one try, in a sloppy forum voice with typos (8 broken places, 4 claims different), nobody would use it. Part of its pass may come from that voice.

**From elsewhere:** the IdeaLens paper (https://arxiv.org/pdf/2610.06778) reports that Pangram 4 flags only 8% of stories people wrote from AI-made plans, so AI ideas don't have to sink a text when a person writes it out. That is Pangram 4, not 4.2, and stories, not essays.

**What follows for the data:** pairs in which the AI side has a model's flow and the person's side a person's flow, same claims. Our pairs hardly have that: their AI sides keep the person's order.

## 22:42 UTC: every point said once: 3 of 16 whole texts a model made up now read Human (0 of 26 before; 1 of 5 with the flow changed by hand, in a sloppy forum voice)

Joel (21:59), on [N4 with mended joins](https://www.pangram.com/history/10b89bfd-83f6-4b6f-916d-8e048814e745): paragraphs 1, 2 and 4 say the same thing, "sees is equals is accountable" makes no sense, and **keeping facts must not mean keeping redundancy**. He is right on all of it. That text also ends on the opposite of its source ("just go meet" for "cancel a meeting"). We had drawn conclusions from a text nobody had read as a reader; a passage that Pangram calls Human isn't therefore a good passage.

The repetition was already in the model's draft, and our rule "every claim stays" made the rewriter carry it along.

**Test** (`once2.py`, `pickonce.py`): Claude Sonnet (command line, test inputs only, never training) wrote each of the 16 drafts a model had made up with every point made once: paragraphs that serve one point merged, announcing, summing-up and restating sentences gone, every number, example, condition and reason kept. That took out 4 to 29% of the words. Then number 47, four tries a text; Claude Haiku picked the try with the fewest claims different and places broken, against the shortened draft (never Pangram). One reading each, 110 credits.

| Draft | Words, before and after | Claims different / broken places | Human share of the whole text |
|---|---|---|---|
| N1 | 527 → 372 | 0 / 3 | [100%](https://www.pangram.com/history/0e601249-ac72-40a8-a173-aba9b54e6c69) |
| N2 | 525 → 452 | 1 / 1 | [100%](https://www.pangram.com/history/5598bf16-1138-4f0e-af1f-cea938ac4d37) |
| N4 | 531 → 473 | 0 / 2 | [100%](https://www.pangram.com/history/c4d5ae14-d593-4c0a-8a05-1cdc053dfb16) |
| B031 | 725 → 607 | 1 / 1 | [72%](https://www.pangram.com/history/20c37ea7-24df-4dae-94dc-746f99466db8) |
| B007 | 792 → 670 | 1 / 1 | [27%](https://www.pangram.com/history/c8a3789c-cc14-4a65-a320-7452d6b09612) |
| N3 | 508 → 451 | 0 / 2 | [0%](https://www.pangram.com/history/af413251-a610-4f45-b2ff-22e61c86e981) |
| B003 | 661 → 541 | 2 / 2 | [0%](https://www.pangram.com/history/56b6d877-174f-4e52-9ee0-0dcd47792e87) |
| B014 | 678 → 602 | 1 / 4 | [0%](https://www.pangram.com/history/bdf4056d-1e4c-4769-a1cb-e7c5202d3f8a) |
| B018 | 691 → 547 | 0 / 3 | [0%](https://www.pangram.com/history/c44f7f62-3da9-471e-b6e6-3d753a08b33e) |
| B019 | 758 → 627 | 2 / 3 | [0%](https://www.pangram.com/history/f4ddba92-7fa6-40be-bf9c-fc88388a6fda) |
| B020 | 679 → 597 | 4 / 4 | [0%](https://www.pangram.com/history/bc6f5b51-d267-4504-8f57-651428c88c3a) |
| B027 | 795 → 659 | 1 / 1 | [0%](https://www.pangram.com/history/ba47806c-30d7-4f26-8584-c7315abdc25b) |
| B036 | 698 → 670 | 2 / 4 | [0%](https://www.pangram.com/history/96c9b84a-46d6-4fc5-9e2e-0896a3d2d9c5) |
| B041 | 540 → 475 | 1 / 3 | [0%](https://www.pangram.com/history/dbece7e9-a747-4269-be65-ef99f9350317) |
| B042 | 640 → 587 | 2 / 1 | [0%](https://www.pangram.com/history/fa34fb8f-472c-4773-aff4-a5e65ed0d28a) |
| B045 | 787 → 678 | 4 / 0 | [0%](https://www.pangram.com/history/587ef11e-64d0-4f83-be97-f102f8e39222) |

**What it says.** As whole texts, N1 had read 0% in every version, N2 at best 88% (paragraphs shuffled), N4 0% except for the sloppy version of 21:46. Saying things once is the first change that makes several whole texts with a model's content pass without being hard to read. It isn't the whole answer: 11 of 16 stay at 0%, most of them the longer drafts (B…, 540 to 795 words).

**Limits.** One reading a text. The earlier 0% were mostly single tries, these are the best of four by facts; Pangram had no say in the choice. The texts are also a little shorter, but all have more than 420 words, and N4's verdict used to turn at about 300. By sentence count, models' drafts don't repeat themselves more than people's texts do (10% against 14% of the sentences, Sonnet's count, `again.py`): what differs is whole paragraphs circling one point.

**Not a product yet:** still 0 to 4 broken places a text.

**What changes.** (1) Fact checks no longer count a dropped repetition as a missing claim (`ccheck.py`, `pairsjudge.py`). (2) The training pairs: the AI side now gets a model's flow *and* a model's repetitions (announcing openings, closing sentences that say the point again, the same point from another angle further down, summing-up endings; nothing new in them), the person's side says it once (`aiflow.py`). So the rewriter should learn to cut them itself.

## 22:51 UTC: why did 11 of the 16 stay at 0%? What we see, and one cause tested

Joel asked for our assessment. All 16 rewrites were read side by side (by Claude, as a reader).

**1. The invented example is one cause, but not the main one.** 11 of the 12 longer drafts (B…) carry a made-up case with a name (Oakhaven, BeanCraft, Miriam, Alder Falls, Horizon Solutions…); none of the four N drafts does. In B007 the verdict turns exactly there: 191 words Human with high confidence, then AI from "let's say you have a fictional … store called BeanCraft". So the example was deleted from six rewrites, no word changed or added (`noexample.py`, 33 credits):

| Text | Words | Human share before | Without the example |
|---|---|---|---|
| B007 how a CDN works | 766 → 371 | 27% | [100%](https://www.pangram.com/history/a3387f3c-e0dd-424c-a43a-bded8f6b289b) |
| B031 how wetlands slow a storm | 680 → 533 | 72% | [83%](https://www.pangram.com/history/936a2e9c-0df0-44ae-9474-c9908f0ab397) |
| B003 four-day week | 619 → 485 | 0% | [0%](https://www.pangram.com/history/475b19a0-77ed-4c8c-9f6c-0032fae491c9) |
| B018 services only online | 648 → 573 | 0% | [0%](https://www.pangram.com/history/7fcc7142-19be-4555-9d67-c3e23b3c1d0e) |
| B019 library workshops | 723 → 566 | 0% | [0%](https://www.pangram.com/history/681592de-0a82-4626-a8db-6a78c5d1189b) |
| B041 emergency fund | 504 → 470 | 0% | [0%](https://www.pangram.com/history/c75330e0-4539-439d-b2cb-8d3a18a215a4) |

B007 also became much shorter, so its 100% is no proof by itself.

**2. The kind of text.** Texts that explain how a thing works do well: headphones 100%, CDN 100% without its example, wetlands 72 to 83% (the explainer on confirmation bias, almost all invented examples, 0%). Texts that argue for something: 1 of 5 (meetings). Instructions and plans: 1 of 6 (saving electricity). The travel piece: 0 of 1.

**3. Our reading of it (a guess, not tested):** in an explainer the facts themselves give the order, a person would write much the same. In an essay or a guide the model chose what to say, and it chose the complete, even set: a scene to open with, three or four reasons of equal weight, an invented case, the objection "it costs money" with its answer, a closing appeal. B003, B018, B019 and B020 all have exactly that skeleton. Our rewriter changes sentences and leaves the skeleton. Saying things once doesn't touch it either.

Sixteen texts are few, and the groups were formed after seeing the results.

## 27 Dec, 00:15 UTC: AI versions with a model's flow and repetitions; the outline test is waiting

**Outline test** (`skel.py`): eight drafts that stay at 0% were written again by Claude Sonnet (test inputs only) with every point once *and* without the model's skeleton: no opening scene, no equal reasons, no invented example, no objection paragraph, no closing appeal. Number 47 rewrote them; four of them (B003, B018, B019, B041; `checks19.json`) were sent to Pangram at 23:30, but the site had signed the account out, so the results aren't read yet. To the eye number 47 made two of them worse ("blehness", "form wotsit"): the source was plain correct English.

**AI versions** (`aiflow.py`): 3,055 of 3,659 articles got an outline (gpt-oss-20b, sentence numbers only; 41% of the sentence pairs turned round), paragraphs and repetitions by Gemma 12B. Claude Haiku's check: only 555 of 3,040 keep the facts (nothing missing, at most one claim changed, added only vague padding: `pairok.py`); on average 7 differences a text. So Gemma mends 2,378 of them from the list (`mend.py`; trial: 23 of 90 good afterwards, 98% of the words unchanged), Haiku checks again, and another reading drops texts that don't hang together (`sense.py`), above all stories told out of order. A first version repeated sentences of the prompt (5 to 10% said twice); mended before the full run (1%).

## 27 Dec, 01:15 UTC: Joel's own rewriting of the emergency fund text, taken apart

Joel took our 0% version of B041 and rewrote it himself (`joel-B041.json`; less redundancy, better connections, clearer). Three stages: v1 [0%](https://www.pangram.com/history/9778bc29-6399-4d04-abb6-b754b25ffd30?ucc=FwKYsQeEy64) (all of it "Low" to "High" AI, most of it Low), v2 after one small change [100%](https://www.pangram.com/history/fc5ae252-b041-4d99-a21b-bc1a3ac72725?ucc=FwKYsQeEy64), v3 [100%, all High](https://www.pangram.com/history/02f17115-3027-4257-8820-7598eb498433?ucc=FwKYsQeEy64). These links and all below are in his other Pangram account.

**1. Which change turned it?** (`checks20.json`, one reading each)

| Text | Human share |
|---|---|
| v1, only "Write that down." taken out | [52%](https://www.pangram.com/history/7c4217dd-608f-4c32-9c13-0ca88b6c8675) |
| v1, only the definition ("An 'emergency' is going to be…") turned into the purpose ("The point of such a fund is…") | [100%](https://www.pangram.com/history/1dbd427a-4c3a-4f4c-8c5e-06c5cb6d3e88) |
| our version, his 1st paragraph for our first three | [0%](https://www.pangram.com/history/e9044b61-9f9a-4a01-9624-a3ceac2c8b7f) |
| our version, his 1st and 2nd paragraph | [0%](https://www.pangram.com/history/0d9d906a-64f8-4aab-af6a-6650a4739a3c) |
| our version, his 1st to 3rd paragraph | [46%](https://www.pangram.com/history/d3fad916-0d19-484a-934b-0db81902680c) |
| his v3, our first three paragraphs for his 1st | [0%](https://www.pangram.com/history/1ac534c2-31d9-4bce-ba24-97fb8fbd819f) |
| our version without its 2nd paragraph | [0%](https://www.pangram.com/history/62032f31-3702-4ab2-bcef-4696134741a7) |

No single change does it. The small change tipped v1 because everything he had done before had already brought it to the edge; the same paragraph put into our version changes nothing. The verdict adds up over the whole text.

**2. What he left out.** Claude Sonnet's list: against the draft with every point once, v3 lacks about a dozen smaller points (examples of sinking funds, "$10 or $20", more on high payments and less on low ones, another bank, the label "Emergency Only", an urgent trip, what a small fund does for you, "write it down" …). Put back (`checks21.json`, `checks22.json`):

| Text | Human share |
|---|---|
| v2 + the examples of sinking funds | [100%](https://www.pangram.com/history/c2b8cea3-6b29-408b-bc1a-81e45b084e27) |
| v2 + the urgent trip | [77%](https://www.pangram.com/history/17552a38-eb3a-411f-8d96-fd270c4b801f) |
| v2 + "$10 or $20" | [77%](https://www.pangram.com/history/0b7999f5-bf69-4a18-8a10-5da6c9c46908) |
| v2 + what a small fund does | [0%](https://www.pangram.com/history/da4f6d5d-6dec-4991-a44e-db1ad4715757) |
| v2 + all of these | [0%](https://www.pangram.com/history/f73e582d-0c95-4cd7-bf73-0d60c7742243) |
| v3 + the examples | [100%](https://www.pangram.com/history/bece0f11-1b57-41ed-8255-ccaf59bfbe86) |
| v3 + what a small fund does | [100%](https://www.pangram.com/history/f285cb34-2429-4248-8e73-497a0339d3c2) |
| v3 + all of these | [51%](https://www.pangram.com/history/d094b7d6-f0cc-4a38-a5d7-bcc5a3492a8b) |
| v3 + every dropped point, worded by Claude | [0%](https://www.pangram.com/history/540dbe52-ab86-4b26-b39c-8b1df2d6a8a7) |

Every point the model chose weighs a little, and together they turn the verdict. v3 can carry one of them, not all. So for drafts a model made up, "keep every fact" and "read Human" pull against each other; a person who edits such a draft chooses. In the last row part of the effect may come from Claude's wording.

**3. The outline test of 26 Dec: not confirmed.** The four drafts without the model's skeleton, rewritten by number 47: [0%](https://www.pangram.com/history/b8d495bb-1b26-4c97-b6fd-9cbe69472170), [0%](https://www.pangram.com/history/1ce1910e-0a37-4293-9598-d0ffd1e70a54), [0%](https://www.pangram.com/history/9f9574c2-fb1a-4d21-8452-ad946275bc10), [0%](https://www.pangram.com/history/9ca56345-d345-4ded-a0a2-1828913da05c) (B003, B018, B019, B041). They kept every point.

**What follows.** The examples our model needs are AI drafts edited by people: that is what Joel did here. Existing collections: Beemo (https://huggingface.co/datasets/toloka/beemo; the people's edits are MIT, the prompts and human answers CC BY-NC and not to be used), LAMP (https://arxiv.org/abs/2409.14509; 1,057 paragraphs edited by 18 writers; about a third drafted by Claude, which we'd leave out). First look at Beemo: many edits are light. Next: do such edited texts read Human at all?

## 27 Dec, 01:27 UTC: do AI drafts edited by people read Human? About 19 of 42

Beemo (people's edits MIT; texts not copied here, only their numbers). One reading each, about 130 credits, in Joel's second Pangram account. Claude Haiku counted the claims of draft and edit.

- **First look**, ten articles of 270 to 450 words, chosen before the claims were counted: 7 of 10. 215 [100%](https://www.pangram.com/history/7fa98e0f-e248-4aee-a324-67d7d7fd3846), 1655 [100%](https://www.pangram.com/history/d356d955-62c6-4886-afda-938146892050), 656 [100%](https://www.pangram.com/history/f74879dd-94b1-4b67-9443-0267dd76d884), 1627 [100%](https://www.pangram.com/history/4b44dbed-777d-4c87-9a98-d689475ad758), 837 [100%](https://www.pangram.com/history/2458763d-6727-4273-9ec9-d687650129fa), 879 [100%](https://www.pangram.com/history/6fbc2b79-652f-4222-bd07-3176ea4301a2), 1625 [0%](https://www.pangram.com/history/4dee334e-c52c-4a16-bf05-2519c2921968), 722 [0%](https://www.pangram.com/history/7804615d-c4eb-4e4d-a693-18719ce9805e), 604 [100%](https://www.pangram.com/history/cf0e40a6-f56e-4d47-930f-bcd1cdebddd1), 669 [0%](https://www.pangram.com/history/e01f5ee3-794f-4dec-ad28-8fe2b60d2c36)
- **Nothing added, at most one claim lost, at most one changed** (12 texts, 150 to 400 words): 4 of 12. 222 [0%](https://www.pangram.com/history/94da96f5-76ed-45ac-932e-f123c489c0b2), 1562 [100%](https://www.pangram.com/history/04d290c9-8ef0-492a-9648-a6bfafa0f030), 456 [0%](https://www.pangram.com/history/24a52adf-cc9c-401a-909b-fc43269774ea), 234 [0%](https://www.pangram.com/history/bfef7722-1cc2-4320-8701-d036f10f0936), 45 [0%](https://www.pangram.com/history/2b0b3139-a1ea-4567-983d-c58ebef654f9), 1588 [100%](https://www.pangram.com/history/d7bbda00-fe23-437e-9daa-aad9e80e365e), 1920 [0%](https://www.pangram.com/history/f44922f2-9c29-414c-b494-6662b7a2798e), 1328 [0%](https://www.pangram.com/history/16d40130-5b2a-4316-ac6c-8c57583f8f43), 440 [0%](https://www.pangram.com/history/ff1b921e-377f-4fd1-b8f4-ca404ba11bf3), 1173 [100%](https://www.pangram.com/history/ca427890-5a09-4dfb-9f7c-b3bd5b12c919), 663 [0%](https://www.pangram.com/history/2802d1aa-5ca3-4514-b46f-e0329c1e7780), 1467 [100%](https://www.pangram.com/history/0754e80d-4261-40b7-9775-acc2cb81ef3e)
- **Three or more claims added**, at most one lost (12): 4 of 12. 1367 [0%](https://www.pangram.com/history/40bdedea-4d50-452a-85ee-3b73bd712b64), 1645 [0%](https://www.pangram.com/history/884a6bea-fce4-450d-89b1-c7d4cec61f40), 1572 [100%](https://www.pangram.com/history/a39d3c22-ed11-4940-85fb-82433a1cb198), 1241 [0%](https://www.pangram.com/history/79ba9c09-0bbd-470f-a218-2caedb496b1c), 482 [100%](https://www.pangram.com/history/9c60d9fb-339c-4590-8dc4-b2c6c9a89a4c), 1390 [0%](https://www.pangram.com/history/740096b1-250e-42fc-8416-9b6408cfec6c), 740 [0%](https://www.pangram.com/history/6d5b79e1-cf96-45b4-8daa-8467688b960f), 216 [0%](https://www.pangram.com/history/18b4b30a-a91e-4b67-9f9d-b8d4f304bd51), 1611 [100%](https://www.pangram.com/history/49219189-5e50-411d-8dd6-652588eaee59), 1636 [100%](https://www.pangram.com/history/4f83113c-d0c2-4ad4-8cc4-a15688a09752), 11 [0%](https://www.pangram.com/history/093a5b55-5491-464f-88cf-7348b92054d5), 1635 [0%](https://www.pangram.com/history/36842f32-d020-4a86-acc5-56500b51306d)
- **Nothing added, three or more lost** (8): 4 of 8. 1289 [100%](https://www.pangram.com/history/2db123fb-4ccf-400c-b759-7b5fead8fb2a), 443 [0%](https://www.pangram.com/history/4e09153d-5e6a-499e-bacc-e19ee4a8642c), 715 [0%](https://www.pangram.com/history/638ce18b-9579-4efb-82b4-e0602bcc626c), 636 [100%](https://www.pangram.com/history/1a9d1472-6525-48ed-8ec4-58b67c3375c6), 1274 [100%](https://www.pangram.com/history/6184cbd2-c62c-4ca3-85cf-4e5e8e53e718), 378 [0%](https://www.pangram.com/history/2153018a-e227-4df2-a47d-4a1cff8ae80d), 1055 [0%](https://www.pangram.com/history/717a4bc2-57d2-4ab0-8fcc-5aeecccfac52), 1294 [100%](https://www.pangram.com/history/459b253c-3a41-4459-b6b8-3e08334aeed4)

**What it says.** A person can keep every claim of an AI draft and the text reads Human: four did. But most didn't manage, though they are people and rewrote a good part of the words. Leaving claims out or adding some made no clear difference in groups this small. That corrects the impression from Joel's text (01:15) that details have to go: in his text they weighed, but it isn't a rule.

**As training pairs:** 664 of the 2,187 may be used by licence (Llama 2 and what is built on it forbids training other models with its output), have 60 words or more and are edited by more than about a sixth; on average the people lost 2.8 claims, added 2.8 and changed 1.4. 191 add nothing. Too few and too often read as AI to carry the training; at most a small extra.

## 27 Dec, 01:42 UTC: Joel's cuts were an editor's cuts; his 251 earlier edits collected

**Joel (01:30):** he cut details because they were useless or contradictory, as any good editor would, not to pass Pangram ("a percent OR $10 or $20" contradicts itself and doesn't fit the sentence after it). Details that matter can go back in and it will still pass if done right.

**Tested, and he is right:** two details that help the reader, put where they belong and joined to their sentence (what sinking funds are for; why even a small fund changes something), back in his v3: [100%, all High](https://www.pangram.com/history/b8a79754-9be0-43e0-9dae-4bf08c6baf1c) (`checks25.json`). At 01:15 we had put five back in brackets or as loose sentences, among them the contradictory one, and got 51% and 0%. So the conclusion "every detail the model chose weighs a little" was drawn from badly placed details.

**His earlier edits** (`joelpairs.py`, `joel-pairs.json`): 251 pairs from the review pages in joel-articles (AI text, his version, his comment), 150 with a Pangram link; median 93 words, 41 of 200 or more; romance 59, inner-signal 58, neuro-de-armoring 47, bad-trips 42, others 45. Earlier readings of 112 of them: `articles/bad-trips/humanize/h46-20261112/his-fixes/HOW-HE-FIXES.md` in joel-articles. His series of tries in his other Pangram accounts aren't in there.
They can't be training texts as they are: most of the AI sides were written by Claude, whose output doesn't go into training. They serve as examples for the editing step and as a yardstick.

**An editor after his examples** (`editor.py`): Claude Opus got his own words about his edits and eight of them, and edited ten texts that read 0%: once number 47's rewriting, once the draft itself. By eye the edits are good: 3 to 47% shorter, point first, connected, invented examples gone; Sonnet finds 0 to 3 useful points missing and 0 to 5 shifted in meaning a text. Pangram: 0 of 20.

| Text | 47's rewriting, edited | Draft, edited |
|---|---|---|
| N3 | [0%](https://www.pangram.com/history/77e95f89-890d-4a24-a4d6-e51549141bce) | [0%](https://www.pangram.com/history/35d0ab30-4bc1-4640-9ccc-7e3037a31f02) |
| B003 | [0%](https://www.pangram.com/history/d9cd6bc9-611b-4a36-8c28-b030cbdb0111) | [0%](https://www.pangram.com/history/7c29e8ae-2827-43df-9ac8-3cddbd2c68ea) |
| B014 | [0%](https://www.pangram.com/history/c752296a-fe9d-4230-8c38-80c15189882b) | [0%](https://www.pangram.com/history/ba74b0ce-757a-495e-b378-669f2c669755) |
| B018 | [0%](https://www.pangram.com/history/e3922775-7519-47b4-a84c-7c9b2fb2e57f) | [0%](https://www.pangram.com/history/41d8f620-36a1-4420-83e0-059d976c5aab) |
| B019 | [0%](https://www.pangram.com/history/c471689b-9606-4b76-8e0a-ab2c1b461a80) | [0%](https://www.pangram.com/history/eaf80ab3-1517-4061-83c4-c6555eb6985a) |
| B020 | [0%](https://www.pangram.com/history/e6398f39-b0a3-4ba2-9f3e-fd680300d716) | [0%](https://www.pangram.com/history/31222dfd-2a94-4717-b2fd-6fd18ae215df) |
| B027 | [0%](https://www.pangram.com/history/0e7d251e-33ff-4bfe-9db8-5d368c05a1cf) | [0%](https://www.pangram.com/history/bc1682bf-8161-4a56-8fbe-4f14575e540a) |
| B036 | [0%](https://www.pangram.com/history/77e3f4a7-5529-468f-89d5-b69dad5a7b8b) | [0%](https://www.pangram.com/history/43c7343d-09fd-4158-ae45-55733396e5fd) |
| B042 | [0%](https://www.pangram.com/history/52b152d5-e10b-41d0-b85c-8d2e85f3c48d) | [0%](https://www.pangram.com/history/ece252f3-019f-42c0-bd08-ada50df22db6) |
| B045 | [0%](https://www.pangram.com/history/0bf9d391-03a4-4725-a245-d7a1708e0bf2) | [0%](https://www.pangram.com/history/02969c5d-d192-45ae-930d-7337979a7d7d) |

So good cuts alone don't do it when Claude also words the sentences. The order to try: first the edit, then our rewriter for the wording. Edited drafts of all 16 (`t-ed.json`) wait for number 47 and the 14B on the rented machine.

**The rented machine** ($1.54 an hour) is training until about 02:15, writes the test texts and is given back by itself (`guard.sh`) fifteen minutes after its last job unless new work is ready.

## 27 Dec, 01:52 UTC: Joel's versions as the human side; what the rule on Claude's output says

**The rule isn't new.** Anthropic's policy of 15 September 2023 already forbade using results to train an AI model (https://www.thomsonreuters.com/content/dam/ewp-m/documents/thomsonreuters/en/pdf/third-party-restrictions/anthropic-aup.pdf), so did the one of June 2024 (https://www.anthropic.com/legal/archive/09419cb2-b39f-4cec-93e5-167f598f6520) and the one in force since 8 December 2026 (https://www.anthropic.com/legal/aup), without prior authorization. The help page (https://support.claude.com/en/articles/12326764-can-i-use-my-outputs-to-train-an-ai-model) allows some narrow tools and names models for open-ended writing and outputs as training targets among what isn't allowed. What people protested about in December 2026 is something else: the next Opus will refuse research on pretraining. So Claude's older drafts stay out too.

**Joel's idea (01:44), the other way round:** he proposed to have another AI rewrite Claude's drafts. Instead the open model writes the AI version from *his* finished text: Claude's draft isn't used at all, and both sides say the same, without what he added or cut on the way. `joel-human.json`: 92 of his 251 versions (40 words or more) in which fewer than a fifth of the six-word runs still stand in the draft, about 11,000 words. AI versions by Gemma 12B and Mistral 24B are queued on the rented machine (`after15.sh`), then Claude Haiku checks the facts. They are for a short last stage of training after the 14B's.

## 27 Dec, 02:05 UTC: the paragraphs with Claude's wording left, for Joel to rewrite

Joel (01:55) wants to rewrite what still reads like Claude's draft. `joel-rewrites/claude-wording-to-rewrite.docx` holds the last version of 145 of his texts (21,648 words); runs of five or more words that stand in the draft and not in the article as it was before Claude's work are marked yellow (12,774 words). Part 1: 42 texts with little yellow (1,396 words of 7,218); part 2: 37 (1,403 of 3,149); part 3: 66 (9,975 of 11,281). `key.json` matches the numbers to the review pages; `build.py`, `mk.py` make the file.

`joel-human.json` is now the 86 distinct texts of 40 words or more with next to none of the draft's wording left (11,314 words; instead of the 92 of 01:52, which had doubles and a looser measure). Whatever Joel rewrites joins them.

## 27 Dec, 02:55 UTC: edit first, then our wording. The first whole AI-made texts that read Human, keep the facts and read well

**The way:** the model's draft is edited by Claude Opus after Joel's examples (`editor.py`, `editor2.py`; point first, connected, said once, useless parts gone: 14 to 49% shorter), then one of our models words it. Eight tries a text; Claude Haiku picks the one with the fewest claims different plus places broken against the edited draft (for the 14B none that copies a fifth or more of the six-word runs); one Pangram reading each. Pangram has no say in the choice.

- **47:** the 4B after its rounds. **14B:** Qwen3-14B trained tonight on 7,304 pairs of whole articles, 634 of them with a model's flow and repetitions; no rounds. **47+Joel:** number 47 after a short round on 114 pairs from 77 of Joel's own texts.

| Text | 47 | 14B | 47+Joel |
|---|---|---|---|
| N2, explains (headphones) | [80%](https://www.pangram.com/history/1b165ea9-7564-4a64-93b3-1c783e47aa48) | [100%](https://www.pangram.com/history/df7195d6-7821-442c-8521-f5c24a6ce635) | [0%](https://www.pangram.com/history/5d9d4855-f2d1-4a65-911b-1ae2dba92dda) |
| B007, explains (CDN) | [100%](https://www.pangram.com/history/afd9ff3e-a0b8-4f3d-a012-c53bd9e84393) | [100%](https://www.pangram.com/history/374766c8-6b9c-45eb-aaa1-d87e0c6e381c) | [84%](https://www.pangram.com/history/043f6100-d1a2-464b-a412-0155c7d6086e) |
| B031, explains (wetlands) | [0%](https://www.pangram.com/history/1a48906d-fee2-4cfb-a5c3-9bda1d2e3a0b) | [100%](https://www.pangram.com/history/212114b2-fa57-4f95-a770-b7e6b4f8d5e9) | [100%](https://www.pangram.com/history/19824730-0755-49cc-82dc-b41b29c02410) |
| B027, explains (confirmation bias) | [100%](https://www.pangram.com/history/80edbaf4-5d4a-4fdf-910c-034d25c44e05) | [69%](https://www.pangram.com/history/c2b92bcf-2b79-4f58-a317-433354ca14ec) | [76%](https://www.pangram.com/history/56f466bc-03a5-4875-a825-7ab8a5978ab8) |
| N1, advice (electricity) | [100%](https://www.pangram.com/history/2a66d04f-933c-4c85-a918-19050eeb8e93) | [71%](https://www.pangram.com/history/045d7f9e-b84c-49df-9cdc-3f9b6202ee7b) | [100%](https://www.pangram.com/history/9c4c3b56-f3fe-4076-97d2-fffba938f52e) |
| B041, advice (emergency fund) | [0%](https://www.pangram.com/history/328ecfec-5a05-4aee-81d9-b7c4aa7b6021) | [0%](https://www.pangram.com/history/a687ddc3-03c2-456b-9cea-bfc550741291) | [0%](https://www.pangram.com/history/8ac864e3-75b0-4adb-868b-a9b65dd313ef) |
| B042, advice (rail weekend) | [34%](https://www.pangram.com/history/6660765f-ef0e-4195-9976-290424bb265c) | [0%](https://www.pangram.com/history/f003a22f-4208-4035-addf-d28d8f91e340) | [0%](https://www.pangram.com/history/c3784350-b556-499c-8ca3-f9e96b2e6f9c) |
| B045, advice (household papers) | [0%](https://www.pangram.com/history/f2b9010b-8b63-4b3d-b198-6e53f345c75f) | [0%](https://www.pangram.com/history/6811de22-98f7-4896-9783-fc981e7e5838) | [0%](https://www.pangram.com/history/a66ab7f4-1e0d-4f22-b51a-b7a1a4c829cf) |
| B036, report (documenting tasks) | [0%](https://www.pangram.com/history/cb3b0af6-aa8b-4442-a44b-9b7be6c39075) | [0%](https://www.pangram.com/history/da5c9db7-98bb-4301-8f28-b75ae56573f5) | [0%](https://www.pangram.com/history/65e19f1b-58dd-424e-84ae-dcd92d112b28) |
| B014, report (rental programme) | [0%](https://www.pangram.com/history/07359045-10dd-42c4-bced-2a8f9590fcbc) | [0%](https://www.pangram.com/history/d320c231-e6d6-4084-92bd-35096b7b4861) | [0%](https://www.pangram.com/history/8a7cb806-d0b9-4aa1-a11b-fd49f703d30e) |
| N4, argues (meetings) | [0%](https://www.pangram.com/history/d191f555-09be-4b25-a177-0a31681cf636) | [0%](https://www.pangram.com/history/8192e683-9c5f-4bf6-9cfa-25526d372ec2) | [0%](https://www.pangram.com/history/52a0118f-f3d8-4795-ac36-840ddc6c4c22) |
| B003, argues (four-day week) | [0%](https://www.pangram.com/history/6ba23ad7-cb56-4b39-a308-52d0a868805c) | [0%](https://www.pangram.com/history/cb68ea78-e4ab-44f5-b291-1321932170f9) | [0%](https://www.pangram.com/history/4fc82a87-1339-40b3-bb6f-627ef66c3dd6) |
| B018, argues (services offline) | [59%](https://www.pangram.com/history/bb4c33f3-eaad-4470-92cb-5977790045c2) | [0%](https://www.pangram.com/history/4b286649-d2da-4c41-9ac0-4aabfae821f9) | [0%](https://www.pangram.com/history/efbbf6f1-3c8e-4d32-9e42-7d8e0b1a8288) |
| B019, argues (library) | [0%](https://www.pangram.com/history/b680d659-505e-4c3f-913c-81a9548be300) | [0%](https://www.pangram.com/history/b55bebcb-61fa-4ac9-8ff8-36f968e99393) | [0%](https://www.pangram.com/history/ab7a1078-adf9-4def-9b01-0cd2c2576278) |
| B020, argues (repair) | [7%](https://www.pangram.com/history/91b3086e-bacd-45d5-b905-a3f0f76c44e2) | [0%](https://www.pangram.com/history/9227a8db-0a7a-4dae-8ee6-6e79b4781fac) | [90%](https://www.pangram.com/history/d2c18ef8-a436-4d15-b52f-17a58361e664) |
| N3, travel (Porto) | [0%](https://www.pangram.com/history/3be4bf1c-3896-4f21-af44-70087e1d9baa) | [0%](https://www.pangram.com/history/00b674b4-a744-416a-a763-4c46bfaae62a) | [0%](https://www.pangram.com/history/c39730fd-64f5-4029-adcf-fdc440ab275a) |
| **Fully Human** | **3 of 16** | **3 of 16** | **2 of 16** (B020 at 90% still says "AI Detected") |
| Claims different / places broken in the picked try | 0.7 / 1.1 | 1.9 / 0.7 | 1.5 / 0.6 |
| Would a magazine print it (Claude Sonnet, blind: ready / needs an editor / no) | 0 / 11 / 5 | 2 / 14 / 0 | 0 / 13 / 3 |

**What is new.** The 14B's N2 and B007 read 100% Human as whole texts, have 0 and 1 claims different from the edited draft, 0 and 1 small slips, and read well; Sonnet would print B007 as it is. That hadn't happened with any text a model made up. The 14B gets there without a single round against a detector.

**What it depends on is the kind of text:** all four explaining texts pass with at least one of the models; of the twelve others only N1. Texts that argue, advise or report stay at 0% almost everywhere, whichever model words them. (Joel's own rewriting of B041, advice, passes.)

**The 14B on unedited drafts** (`checks28.json`, not run on Pangram): 7.8 claims different on average over all tries, and in 5 of 16 picks it mostly copied (74 to 100% of the six-word runs). The edit step helps the facts too: 3.9.

**Joel's texts as a last round:** no gain on number 47 (2 against 3, a difference that means nothing at this size); its prose got longer-winded. On the 14B the round ran but the disk was full and the result was lost; not repeated, since the first gave nothing. 77 short texts are too few to judge.

**The merge of the 14B first failed** (wrong base model in `merge.py`'s default), which cost ten minutes of machine time.

**The rented machine was given back at 02:58 UTC** (about $17.18 for the whole rental since 15:48 UTC on 26 December; nothing of that run is still rented). c50, d14, g1 and g2 were compared with the machine's copies first and are whole on the HDD. Number 47 plus Joel's texts (`j47`) was left behind on purpose: it gave no gain, it takes two minutes to train again from m47 and `trainj.jsonl`, and copying it was holding the machine. The release itself was held up by `drive.py`, which was still copying the 14B's checkpoint (optimizer state, 3.8 GB, of no use): **before the next rental, make `drive.py` skip `checkpoint-*`.**

**Next:** the wording model was trained on Gemma's loose, repetitive versions, and now gets tightly edited drafts. New pairs should have an AI side edited the same way, by an open model, above all for texts that argue and advise.

## 27 Dec, 03:25 UTC: why the arguing and advising texts fail: three checks, one wrong guess caught

**1. Is it the length, or are the sentences not good enough yet?** The 14B's thirteen texts that weren't fully Human, cut in two at a paragraph end, each half read alone (`checks31.json`, 75 credits; the second half of B045 wasn't read back):

| Text (14B, 27 Dec 02:55) | Whole | First half alone | Second half alone |
|---|---|---|---|
| B003 | 0% | [100%](https://www.pangram.com/history/1b61cd1f-d8e3-43c5-bfa5-a7c527eeca57) | [100%](https://www.pangram.com/history/1c5ccae3-2632-4867-9920-13c12a9f5c3e) |
| N1 | 71% | [100%](https://www.pangram.com/history/45b54850-b5a2-43cc-8530-1a95f6fb4938) | [100%](https://www.pangram.com/history/284581f2-6f26-4b86-8d0f-268560476261) |
| B018 | 0% | [100%](https://www.pangram.com/history/c7b5d73e-d568-4628-be63-7a5ab233c140) | [75%](https://www.pangram.com/history/0a1fad1b-c0d1-4710-bfe4-03b730550365) |
| B027 | 69% | [100%](https://www.pangram.com/history/67bd26a4-cfa2-47af-acd6-dd2f99313f77) | [0%](https://www.pangram.com/history/d2bb4a3f-5198-4719-a22a-071226252526) |
| N4 | 0% | [0%](https://www.pangram.com/history/9eade4c7-cd93-4fb0-b975-33ec7057ee9f) | [100%](https://www.pangram.com/history/5f356e78-d5d7-41ac-8cb0-567f6bff1e40) |
| B019 | 0% | [84%](https://www.pangram.com/history/2e0357da-4be8-44f1-b9d8-b9e6015825c9) | [0%](https://www.pangram.com/history/5307835c-d095-4f47-a523-17b3aa479ccd) |
| B036 | 0% | [0%](https://www.pangram.com/history/999cfe87-5da0-4ca2-97db-b6390d3c090e) | [28%](https://www.pangram.com/history/72a11426-0841-4f52-ade1-2f89d3bf6087) |
| N3 | 0% | [0%](https://www.pangram.com/history/0860b2e8-0fcd-457b-a0d6-38c335934508) | [0%](https://www.pangram.com/history/58d4f70b-1e40-4e72-9b67-40543e3015da) |
| B014 | 0% | [0%](https://www.pangram.com/history/a4dd52cd-2896-4aa1-b2b7-64195cc704f0) | [0%](https://www.pangram.com/history/085a80a7-c886-42f4-a245-ebb0fb6fc150) |
| B020 | 0% | [0%](https://www.pangram.com/history/58ced539-b367-46ff-ba34-e6f3789f9cb5) | [0%](https://www.pangram.com/history/50e5f776-5559-4591-b69f-833e5c3a4c47) |
| B042 | 0% | [0%](https://www.pangram.com/history/d821647a-e7b3-4307-8bcd-78ee2af55e81) | [0%](https://www.pangram.com/history/7fed12a7-9260-4f0c-a164-214d374d6fb5) |
| B045 | 0% | [0%](https://www.pangram.com/history/76236fd6-c0f6-40fe-8225-9ac0943e2767) | not read back |
| B041 | 0% | [0%](https://www.pangram.com/history/09b12988-bd4c-46fe-9021-7f15895ca9f5) | [0%](https://www.pangram.com/history/98afa2e0-a283-4a49-87e9-8bf84a21e9be) |

In three texts (B003, B018, N1) the halves pass or nearly pass and the whole doesn't: there it is the flow over the paragraphs, as Joel said on 26 December. In the other ten at least one half of 150 to 400 words is already AI by itself. So for most of these texts the 14B's wording isn't good enough yet even at a short length; making the text shorter wouldn't help them.

**2. A guess that looked right and isn't: copying.** Halves that fail keep more of the edited draft word for word (25% of their words stand in runs of six or more, against 14% in halves that pass; it tells them apart in 83% of the comparisons, `halves.py`). The same goes for our training pairs, where 20 to 33% of the person's words stand in such runs (45 to 47% in the versions with a model's flow). It would have been the reason for a whole new training set. So the other seven tries of six texts were read too (`checks32.json`, 200 credits), where the subject is the same and only the wording differs: there the try that copies more is as often the more Human one (54% of 61 pairs). **Copying is not the cause**; subjects that are easy to reword are simply the easier subjects. New words, sentence length, commas, contractions, questions, "you": none of them tells the tries apart either (38 to 65%).

- B003: [0%](https://www.pangram.com/history/0a04aced-15e6-4ab8-a305-5f36d1c8e029), [0%](https://www.pangram.com/history/0aa7b3a7-c5e2-41bb-954c-14325a085e90), [0%](https://www.pangram.com/history/74560819-11ec-4104-9dbe-b3aa4f965f71), [0%](https://www.pangram.com/history/dfc09566-a06f-4de9-ac62-47f2d67025c4), [0%](https://www.pangram.com/history/fc4337a5-e73f-4fd9-b981-99f98c055770), [0%](https://www.pangram.com/history/415bef8a-fc62-4424-8826-c9174a1835fe), [0%](https://www.pangram.com/history/9b4b2ae5-96ec-4874-95ec-ba239175793c)
- B018: [0%](https://www.pangram.com/history/eeb29ff1-f35d-44cc-b9b8-518153394b02), [66%](https://www.pangram.com/history/4bc7dd36-196a-4a53-bab7-b12b6d657187), [100%](https://www.pangram.com/history/fd7fe541-495b-4bf6-a670-316729b7fc82), [0%](https://www.pangram.com/history/2a8ff444-d422-4174-a8d1-9c16c1c42794), [19%](https://www.pangram.com/history/50263d20-dbfc-489f-a309-c636d4870185), [87%](https://www.pangram.com/history/7a671805-5301-49ff-8ef8-915aa2e8726e), [20%](https://www.pangram.com/history/ae920e07-004b-42eb-9c98-f4870e0fe9f5)
- B020: [0%](https://www.pangram.com/history/7557df44-6193-4270-8679-b65d1e454178), [0%](https://www.pangram.com/history/0a859567-dbce-46d7-95cb-9d9f4d32f9c0), [0%](https://www.pangram.com/history/75a50d88-45ab-4b90-aa72-4a775c8aa094), [0%](https://www.pangram.com/history/1cd601e9-fde3-4776-b741-ec48f12cd93f), [0%](https://www.pangram.com/history/39e3939f-25ad-4a42-b112-9853c451d30d), [79%](https://www.pangram.com/history/76931fe5-6aeb-4b83-968b-5fd52c73f790), [36%](https://www.pangram.com/history/5800881f-0630-45df-90f2-a2eaab286ebe)
- B041: [0%](https://www.pangram.com/history/ad9b6b30-add0-4c1c-bcd1-81496c73a96b), [36%](https://www.pangram.com/history/a47fea78-d2b8-405a-94fa-bf19f3d2c095), [0%](https://www.pangram.com/history/aa9945c6-7d98-4f80-b00c-9b5875938ac5), [58%](https://www.pangram.com/history/f3f15ef0-5e73-4214-bfe7-0fa378d05311), [0%](https://www.pangram.com/history/44715927-7370-40c5-b44f-10f489e85f62), [0%](https://www.pangram.com/history/bc05787a-0535-41c8-b854-6ffa7c1bc89f), [15%](https://www.pangram.com/history/e4e934e5-5575-4744-9b4d-ed709e2ff3ee)
- N3: [0%](https://www.pangram.com/history/b0e73974-87a0-4066-8934-0202f56d218e), [0%](https://www.pangram.com/history/0f87bc99-30bc-491e-b942-741961b8ccf2), [0%](https://www.pangram.com/history/c4afa73d-1fc2-4c36-a57a-03f22c741f04), [0%](https://www.pangram.com/history/c4662109-e0f0-47ff-9d64-ed5cc3b8ace7), [0%](https://www.pangram.com/history/8a7be59b-7df7-4690-899e-83e7d68d0d13), [0%](https://www.pangram.com/history/fe6c4dcd-2d25-4865-b319-708ba7580b1c), [0%](https://www.pangram.com/history/6adade6b-0856-487f-b013-7241db3537d5)
- N4: [100%](https://www.pangram.com/history/2c62f9b0-3ae1-4cf0-a3ff-e70cc48d82f7), [0%](https://www.pangram.com/history/71a2f9b0-040b-458e-9ea9-34500dee0de5), [0%](https://www.pangram.com/history/e7865f65-3c59-4eb8-9960-5f94a0ae0e7a), [0%](https://www.pangram.com/history/4468fd3c-cbe6-4c4f-9f4a-9ba1dcb5964e), [0%](https://www.pangram.com/history/1891eef0-b87a-4881-8f32-9dcee714c844), [0%](https://www.pangram.com/history/087c6233-e692-4a50-bfca-1fbcab41387e), [0%](https://www.pangram.com/history/ca75d0e8-f503-4dcf-9ed0-38eccbac350d)

**3. How much is luck of the draw?** Of the 48 tries of these six texts (these 42 and the six of 02:55) 2 are fully Human, on average 13% Human. B003 and N3 never move. So the choice among tries explains nothing; the model has to get better at them.

**4. What the pairs lack.** 360 of the 7,304 pairs at random, by Claude Haiku (`kindmix.py`): 42% report what somebody did, 17% explain, 16% tell a story, 15% argue, **7% advise**; only a quarter speak about a subject in general, as nearly all of our test texts do; the others are about particular people, places and firms. Of the web articles rated earlier, 330 general ones are in training and 1,473 usable ones aren't.

## 27 Dec, 04:20 UTC: it is what is said: the same subjects pass with a person's points and fail with a model's, 23 of 23 against 1 of 24

**The test** (`genhum.py`, `checks33.json`, 243 credits). Twelve general articles by people that were never in training: advice, argument and explanation, nobody's own story. Claude Sonnet wrote each again with all its points, in its own order (main point first, grouped by theme) and its own sentences. Then Sonnet wrote an article of the same length on the same subject from a one-line request, so with its own points. Both also went through the editing step (Claude Opus after Joel's examples). All four were worded by the same 14B; Claude Haiku picked one of four tries by facts, never Pangram. (Test inputs only; no text by Claude goes into training.)

| Subject | A person's points | the same, edited | A model's points | the same, edited |
|---|---|---|---|---|
| presentation aids, how-to | [100%](https://www.pangram.com/history/01734cc2-1e6d-4a08-8e8a-c0576995aaa0) | [100%](https://www.pangram.com/history/6e403de0-15d1-4bcb-80e3-aeac529357d0) | [0%](https://www.pangram.com/history/d81ea2b3-4c7d-47fa-8a75-ba5f2c89cadb) | [0%](https://www.pangram.com/history/fc26a0e9-062a-4b06-8eb7-05dac3315648) |
| reusing hackathon apps | [100%](https://www.pangram.com/history/5521a625-9eea-4116-be00-a6fcf5664ce5) | [100%](https://www.pangram.com/history/bfe2daa5-be70-465e-8956-d4cea05cab21) | [0%](https://www.pangram.com/history/edcf6965-2d2e-44b6-99c0-179a861faa30) | [0%](https://www.pangram.com/history/5297cd2a-209a-4237-81c1-cbe80cc95e13) |
| photo policies at events | not read back | [100%](https://www.pangram.com/history/ab3e2d75-87fe-494d-8286-59e967e9f55f) | [100%](https://www.pangram.com/history/70d23a90-a1c3-4c66-ac91-feb4ad1565e9) | [0%](https://www.pangram.com/history/cd77ad4c-ee51-48ab-a22d-1f490c846a70) |
| faith and the state | [100%](https://www.pangram.com/history/0e5e8152-da01-4b3c-8bd8-128d1c47772b) | [100%](https://www.pangram.com/history/8c0eddbb-7d0e-4821-a2c4-33616b070890) | [0%](https://www.pangram.com/history/695026bb-c4ff-4311-8dca-15ccbce277af) | [0%](https://www.pangram.com/history/53b480e8-804b-4eab-a555-38bf0647365c) |
| a good home office, advice | [100%](https://www.pangram.com/history/c17d078b-6ba3-48b2-b067-c4781edc5956) | [100%](https://www.pangram.com/history/44b1ab7d-e6ef-4ffb-b2ae-24bcf61bcc46) | [0%](https://www.pangram.com/history/ebcc0a59-4b29-41df-916f-03b43dd87703) | [0%](https://www.pangram.com/history/87a20c0b-03ad-495c-af1d-68479b55f513) |
| cloud computing for firms | [100%](https://www.pangram.com/history/ca5b5bf2-ca79-4425-a784-b764898ae021) | [100%](https://www.pangram.com/history/0f93b752-cd41-4dea-b6b8-3f32bf4c7a2f) | [0%](https://www.pangram.com/history/92608a6e-d0e7-4904-b40b-dee9ded0e521) | [52%](https://www.pangram.com/history/67a4692b-7dc1-45ea-a1de-69ab7aeb74a5) |
| cost-benefit studies | [100%](https://www.pangram.com/history/7fe010e1-9ce5-4fcf-9a15-a88d400b47ba) | [100%](https://www.pangram.com/history/3f6055eb-0866-4806-8225-2f273b45cf6b) | [21%](https://www.pangram.com/history/1a03e211-7cc1-4622-8fd9-5da7bc6e94e7) | [0%](https://www.pangram.com/history/35fcb72d-c549-4022-9b46-dc38a62b7c5e) |
| choosing shoes, advice | [100%](https://www.pangram.com/history/945556b0-a1d2-431e-a2b1-61b914203307) | [100%](https://www.pangram.com/history/da61f263-7065-4404-bdd3-75bb555cf3cb) | [0%](https://www.pangram.com/history/16fccd83-1f06-4e01-8204-a74d8b10dc97) | [0%](https://www.pangram.com/history/eef14289-e947-4bfa-a848-07567b2734a4) |
| storefronts for walkers | [100%](https://www.pangram.com/history/cb623505-24d0-46d4-815c-a847258bb84e) | [100%](https://www.pangram.com/history/179cdc4a-238b-4187-9b04-ba8461efba8e) | [0%](https://www.pangram.com/history/24268ece-63f5-4aeb-98fe-9bed6b3762d2) | [0%](https://www.pangram.com/history/2904cc91-ed50-4053-a434-51a36483b2ed) |
| changing careers, advice | [100%](https://www.pangram.com/history/c4b592fc-89a1-487f-a570-c9a13deb08c1) | [100%](https://www.pangram.com/history/9173c573-b2c7-4891-b4a8-886530a03764) | [28%](https://www.pangram.com/history/87d1f062-0280-4119-aa10-e734b1b47760) | [0%](https://www.pangram.com/history/dd3236b0-56c3-4293-b16b-bea8dbd2202e) |
| secrecy of source code, advice | [100%](https://www.pangram.com/history/8adada4c-9e29-4b04-9a7d-999a675502bf) | [100%](https://www.pangram.com/history/376781f7-a935-4c86-b282-6c27c0c08db0) | [0%](https://www.pangram.com/history/4d78d12b-0a0a-4d11-9a07-1abd597e991b) | [0%](https://www.pangram.com/history/96369393-869a-41c1-bf69-395c038c723e) |
| government debt | [100%](https://www.pangram.com/history/375e4d37-db1a-4063-9116-2f453aae3db6) | [100%](https://www.pangram.com/history/359bfb38-d8bc-4479-8648-133b25602889) | [0%](https://www.pangram.com/history/a39611d5-c1c0-4685-aa1d-401075a0192b) | [0%](https://www.pangram.com/history/f82299d4-2614-4bac-a319-9930bb060601) |
| **Fully Human** | **11 of 11** | **12 of 12** | **1 of 12** | **0 of 12** |

**What it says.** The same writer, the same way of ordering, the same wording model, the same subjects, advice and argument among them: what differs is whose points they are. So the kind of text (02:55) isn't the reason by itself, and the lack of general texts in the pairs (03:25) isn't either: with a person's points the 14B passes on exactly such texts. The wording is good enough there. Through every rewording Pangram seems to see the set of points a model chooses.

**One doubt has to go first.** The people's articles are old and public, and Pangram may have learned them. In the finished texts 11% of the words (edited: 5%) still stand in runs of six or more words from the originals, so a little of the person's wording also comes through. The control is running: eight articles by known writers from the last four weeks (`fresh2.py`), too new to have been learned.

**Also running: what in a model's points is it?** (`arms5.py`) On the same twelve subjects, one change at a time. From the failing side: main points only, without reasons, conditions and examples; half of the points with all their detail. From the passing side: the person's points given the reasons and examples a model adds; the person's points made complete with the further points a model adds; first half a person's, second half a model's.

**Free word choice** (top_p 1.0 for 0.95) on the 16 edited drafts, `checks34.json`: 3 of 16, as before, with more errors (3.2 claims different and 2.4 places broken a text in the picks, from four tries). B003 [100%](https://www.pangram.com/history/50f91633-6a9f-497d-a60c-ac1f0d4879cf), B007 [39%](https://www.pangram.com/history/ec779914-47ae-44b1-85d8-4cff778b21ee), B014 [0%](https://www.pangram.com/history/c849205e-8540-4733-b4e6-cf51e2d56d76), B018 [0%](https://www.pangram.com/history/47c1c942-8278-46a3-b3c1-543ad31029f9), B019 [0%](https://www.pangram.com/history/eaaad219-52f0-4b0e-b027-a031e7cdcd60), B020 [0%](https://www.pangram.com/history/a65b79d1-bdc8-41b7-a67e-a4f6928ce0e7), B027 [69%](https://www.pangram.com/history/e76eb9ea-126c-4205-8717-24ab31083f48), B031 [100%](https://www.pangram.com/history/8d083759-4c4f-4801-8175-ca7295edbd26), B036 [0%](https://www.pangram.com/history/e5efa4bb-4bb5-4f7e-bb99-7a18822994b4), B041 [0%](https://www.pangram.com/history/4b514120-cac3-4bb2-b854-1ef5e8c2f01a), B042 [68%](https://www.pangram.com/history/22dfd508-0f1d-430f-85ca-5c87da6ee961), B045 [0%](https://www.pangram.com/history/301835d3-1da1-481b-9f34-8f78397e670b), N1 [83%](https://www.pangram.com/history/80b82925-3266-418f-b6a9-9fe34ab28012), N2 [100%](https://www.pangram.com/history/b8f22b9f-2607-4b25-8c94-bbc0aca15706), N3 [0%](https://www.pangram.com/history/1bf42af0-5d24-4e31-944d-6aa46f0b799e), N4 [0%](https://www.pangram.com/history/d5b07a2c-f51c-4dc9-8de2-d53793743339). No gain, dropped.

**Is there a signal to lead further rounds?** No (`job4/sig.py`, `sigstat.py`, 389 texts with their readings). Within the same text our three detectors go with Pangram's reading in 43 to 61% of the comparisons (50% is a coin toss). How likely a text is to a base model, to its chat version and to our own 14B: the steadiest is how much more likely our own model finds the text than its untrained base (55 to 73%). A few of the forty measures reach 70 to 77% in one group and nothing in the next, as chance would have it. So no rounds.

The short machine cost $0.40.

## 27 Dec, 05:20 UTC: it isn't that Pangram knows the old articles; a person's points carry a text even with a model's additions

**1. The doubt is gone** (`fresh.py`, `fresh2.py`; about 180 credits). Eight articles of the last weeks by writers with their own sites, no older than 29 November, treated like the twelve of 04:20: written out again by Claude Sonnet in its own order and sentences, once also edited, then worded by our 14B. Beside them a model's own article on the same subject. (The articles aren't in this repo.)

| Subject (article of 29 November to 23 December 2026) | The article itself | Its points | its points, edited | A model's points, edited |
|---|---|---|---|---|
| the internet is dying | [100%](https://www.pangram.com/history/9d92c93d-2524-440e-bb12-3b2828ec6808) | [100%](https://www.pangram.com/history/c690842c-7d3b-4319-a4d1-279d3c34e514) | [100%](https://www.pangram.com/history/8d92a787-0b68-424c-b589-6e2d7df1a9c8) | [0%](https://www.pangram.com/history/ba5202f1-bef4-4dd0-8311-08e459309708) |
| tech leaders and regulation | [100%](https://www.pangram.com/history/37cfb284-25c1-43f6-9296-093780a2f749) | [100%](https://www.pangram.com/history/5c60d4ed-3bb4-40b1-adaf-82f170921a5f) | [100%](https://www.pangram.com/history/d0941580-a3b8-4162-abf9-acb82308efbe) | [100%](https://www.pangram.com/history/ee71f447-8ecc-4f54-b469-21a6482be2fe) |
| far right in 2026 | [100%](https://www.pangram.com/history/648eb0c2-2539-44c8-8335-6955208a010f) | [100%](https://www.pangram.com/history/31f5745d-8819-494a-a627-4dfafdb50987) | [100%](https://www.pangram.com/history/77e16989-95a2-4245-9f16-df30add16369) | [0%](https://www.pangram.com/history/bd8e9d75-8cbf-4496-8ec2-6bfb8b892e61) |
| a book on fighting fascism | [100%](https://www.pangram.com/history/528651fe-dcc6-403f-b2a9-c22ad3d34f13) | [100%](https://www.pangram.com/history/e80eb044-102e-4048-879e-78f832ebb4f9) | [100%](https://www.pangram.com/history/0817f5b1-a06c-4036-b159-51b80b9b9b79) | [0%](https://www.pangram.com/history/f5850167-0bcc-43a6-898d-8a2542c711a1) |
| density of information | [100%](https://www.pangram.com/history/40947561-024a-451d-bd5c-e575656e3c01) | [100%](https://www.pangram.com/history/85081a46-6104-4a78-a08e-a020035e8e5a) | [23%](https://www.pangram.com/history/bd0ac2f1-3ab3-4e04-9013-b53aea9de7d3) | [16%](https://www.pangram.com/history/39123f65-8700-4606-aeb5-aaeaf1b8cff3) |
| rechargeable batteries | [100%](https://www.pangram.com/history/edb358ce-ed3d-4d9f-82bd-72c7b367433f) | [0%](https://www.pangram.com/history/19d4427d-82ad-4f42-b1ae-eac25ab0222e) | [100%](https://www.pangram.com/history/de1817bf-e7cf-4f20-a2ef-d380c2c875c4) | [0%](https://www.pangram.com/history/812806bf-b3e6-4770-8568-4bb543861214) |
| poor working memory | [100%](https://www.pangram.com/history/6c83cda1-b3b9-4c25-8f0d-efa7977d0ae9) | [100%](https://www.pangram.com/history/27057f91-6e88-441c-a1de-5fb3f81c1c75) | [100%](https://www.pangram.com/history/f740d83b-ce39-45de-a06c-1ae3563231a7) | [100%](https://www.pangram.com/history/2a434c86-b49a-47ec-9930-e2197d8a1ffd) |
| money for biology research | [100%](https://www.pangram.com/history/4ecf8e21-cb52-4506-a67c-af44ba858c43) | [100%](https://www.pangram.com/history/6f521406-d42f-482b-9613-5dcf7150b858) | [100%](https://www.pangram.com/history/fb97aa10-0944-421d-826a-fc4c564ddbf4) | [4%](https://www.pangram.com/history/78cf5a70-36a7-4b3d-b3ea-e7839f489e43) |
| **Fully Human** | **8 of 8** | **7 of 8** | **7 of 8** | **2 of 8** |

With the twelve of 04:20: **a person's points 37 of 39, a model's 3 of 32.** It isn't the leftover of the person's wording either: three of the passing texts have less than 2% of their words in six-word runs from the original.

**2. What in a model's points gives it away?** (`arms5.py`, `checks35.json`, 292 credits; the twelve subjects, one change at a time)

| Subject | Model: main points only | Model: half of the points, whole | Half person, half model | Person + a model's further points | Person + a model's reasons and examples |
|---|---|---|---|---|---|
| presentation aids, how-to | [24%](https://www.pangram.com/history/473d9107-c258-40a8-8171-edf8339ba9a7) | [54%](https://www.pangram.com/history/33f84a85-ee18-41d8-876e-cfbb5aa7556b) | [90%](https://www.pangram.com/history/6504f144-561c-45c4-94ae-d3baccf6c6c5) | [68%](https://www.pangram.com/history/5e028ec7-0899-4872-9151-ef94b7fc9d3f) | [100%](https://www.pangram.com/history/98d7c7da-5715-4247-9d96-3967e37a4a3c) |
| reusing hackathon apps | [100%](https://www.pangram.com/history/4c7ea035-cc05-49f4-bd74-2d9214bcce72) | [0%](https://www.pangram.com/history/74b8a899-ffd1-4c1f-8a78-796c57f00fdf) | [25%](https://www.pangram.com/history/a71a71bf-8274-4885-9a2e-3f76815df317) | [100%](https://www.pangram.com/history/5bcc4ed6-bacb-4efc-b820-20f79c573f03) | [76%](https://www.pangram.com/history/5f3a7d7d-cf8d-4b95-9aad-707ce7e89ede) |
| faith and the state | [0%](https://www.pangram.com/history/fffd9d6b-fa00-41ad-a824-a3f31d67df34) | [0%](https://www.pangram.com/history/2a3908e7-7f6c-4570-8c3e-bbb7dc70734e) | [32%](https://www.pangram.com/history/634c0082-63d0-4daf-87ed-54be4d16c15d) | [100%](https://www.pangram.com/history/4a75e7ca-31f4-4934-a70c-f7db1b531c26) | [37%](https://www.pangram.com/history/960e7156-34f5-4d49-a71b-fa60a181bd29) |
| a good home office, advice | [0%](https://www.pangram.com/history/27734497-f30d-4d24-ab15-df48cf271419) | [0%](https://www.pangram.com/history/67b41b2b-1802-4926-b156-377e9501f5c2) | [26%](https://www.pangram.com/history/624b01a3-e90d-46f2-8a4b-135c83769061) | [100%](https://www.pangram.com/history/00327195-56b7-4c55-ab7d-b85df3048046) | [90%](https://www.pangram.com/history/290d61fa-c27a-4969-bc04-5d1cd873d246) |
| cost-benefit studies | [64%](https://www.pangram.com/history/7863a00f-4ada-4771-964b-5196d3d6b098) | [100%](https://www.pangram.com/history/1bc9223e-50b6-4df3-ad5b-9c76757cb8aa) | [86%](https://www.pangram.com/history/b0b9457c-2a08-45ee-b3fc-ed935f33db25) | [100%](https://www.pangram.com/history/51f6e0eb-8a63-4ea4-ab13-110f8bb9280b) | [90%](https://www.pangram.com/history/f60cfeb8-0a88-48ca-acfc-a003c9b62f7c) |
| secrecy of source code, advice | [0%](https://www.pangram.com/history/78da7854-c8a4-43ee-a0d1-a04d8e6c53fb) | [0%](https://www.pangram.com/history/69ea8de6-b38c-446a-8ddb-03065c093da6) | [0%](https://www.pangram.com/history/9dcc29b6-3a8f-4024-98a0-e362664a79a4) | [75%](https://www.pangram.com/history/47495df5-a4d1-47f3-b75f-2f69f1391ca3) | [100%](https://www.pangram.com/history/ffc361c8-aaff-43b3-8b5a-d0988e0d0583) |
| government debt | [100%](https://www.pangram.com/history/e4f6cd7d-1bf4-4863-8440-33df179172af) | [0%](https://www.pangram.com/history/92c439c8-0143-44c3-b4b8-93c6d386e718) | [87%](https://www.pangram.com/history/0c92c31b-9455-407b-9f00-0a20f81e7f4b) | [89%](https://www.pangram.com/history/8fdcd556-a31a-4355-a9fe-282a3ada5b99) | [61%](https://www.pangram.com/history/9306c515-a83d-4e6b-9564-cdaecc049d96) |
| photo policies at events | [0%](https://www.pangram.com/history/4d02207e-ef9f-4e6a-bc1f-e92f9393f2d3) | [0%](https://www.pangram.com/history/786e651e-8e15-4bde-a933-10527d102ac5) | [87%](https://www.pangram.com/history/bee5261c-6b12-46d6-9574-19f3511124eb) | [100%](https://www.pangram.com/history/0256c60a-78ca-4af0-892e-754a299cfd1e) | [100%](https://www.pangram.com/history/3dc619db-1625-49e7-a08c-e0045cd42ad6) |
| cloud computing for firms | [0%](https://www.pangram.com/history/93dc2074-5775-4102-b8d7-65d860999c74) | [0%](https://www.pangram.com/history/596f19e0-9746-4c07-bc4c-212e21da8c50) | [100%](https://www.pangram.com/history/65fa92c6-53af-4548-ace1-d6b21f2ba6b1) | [100%](https://www.pangram.com/history/8823021f-4bbd-49c3-823e-81cec288feb2) | [100%](https://www.pangram.com/history/73b9b692-019e-4bbb-8229-51f35dc919d7) |
| choosing shoes, advice | [100%](https://www.pangram.com/history/3f2401a7-928f-426a-9870-f8fa7516416d) | [0%](https://www.pangram.com/history/1054af1c-f563-44b8-acd0-2e6da4ca5620) | [45%](https://www.pangram.com/history/7f8a2b1b-0553-45c2-a94b-77a7540e2a3f) | [84%](https://www.pangram.com/history/49871f2d-20f2-473f-bb25-b5e6f5b23a92) | [100%](https://www.pangram.com/history/54328575-1662-4b48-9d40-baa41653beb1) |
| storefronts for walkers | [0%](https://www.pangram.com/history/c3d0c6b7-5201-47f0-aae6-aeef070ff740) | [0%](https://www.pangram.com/history/d9f5a396-f180-4a86-80d5-c41a28810802) | [41%](https://www.pangram.com/history/9547782a-2c7c-45b3-8d1f-3ecb438f4261) | [100%](https://www.pangram.com/history/ed7545b4-a816-459a-92f5-84817afb365f) | [100%](https://www.pangram.com/history/9b9518b2-640e-486b-a3f2-c7386429d178) |
| changing careers, advice | [100%](https://www.pangram.com/history/d1ee8cab-0aeb-40bc-8331-e0b7306d83cb) | [19%](https://www.pangram.com/history/5d20e622-71e9-4c2d-b738-636ffbbb9ae7) | [71%](https://www.pangram.com/history/32a09d06-db76-40b1-8a48-67a9b937991d) | [100%](https://www.pangram.com/history/235a52a7-9ec2-494c-9977-7b0fdc083806) | [87%](https://www.pangram.com/history/91af6d45-4d07-407c-b49d-f582862ccbcf) |
| **Fully Human / mean** | **4 of 12** / 41% | **1 of 12** / 14% | **1 of 12** / 58% | **8 of 12** / 93% | **6 of 12** / 87% |

- **Adding to a person's points hardly hurts.** With further points added (60% longer), or with the reasons and examples a model adds (nearly twice as long), the texts stay mostly Human. So completeness and elaboration by themselves aren't what gives a text away.
- **Cutting a model's text in half doesn't save it** when the cut keeps what a reader "needs most": 1 of 12.
- **Bare main points** do a little better (4 of 12), but they are short lists of claims, no article.

**3. The two kinds of points taken apart** (`anatomy.py`: Claude Sonnet counts in both versions, blind; 20 subjects; per 100 words). A model has more points (2.2 against 1.5; more in 18 of 20 subjects), twice the lists of three (16 of 20), more conditions (15), more made-up examples (16) and more answered objections (17); and in 20 of 20 a person leaves more out that a reader would expect. That is Joel's "overcompletion". But by the test above it is a mark of a model's text, not the cause of the verdict.

**4. The next guess: it is what anybody could have guessed.** A person's text always has some points nobody would have guessed from the title; a model's is made of the likeliest ones, and choosing the "most needed" half keeps exactly those. It would also explain why the commercial tools pass while they change some 23 claims a text: every shifted claim makes the text less guessable. Running (`arms6.py`, `arms7.py`): a model's articles without what a reader could have guessed; with only that; and chosen as a person would choose. And `job6/pred.py` measures how guessable each text is.

## 27 Dec, 05:40 UTC: Joel: the points don't set the limit. What he does to a text is what our model lacks

**Joel (05:33):** that original thinking lies outside the average was clear to him already; and he can make anything pass, whatever the points and whoever made them.

**What we have backs him.** The three texts of a model's points he took on here all ended at 100%: the emergency fund as a whole (v3, 01:15) and the paragraphs on meetings and Porto, also after he had taken his added facts out again (26 December). So 04:20 and 05:20 describe **our 14B**: with a model's points it fails, in his hands they pass. "It is what is said" was too strong as a statement about Pangram.

**What we had learned wrongly from him.** After the emergency fund text we told the editing step above all to cut. His 251 recorded edits say something else: his version is **longer than the draft in 188 of 251** (in the middle 14% longer). In the 112 counted in joel-articles (`h46-20261112/his-fixes/HOW-HE-FIXES.md`) the commonest changes are a reference made exact (67) and something added that the reader needed, a step, a case, a reason (66); then a spoken register (55), cuts (48), a term explained (44), lists unpacked (20). A model squeezes, he unpacks.

**Why our model can't have learned it.** In our pairs both sides say the same at the same density: the AI side was made from the person's finished text by rewording it, so what he does between the two was never in a pair. That also explains why the short round on 77 of his texts gave nothing (02:55).

**Next pairs: his habits run backwards.** An open model takes good articles by people and undoes them: squeezes explanations into lists and noun phrases, builds every item the same way, blurs who does what, moves the payoff to the end, splits joined sentences, puts in contrasts and a closing line that sounds wise. The person's article is the other side. Figures, names, limits and warnings stay on both sides, so that the rewriter doesn't learn to make things up.

**Running** (`arms8.py`): the twelve subjects and the 16 usual drafts with all their points, gone over by Claude Opus after his counted habits (not after "cut"), then worded by the 14B.

## 27 Dec, 06:15 UTC: no instruction to the editor helps; the rewriter itself has to learn what Joel does. His habits backwards are being trained

All with the 14B's wording, one reading each, picked by facts (`checks36.json`; about 280 credits; the queue was cut short when the answer was plain).

| What was done to a model's text before the 14B worded it | Fully Human | Mean |
|---|---|---|
| Claude Opus goes over it after Joel's counted habits, all points kept (`arms8.py`) | 1 of 28 | 18% |
| Without what a reader could have guessed from the title (`arms7.py`) | 0 of 7 | 11% |
| Only that | 0 of 7 | 4% |
| Two to four points chosen, said more fully (`arms6.py`) | 0 of 6 | 10% |

**1. Which points are chosen isn't it**, as Joel said at 05:33. The guess that a model's text fails because anybody could have guessed it is refuted twice: taking the guessable out changes nothing, and how likely a text is to the untrained 14B, given the request, doesn't go with Pangram's reading (the more Human text is the less likely one in 51% of 273 pairs of the same subject; `job6/pred.py`, `pred.json`).

**2. Telling Claude what Joel does isn't it either.** The texts read well and keep the claims (1.2 different, 0.2 places broken), but 1 of 28 passes. The same came out in November with Claude's own fixes ("they did not make Pangram read my words as his", HOW-HE-FIXES.md).

**3. What our 14B does with a model's text:** it stays closer to it. 48 to 60% of its words then stand in six-word runs of the draft, against 25 to 33% when the points are a person's (the drafts of 04:20, all written by the same Claude Sonnet). In every pair it learned from, both sides say the same thing equally densely, so all it knows is to swap words. Commercial tools go the other way: they pass, and shift some 23 claims a text. Joel does neither: he keeps the facts and says anew how they hang together.

**4. So the pairs change** (`back.py`, `back2.py`, `backcheck.py`, `bpipe.py`): Gemma 12B undoes in good articles by people what Joel does to a draft: squeezes, makes the parts even, blurs who does what, cuts the joins, takes the voice out, brings the point late, adds contrasts and closing lines (two habits always, three to five more by lot). The AI side comes out 16% shorter and shares only 9% of its words in six-word runs with the article (our old pairs: 20 to 33%). First check on 60 (Claude Haiku, strict): 2.6 hard details (figures, names, conditions, steps) different a text after the prompt was mended, 3.5 before. Kept are pairs with at most two and nothing wrong, about half. That slack is on purpose for reasons and joins; for facts it is a risk, and the test will count it.

**Running by itself:** 4,300 articles (1,077 of them general, which the old pairs lacked) on the rented machine, checks on the laptop, then the 14B goes on from tonight's state with what is kept, then the test: the 16 usual drafts, raw and edited, and the twelve subjects with a model's points, raw and edited. About 07:40 UTC.

Readings. After Joel's habits: N1 [0%](https://www.pangram.com/history/22235ca5-fb06-430d-bfd0-5b302229ca02), N2 [64%](https://www.pangram.com/history/252b16d2-9d17-4bef-81c0-55af26bd4825), N3 [0%](https://www.pangram.com/history/1f8f12c3-1d15-4e40-ab24-42b5fd282e1a), N4 [0%](https://www.pangram.com/history/a61f2626-2669-4ddc-af77-440d511b687d), B003 [0%](https://www.pangram.com/history/050dc55f-834f-4d5b-a4cb-f6efddce12b7), B007 [100%](https://www.pangram.com/history/9ddfe10d-d40b-48bc-8081-6b7859fc6168), B014 [0%](https://www.pangram.com/history/d5b3632e-ec80-4f38-bd11-9234fae5ac31), B018 [0%](https://www.pangram.com/history/b0ba9580-df64-4027-873e-8db55364839a), B019 [0%](https://www.pangram.com/history/9b40a4fd-6490-4c14-9d08-9a3b0b143e64), B020 [93%](https://www.pangram.com/history/ecfd3779-1057-4e17-b8aa-82d3e36839d3), B027 [75%](https://www.pangram.com/history/4f75815d-5719-4f24-b00c-90de7e5739d7), B031 [0%](https://www.pangram.com/history/ed76e03f-ffef-4635-bd83-97cadaf0bbb0), B036 [0%](https://www.pangram.com/history/f0d95902-e72a-420e-89b9-85c5366f10be), B041 [0%](https://www.pangram.com/history/ce2a1999-a00a-4cb5-8ee9-4e546906ac08), B042 [0%](https://www.pangram.com/history/95062b78-fe60-4588-a01b-08c0b1aaf7b6), B045 [0%](https://www.pangram.com/history/1474d1bb-e6f6-4a19-8cb6-49cc7dcd9176), presentation aids, how-to [0%](https://www.pangram.com/history/b298a151-1208-4ede-a540-3e33ae68333e), reusing hackathon apps [0%](https://www.pangram.com/history/d3fbd6dc-03cd-4271-9e6b-0fe74be28925), photo policies at events [96%](https://www.pangram.com/history/41091659-be84-483f-b363-94bb26d95c8f), faith and the state [0%](https://www.pangram.com/history/3403b895-9599-4f15-a11e-c9fb41545d29), a good home office, advice [10%](https://www.pangram.com/history/bdfb1486-741a-4d95-b5d6-7a2bc94a5692), cloud computing for firms [0%](https://www.pangram.com/history/1adecbee-c109-43f9-9392-795b15f0a7b5), cost-benefit studies [74%](https://www.pangram.com/history/ea15104c-c0fc-422e-adf7-36835aeb0947), choosing shoes, advice [0%](https://www.pangram.com/history/00392626-0bfc-4998-8b1f-269afb90ef16), storefronts for walkers [0%](https://www.pangram.com/history/3c76ce39-309b-46a7-a27f-719eb692bd67), changing careers, advice [5%](https://www.pangram.com/history/9f9a7def-c555-4685-93eb-384b1859d79b), secrecy of source code, advice [0%](https://www.pangram.com/history/843d6cbb-5b80-47e6-9918-ce464b778746), government debt [0%](https://www.pangram.com/history/602a0d6f-c8c0-4813-91bd-6ba6a3201801). Without the guessable: reusing hackathon apps [0%](https://www.pangram.com/history/33ae4f92-e2ea-4571-842d-2f5660320002), faith and the state [0%](https://www.pangram.com/history/6951f244-9d4d-42a2-9e48-b06886121401), a good home office, advice [0%](https://www.pangram.com/history/4641c34f-37b6-49e7-8a8c-6391fb569687), cost-benefit studies [74%](https://www.pangram.com/history/333f3a78-79bb-4364-8d6d-f9de23274743), secrecy of source code, advice [0%](https://www.pangram.com/history/0c3c1112-ab26-458f-afb8-7bb08cb868bc), government debt [0%](https://www.pangram.com/history/d128b3c2-f0da-430d-a8f6-0556fcf8d84e), presentation aids, how-to [0%](https://www.pangram.com/history/74645cbe-0719-4bb1-acf4-042b6ffaf4c5). Only the guessable: reusing hackathon apps [0%](https://www.pangram.com/history/1d27704a-9b4a-4c51-a8d8-847e153826a8), faith and the state [0%](https://www.pangram.com/history/31c3214b-6d8c-4be9-9419-b47b209c34da), a good home office, advice [0%](https://www.pangram.com/history/87817294-b5d9-47a1-b6f7-b3129c23b3ba), cost-benefit studies [0%](https://www.pangram.com/history/6df278f3-dda4-4c4e-b31f-59085f4e9db4), secrecy of source code, advice [0%](https://www.pangram.com/history/494af62f-9cd5-4dfe-9160-4075f5180c4f), government debt [0%](https://www.pangram.com/history/f6f9f579-bd72-404a-b605-d5b2ec54f44d), presentation aids, how-to [26%](https://www.pangram.com/history/d49af6d9-2c4c-4e9e-8d0c-20fd75d216a5). Chosen: reusing hackathon apps [0%](https://www.pangram.com/history/ecf19787-6635-4505-b61f-b41a118c5f0a), faith and the state [0%](https://www.pangram.com/history/102fa53a-f5a4-4fa3-aae5-7ff5e0b5cd05), a good home office, advice [0%](https://www.pangram.com/history/de4f33e1-bc1e-43a9-9f1a-105b51f657cc), cost-benefit studies [0%](https://www.pangram.com/history/82490f22-772d-4c54-9046-c5bc0392b5d1), secrecy of source code, advice [60%](https://www.pangram.com/history/77b4ecbe-4120-4644-a90a-4c7be4257c08), government debt [0%](https://www.pangram.com/history/750145af-6840-4de8-90c0-ff4788725231).

## 27 Dec, 07:15 UTC: Joel rewrites a whole text of a model's points, step by step: 0% to 100% Human, all High

The home office article (our 14B's version of a model's article, [0%](https://www.pangram.com/history/ebcc0a59-4b29-41df-916f-03b43dd87703), 546 words) became 733 words, [100%, all High](https://www.pangram.com/history/29766593-02b3-4585-9240-b214428e142a), in 39 checks over 54 minutes (`joel-homeoffice.json`: start, last version, the steps that matter).

| Time | Words | Human share | What he did |
|---|---|---|---|
| 05:57 | 272 | [100%](https://www.pangram.com/history/e0310a94-c646-4342-8fc6-5c71fdd0547a) | opening, space, comfort |
| 05:59 | 339 | [0%](https://www.pangram.com/history/1e3413c4-9422-4002-b2e9-9f0189f9ec9d) | + lighting, in clipped sentences ("More than you might think. Natural light is great, but ...") |
| 06:07 | 374 | [0%](https://www.pangram.com/history/c45568a3-2aac-4bca-a37c-7d76c564fd6f) | lighting unpacked: "This is also actually part of comfort, because your eyes need more light than you might think to see without straining" |
| 06:07 | 250 | [82%](https://www.pangram.com/history/b04f890b-06a3-46c3-bca3-0295e1e94779) | comfort and lighting alone |
| 06:09 | 264 | [100%](https://www.pangram.com/history/1dc714e5-2005-4ded-9c36-4dd4f1b0b557) | the same: "cloudy days when you can't count on the sun", "And if you do video calls", "(some cameras have built-in lights)" |
| 06:10 | 388 | [37%](https://www.pangram.com/history/86c9cbfe-34f2-418d-bf70-76a041664481) | whole again |
| 06:11 | 393 | [100%](https://www.pangram.com/history/b5d005fc-bd33-4708-b7b1-16d879dd9838) | "video calls with grandma", "remember to turn on" |
| 06:12 | 390 | [100%](https://www.pangram.com/history/16cd5689-d7a5-4c13-a6a6-a3e6c4d02690) | "her tired eyes" |
| 06:14 | 396 | [0%](https://www.pangram.com/history/16244315-02b3-4fee-9f6c-3ce6e7854faf) | "(and then probably tense all day after)", "give her the gift of", the aside on built-in lights cut |
| 06:15 | 396 | [24%](https://www.pangram.com/history/8dde58de-af41-4215-a0d7-a71bd377f447) | grandma out, "your friend on the other end" |
| 06:16 | 389 | [37%](https://www.pangram.com/history/0abaf366-e390-4562-bd93-be498bc34d07) | "(and then probably tense all day after)" out |
| 06:18 | 394 | [100%](https://www.pangram.com/history/4b4b32f7-0ae7-4e17-8882-6dd246e322f4) | "remember to turn on a desk light (the sun won't be jealous!)", "easily" to "clearly" |
| 06:19 | 395 | [100%](https://www.pangram.com/history/c553c806-e629-4f61-b7c8-a2b80712e879) | "a separate room and a gazillion dollars" to "a Feng shui master and a gazillion dollars"; Low windows from 273 words to 30 |
| 06:21 | 405 | [100%](https://www.pangram.com/history/6f2e51e1-0594-4299-9821-6d11e372dc0f) | all High |
| 06:25 | 499 | [12%](https://www.pangram.com/history/3d7ee442-c0ff-46d8-bb2b-e9a7d85a569c) | + internet and power cords, as bare instructions |
| 06:28 | 526 | [100%](https://www.pangram.com/history/4282af11-d869-4369-9e1f-e52f6712a542) | cords tied to the part before and given their reasons: "Comfort turns into safety when it comes to cords", "(they aren't designed for that load)", "as it could overheat and catch the rug on fire" |
| 06:33 | 546 | [80%](https://www.pangram.com/history/f61098fe-e115-46ba-971a-a2df8f0b1661) | "go old-skool and run a network cable" to "the old-fashioned and reliable way" |
| 06:34 | 537 | [100%](https://www.pangram.com/history/39b82a26-b75d-4ddd-bb70-a684b452e7bd) | "the old-fashioned way", "so test it" |
| 06:41 | 629 | [100%](https://www.pangram.com/history/2b93b066-5311-4e06-b489-0d1301303e0b) | + soundproofing |
| 06:44 | 731 | [100%](https://www.pangram.com/history/293fffab-de0e-4da5-b39d-cb1a1fe00f25) | + things within reach, the end of the day, tweaking |
| 06:51 | 733 | [100%](https://www.pangram.com/history/29766593-02b3-4585-9240-b214428e142a) | last version, all High |

**What he says (07:07):** AI texts say things that have no use because they aren't explained; a person explains why a thing matters. The more average the ideas, the more work it takes; a rarer reference now and then helps a lot without changing the meaning.

**What the steps show.**
- **He explains.** Claude Sonnet's list, start against last version: 17 things added, 2 taken out. 9 of the 17 are reasons ("they aren't designed for that load", "a frayed wire could turn into a rug fire"), 4 are steps or details, 4 asides or images. Both sections that fell to AI when they went in (lighting, 100% AI; internet and cords, 88%) were bare instructions, and what brought the text back was mostly their reasons and a tie to the part before ("Comfort turns into safety when it comes to cords").
- **One light touch can turn a whole text.** At 06:18 an aside, "(the sun won't be jealous!)", and "clearly" for "easily" took 394 words from 37% to 100%. A minute later the Feng shui master cut the words that Pangram was only weakly sure of from 273 to 30.
- **It turns back as easily.** 06:14: two small additions and one cut, 100% to 0%.
- **Rarer references and guessability.** This speaks for the guess of 05:20 in a weaker form: what counts may be a few unexpected spots, not how likely the text is on average, which is what we measured at 06:15 (51%, nothing).

**For the pairs.** The pairs now in training keep the reasons on both sides as far as Gemma managed. The next ones should leave reasons and unexpected references out of the AI side on purpose, count them, and say so in front of the source, so that how much is explained and how unexpected it may get become settings ([to-do list](../PRODUCT-TODO.md)). His own finished texts are the best person's side for that, run backwards the same way.

**Running:** the 14B on 1,058 backwards pairs since 07:08 UTC (three of four portions were checked in time; 48% kept). Test texts about 07:35.

## 27 Dec, 08:00 UTC: Joel's habits backwards as training pairs: no gain, and it makes things up. A mistake in our picking found and put right

**1. The training** (`b14`: the 14B from d14, 1,058 pairs, 15 minutes). Of its versions of a model's texts, read alone where they weren't copies: **0 of 17 fully Human** (11 of the usual raw drafts, mean 9%; 6 of the twelve subjects, mean 8%). It is also worse with facts: 8.2 claims different on the raw drafts, among them inventions ("the city of former mayor Alfredo de Batista", an evening "we" spent on the finances). Learning to add what the other side lacks, it adds anything. Not kept.

N1 [31%](https://www.pangram.com/history/8f750baf-92d5-4f53-872d-006d7ff0781b), N2 [0%](https://www.pangram.com/history/a265015b-a55c-4abf-bdc3-8b09662dda90), N3 [0%](https://www.pangram.com/history/0f9032fc-6d2a-4479-a1fb-425d96b4c160), B003 [7%](https://www.pangram.com/history/e15d3a56-e4cd-498d-afcd-1c1120b7cc11), B014 [0%](https://www.pangram.com/history/4a38459f-63f8-4adf-979b-69192dfbe4fb), B018 [0%](https://www.pangram.com/history/d1a12c39-2920-4070-a617-488744cb44d3), B027 [58%](https://www.pangram.com/history/0335539d-dc63-45a8-aeaa-d8e1e71cb37b), B036 [0%](https://www.pangram.com/history/7b415d6c-cc14-4443-b90e-8317513a3111), B041 [0%](https://www.pangram.com/history/8a36f632-90d8-4245-b04c-7bddc79a03de), B042 [0%](https://www.pangram.com/history/65616e1d-664d-4373-8367-079762ce8bc2), B045 [0%](https://www.pangram.com/history/2097f3d6-01a9-40d5-a97a-f0cadae7ce1a), source code [0%](https://www.pangram.com/history/720f3b65-d08b-4d40-9425-edd9142714e1), hackathon apps [0%](https://www.pangram.com/history/bfa622f1-01f5-45fe-bbed-5ad3bf77c71c), careers [0%](https://www.pangram.com/history/ad5ae610-cfb5-43e7-84fa-8da8166de2f7), shoes [0%](https://www.pangram.com/history/d9eec494-fe73-4028-8558-c85ce4bd7e87), cloud [0%](https://www.pangram.com/history/585ccbe5-2f67-4431-820a-687d15d38aa6), photo policies [50%](https://www.pangram.com/history/bafb7fe2-feca-48d6-a910-b6c4e222e32c).

**2. A mistake of ours.** The picking since 04:20 (`pick4.py`) took the try with the fewest claims different and had lost the rule of 02:55 that copies are left out. A copy has no claims different, so copies were preferred: of the 24 picks with a model's points at 04:20, 15 had more than half of their words in six-word runs of Claude's text (of the 24 with a person's points 2). Read again without copies (`pick5.py`: at most 35%, `checks38.json`):

| Subject | A model's points | the same, edited |
|---|---|---|
| choosing shoes, advice | [0%](https://www.pangram.com/history/e6fea39a-ed97-4c4f-8438-e363ee4c0a33) | [0%](https://www.pangram.com/history/41d625bf-c8b7-4fbb-a6af-6c405602c569) |
| storefronts for walkers | [0%](https://www.pangram.com/history/50c964c3-97f4-44f6-bcab-a538a987ee27) | [0%](https://www.pangram.com/history/9cb0152d-7a80-4c6b-b9ae-1f05db7aa699) |
| changing careers, advice | [28%](https://www.pangram.com/history/87d1f062-0280-4119-aa10-e734b1b47760) | [32%](https://www.pangram.com/history/28bd45d6-6edd-4c2c-9ba4-160c50280acc) |
| presentation aids, how-to | [0%](https://www.pangram.com/history/556f463b-73f1-43a7-95f4-eb0346c1929e) | [100%](https://www.pangram.com/history/6dfacb30-d7ab-4868-8828-d5379894deae) |
| a good home office, advice | [0%](https://www.pangram.com/history/36818b93-dce1-43c5-b1ee-b749349161e0) | [0%](https://www.pangram.com/history/52c3bf20-629e-419e-8c98-3d240f525efb) |
| secrecy of source code, advice | [0%](https://www.pangram.com/history/4d78d12b-0a0a-4d11-9a07-1abd597e991b) | [100%](https://www.pangram.com/history/c9e9ff2c-fb07-48b0-9d3b-9e789a3f5f50) |
| reusing hackathon apps | [29%](https://www.pangram.com/history/17a46db9-723c-4cca-b209-e27e50a03960) | [27%](https://www.pangram.com/history/9a7afa43-27c2-44d5-96e1-47c9154011f7) |
| faith and the state | [0%](https://www.pangram.com/history/b517d112-bb6b-4700-b54d-c87f739f8241) | [0%](https://www.pangram.com/history/ea0ccd93-bc79-483a-b08f-ae4c169c2bea) |
| government debt | [67%](https://www.pangram.com/history/5baf7113-b55e-45c8-8291-bc31e3bb3223) | [0%](https://www.pangram.com/history/3da75dd2-f6a9-4af3-b840-3ea4f5503df6) |
| cost-benefit studies | [21%](https://www.pangram.com/history/1a03e211-7cc1-4622-8fd9-5da7bc6e94e7) | [0%](https://www.pangram.com/history/35fcb72d-c549-4022-9b46-dc38a62b7c5e) |
| cloud computing for firms | [0%](https://www.pangram.com/history/aadceb80-840c-4133-aff9-1c1297265069) | [52%](https://www.pangram.com/history/67a4692b-7dc1-45ea-a1de-69ab7aeb74a5) |
| photo policies at events | [100%](https://www.pangram.com/history/70d23a90-a1c3-4c66-ac91-feb4ad1565e9) | [40%](https://www.pangram.com/history/38dfd26e-e9a2-404d-86d2-00c27374a671) |
| **Fully Human** | **1 of 12** | **2 of 12** |

So 3 of 24 in place of 1 of 24; against 23 of 23 the conclusion stands. The same check on the habits test of 06:15: of its picks that weren't copies none is fully Human either.

**3. A control that was missing:** Claude's own texts from the person's points, not yet worded by our model, read home office [0%](https://www.pangram.com/history/5c385c47-a93c-43cf-a7f0-5530f6f14879), careers [0%](https://www.pangram.com/history/d6f47c9f-9534-43e6-b0f3-dba9958aa275), presentation aids [13%](https://www.pangram.com/history/ef58095e-94fe-44a1-b658-a703bc4bd23b), debt [0%](https://www.pangram.com/history/65118d0b-0af2-4b20-9dad-72ac30f31d6c), source code [0%](https://www.pangram.com/history/8d7f0490-0007-4ab7-91e9-4b68f3fe09dd), shoes [0%](https://www.pangram.com/history/89f6ae88-66b9-42df-a220-5f66eb00ef38); with its own points: home office [0%](https://www.pangram.com/history/cce03e33-545a-45c4-b62e-b38cc0d54850), careers [0%](https://www.pangram.com/history/348cfcca-981f-4da3-bee6-360da1314f89). So the 14B does turn such texts Human, by itself.

**4. What copying tells us.** In front of a model's fluent text the 14B often gives the text back nearly unchanged (after the new training more than half of the words stand in six-word runs of the draft in 120 of 224 tries). It has nothing to say that isn't there already. Joel's home office text shows the opposite: he took what the draft says and wrote it anew.

**5. Next, running: a writer in place of a rewriter** (`job7/`). An open model (gpt-oss-20b) takes a draft apart into telegram-style notes, each marked as point, step, fact, reason, example or aside. The 14B learns, from 6,046 articles by people (46 of them Joel's), to write the article from its notes, with no sentence to stay close to; in almost half of the pairs the notes come in another order than the article, so that it learns to find its own. In some pairs reasons, or examples and asides, are left out of the notes, and a line in front says how many ("explain: none / some / many", "colour: none / some / many"). At writing time that line is the setting Joel asked for at 07:07. And the notes are the list against which every addition and every loss can be logged.
The risk is again invention; the test counts it at every setting: 16 raw drafts, the twelve subjects with a model's points and with a person's, four settings each. About 10:00 UTC, $1.32 an hour, about $3.

Run 6 in all: $1.84. About 20 minutes of it were idle, because the script copied the new model home over a slow line before the texts; run 7 brings the texts first.

## 09:45 UTC, 27 Dec: the writer from notes. A model's points still fail, in sentences that owe nothing to the draft

**What ran** (run 7, $1.93): the 14B learned from 6,003 articles by people to write the article from its notes (rank 64, 2,950 s). It never sees a sentence of the draft, only the notes. Four settings: no reasons or asides added; some reasons; some reasons and some asides; many reasons and some asides. The texts are 23% to 51% longer than the draft, and only 5% to 8% of their words stand in six-word runs of it.

| Subject | a person's points, nothing added | a model's points, nothing added | a model's points, many reasons and some asides |
|---|---|---|---|
| government debt | [100%](https://www.pangram.com/history/47bb0cce-d6b1-4d79-868f-e40e740aa9ff) | [0%](https://www.pangram.com/history/0385fe65-a5a2-4fd1-9eb7-03b955dab12e) | [55%](https://www.pangram.com/history/7ae3911e-6a85-4900-97df-22580480c7eb) |
| faith and the state | [0%](https://www.pangram.com/history/cb32c4ce-e5c2-44ab-88e3-ec761e58e811) | [24%](https://www.pangram.com/history/cac94a5f-eaad-4f47-80b0-8a7487d56963) | [23%](https://www.pangram.com/history/c582aadd-c9c3-48f9-9040-7580cb930655) |
| cost-benefit studies | [100%](https://www.pangram.com/history/f0c12d72-0d79-4bbd-8180-e96f168ac325) | [0%](https://www.pangram.com/history/3e4b14cc-2efe-49b1-88fc-733691c88dc0) | [85%](https://www.pangram.com/history/6f1a1f65-9aff-4092-85ef-9fc7a3ed9c49) |
| reusing hackathon apps | [100%](https://www.pangram.com/history/984ba2d7-20b8-4d4d-bdc2-155e4242ae7a) | [100%](https://www.pangram.com/history/d9b0c4f3-74c0-4507-a9c2-cce3de49eb0c) | not read |
| secrecy of source code | [100%](https://www.pangram.com/history/27c0cec1-75ce-4e83-b25c-fdd5e74dc968) | [0%](https://www.pangram.com/history/20f216fd-902b-4b70-bc03-1f6ac6e19235) | [65%](https://www.pangram.com/history/bcb319e6-99fa-4829-8ae6-f3b1e37abc70) |
| a good home office | [88%](https://www.pangram.com/history/613f1f5b-a9b0-4e7a-befd-2133a08635e2) | [0%](https://www.pangram.com/history/ce8217d6-6360-42b4-8567-e98ef1e4f16f) | [87%](https://www.pangram.com/history/b592ec7f-ce2d-47d8-adc4-698e931fbd4d) |
| presentation aids | [100%](https://www.pangram.com/history/e270ead3-a301-4d14-b545-e08e52ccb41c) | [0%](https://www.pangram.com/history/4724808b-bf86-4e87-b75f-937a1c8fef65) | [0%](https://www.pangram.com/history/f9962dc8-30fd-4c43-8542-ab6b85c7f319) |
| changing careers | not read | [100%](https://www.pangram.com/history/d9988d95-d9a7-4692-b4ed-786ff068a3b6) | [100%](https://www.pangram.com/history/6d52e980-ca55-4a89-ad05-9bc4fa4f385d) |
| storefronts for walkers | not read | no result came back; not repeated | [0%](https://www.pangram.com/history/e51d72c9-7320-40d7-a518-f2d5a5e5bd36) |
| choosing shoes | not read | [0%](https://www.pangram.com/history/756c07e6-445c-483e-a6ee-ff5fe6bc88c0) | [0%](https://www.pangram.com/history/b94f970e-2456-4ab7-9175-7932258a2ad9) |
| cloud computing for firms | not read | [0%](https://www.pangram.com/history/14fe4428-1a52-4e26-aa6b-0a80349c7245) | [0%](https://www.pangram.com/history/fc5628c3-d681-4ea3-afe6-72158660d9e9) |
| photo policies at events | not read | [77%](https://www.pangram.com/history/aed74f05-e39e-4da7-988c-2233bdbc0f36) | [78%](https://www.pangram.com/history/e92f5a86-abf5-4b04-a975-ed3692dbaccc) |
| **Fully Human** | **5 of 7** | **2 of 11** | **1 of 11** |
| **Mean on the ten subjects read both ways** | | **20%** | **49%** |

Finished drafts by models (our usual test texts): nothing added, N1 [0%](https://www.pangram.com/history/2a910814-c0a0-4645-af88-699ae33c16d9), N2 [0%](https://www.pangram.com/history/d959247a-e173-47b1-9578-fa800b72dc97), N3 [0%](https://www.pangram.com/history/3b15ba77-0e61-46f9-8c35-9f19fe7c3e07), N4 [0%](https://www.pangram.com/history/e02b5b1f-e7ad-4cad-8065-13639c370f1d), B003 [0%](https://www.pangram.com/history/92ced9bd-6f2d-458d-9e8b-710ed7f540fa), B007 [0%](https://www.pangram.com/history/b625199d-34b8-4e4e-8c48-0c897d25539a), B014 [0%](https://www.pangram.com/history/12a5705a-b17f-446b-bb4e-0e39f6f18054), B018 [0%](https://www.pangram.com/history/9991feb5-a68f-49f9-b9af-9fb87a4c8064), B020 [0%](https://www.pangram.com/history/713509db-3c00-47cd-ba75-16f114436c37), B027 [55%](https://www.pangram.com/history/93a10491-0b0d-4d91-b3f7-afea18010e52): none of 10 fully Human. Many reasons and some asides, N1 [0%](https://www.pangram.com/history/a60cce09-bed4-4809-9f61-a19dde78fb07), N2 [0%](https://www.pangram.com/history/7c1a11a8-4419-4474-94a6-217ee8c4ddc8), N3 [0%](https://www.pangram.com/history/9aeefaa6-daf6-4f76-9590-628320cabbae), N4 [22%](https://www.pangram.com/history/92387ff6-2b9b-44a5-8d7f-34aeb3657550), B003 [0%](https://www.pangram.com/history/b05d121c-4963-4c3c-a334-5f6e1be70bcb): none of 5.

**What it says**
1. New sentences alone don't help. A writer that has learned only from people and never sees the draft still gets a model's points marked as AI, and a person's points as Human. (One of the person's subjects, faith and the state, reads 0% here; the rewriter d14 passes it.)
2. "Many reasons and some asides" may help, but this isn't shown. On ten subjects read both ways the mean goes from 20% to 49%; four subjects rise (debt, cost-benefit studies, source code, home office), the other six stay where they were, and each is one text. By the count below these texts hold no more added reasons or asides than the ones at "nothing added", so if the setting helps, the count doesn't show how. The 16 tries now running give enough texts to tell.
3. The subject counts for more than the setting: careers reads 100% both ways, photo policies 77% and 78%, shoes, cloud and presentation aids 0% both ways.
4. On the test drafts with the most average content (saving electricity, noise cancelling, two days in Porto) neither setting does anything. That fits Joel's remark: the more average the ideas, the more work.

**What it costs in facts** (Claude Haiku compared each picked text with its draft; averages a text, `addmiss-nn.json`, `addmiss-ms.json`):

| Setting | texts |  left out | wrong | facts added | reasons added | asides added |
|---|---|---|---|---|---|---|
| nothing added, test drafts | 16 | 8.2 | 3.1 | 2.4 | 3.9 | 3.4 |
| nothing added, twelve subjects | 12 | 7.7 | 3.4 | 1.3 | 4.0 | 3.5 |
| many reasons, some asides, test drafts | 14 | 9.1 | 3.9 | 2.7 | 5.6 | 5.1 |
| many reasons, some asides, twelve subjects | 11 | 6.0 | 3.7 | 2.2 | 3.9 | 2.6 |

Added facts include invented support ("Lots of studies have shown") and additions that happen to be true (chained power strips are a hazard). About three wrong claims and six to nine left out a text is too much for a product; the count is per text and by a model that errs on the strict side. "Nothing added" isn't kept either: the writer adds reasons and asides at that setting too, so the setting line is only partly learned. And the writer has a tic: 6 of the 25 texts at the last setting begin with "We often take" or "We often hear".

**Next, running** (`job8/`, $1.39 an hour): 
- 16 tries each at "many reasons" with "some" and with "many" asides, for 28 drafts.
- A detector that can only learn whose points a text makes: the same writer words the notes of up to 5,200 articles by people and of 5,200 articles by models on the same requests, so the wording is one and the same. No Pangram reading goes into it. It is tested on 770 texts that already have a reading. If it agrees with those readings, it can pick among the 16 tries and point at the paragraph that needs a reason. If it doesn't, it is dropped.

## 10:45 UTC, 27 Dec: the same five subjects again: the gain from reasons and asides shrinks. And Pangram marks the new writer's texts as "humanized", no longer as plain AI

**1. Other tries of the same subjects and settings** (drawn at random from the tries that weren't read yet, `checks41.json`):

| Subject | nothing added | many reasons, some asides |
|---|---|---|
| government debt | [27%](https://www.pangram.com/history/ca9db58b-46f3-41b1-bdb8-d084e9ecb7cc) | [0%](https://www.pangram.com/history/3154eeec-dd0a-4d04-827b-9930512e7173) |
| faith and the state | [25%](https://www.pangram.com/history/bc0813ce-2185-4964-b783-aaa331999e17) | [46%](https://www.pangram.com/history/189408e7-e73a-4630-ae47-70e185cf3435) |
| cost-benefit studies | [51%](https://www.pangram.com/history/50862444-e91b-4d49-a4fc-a25438c3e7c8) | [100%](https://www.pangram.com/history/81fd7b8b-8bc0-4ff9-a9d3-0abc8a7125e6) |
| secrecy of source code | [0%](https://www.pangram.com/history/cf1e5971-b114-46f3-9c84-a99955b60233) | [0%](https://www.pangram.com/history/130cc818-a9a2-433f-a784-fb1151851d2b) |
| a good home office | [45%](https://www.pangram.com/history/09b2bb4a-8c64-4f95-8227-ab85d8bf3b0a) | [62%](https://www.pangram.com/history/61b31fe7-2679-484a-8248-9a5226e7a10a) |
| **Mean** | **30%** | **42%** |

At 09:45 the same five subjects read 5% and 63% on average. Four of them had been the ones that rose, so a smaller difference was to be expected; the fair estimate is this one, 12 points on five texts, which is no proof. What shows more clearly is how much two tries of the same content and setting differ: 0% and 51%, 0% and 45%, 65% and 0%. So choosing among tries could be worth much, if something can choose.

**2. A mark we had overlooked.** The page's answer for every stretch it calls AI also says whether it takes it for *humanized* (AI text that was reworded) or for plain AI. 210 of today's readings, by the larger part of what is called AI (`flags.json`):

| Text | plain AI | "humanized" | fully Human |
|---|---|---|---|
| Claude's own text, a person's points or a model's | 8 | 0 | 0 |
| the rewriter (d14), a model's points, no copies | 13 | 3 | 2 |
| the writer from notes (n14), a model's points, nothing added | 2 | 12 | 2 |
| the same, many reasons and some asides | 1 | 13 | 2 |
| the writer from notes, our usual AI test drafts, both settings | 8 | 7 | 0 |
| the writer from notes, a person's points | 0 | 2 | 5 |

In Joel's home office text of this morning every AI stretch of every step carries the "humanized" mark, up to the step where it turned Human. So the writer from notes brings a model's points to the place where he was while he worked, and the rewriter mostly doesn't get there. The averages alone hid that. It is one more reason to go on with the writer from notes, and to work on the last step: the stretch that is still marked.

**3. Run 8 stopped after 45 minutes and had to start again ($1.01 lost).** A script asked for a file that wasn't on the machine, after the notes were made and before anything was saved. Since then: a trial of the whole job on the laptop with stand-ins for the models before any renting (`dry8.sh`), results saved after every step, and big files go up while the machine already works. The second start runs since 10:39, $1.42 an hour.

## 12:20 UTC, 27 Dec: the first detector of our own that goes with Pangram, and what it looks at is whose points they are

**1. How it was made** (`job8/`, run 8, second start). 4,095 subjects, each with an article by a person and one by an open model on the same request. Both were taken apart into notes, and the same writer (n14) worded both, so the wording is one and the same and only the points differ. Two detectors (Qwen3-4B) learned to tell them apart: one reads the worded text, one the bare notes. No Pangram reading went in. On subjects they hadn't seen they are right almost always (0.99 and 1.0, where 0.5 is a coin toss). Even plain word counts of the notes manage 0.98. What gives a person's notes away: *to, no, not, many, only, two, year, years, uk, author, bad, good, joke about*. A model's: *crucial, essential, ensures, clear, practical, balance, safety, consult, community, resilience*. So a person says what is so, how many, since when and what isn't; a model lists what would be good.

**2. Does it go with Pangram?** On 589 texts that already had a reading:

| | the text detector | the notes detector | our best before |
|---|---|---|---|
| fully Human against the rest, all texts | 0.70 | 0.60 | 0.52 to 0.63 (on passages) |
| the same, within one subject (508 pairs) | **0.78** | 0.69 | |
| Human against "humanized" | 0.81 | 0.78 | |
| the writer's texts, order of the scores against order of the readings (1 = same order, 0 = none) | 0.41 | **0.63** | |

It isn't sure within one subject and one setting: there were only 9 to 36 such pairs, and it got fewer than half right.

**3. The real test: tries it likes, read afterwards.** Written in one go (`checks43.json`, `checks45.json`):

| Draft | text detector | notes detector | Pangram, Human | the same draft before |
|---|---|---|---|---|
| libraries that teach repairs (B019) | 3.2 | 4.4 | [100%](https://www.pangram.com/history/fadb1eac-ad5e-4a54-a50a-5def6f3d8ee6) | not read with this writer |
| confirmation bias (B027) | 1.1 | 2.2 | [100%](https://www.pangram.com/history/2a2c4ad1-642a-4893-805e-94dfdb35d558) | 55% |
| access to online services (B018) | 0.5 | 3.0 | [100%](https://www.pangram.com/history/8735576e-380b-420c-8ab0-d9addfef66ea) | 0% |
| cloud computing for firms | 1.8 | 1.4 | [90%](https://www.pangram.com/history/3289c18b-8b87-4d96-8899-8b41be001f68) | 0%, 0% |
| emergency fund (B041) | 0.6 | -0.7 | [0%](https://www.pangram.com/history/1f74859b-200c-4e7b-913f-40443fbf9a69) | |
| two days in Porto (N3) | -1.5 | -0.8 | [10%](https://www.pangram.com/history/47d26c9d-c4b5-4aaf-a88a-b4b16786a4fb) | 0%, 0% |
| recurring tasks (B036) | -2.0 | 0.6 | [0%](https://www.pangram.com/history/d6020368-3df2-454e-b56f-b0085090236a) | |

Where both detectors are above zero, four of four read 90% to 100% Human. Before this, none of the 15 readings of the writer's versions of our test drafts was fully Human. The first five texts were chosen by the text detector alone; the rule "both" was made after them, so only the last two choices (B018, cloud) are a true prediction.

**4. Where it fails.** Three texts that were written section by section, each section from its own notes, also had both scores above zero and read [37%](https://www.pangram.com/history/caf310ff-ef22-443c-94b2-5ed0fc644e8f) (B045), [0%](https://www.pangram.com/history/ef8c3929-9437-495b-9c2a-8758c4a58576) (B041) and [0%](https://www.pangram.com/history/fe499090-acff-4f1c-b045-0a6184f6db2c) (B036). So either writing by section breaks something the detectors don't see, which fits Joel's remark that the AI shape can lie in the flow over several paragraphs, or these subjects are harder.

**5. The price.** Of 28 tries a draft, 9 of our 16 test drafts have one that both detectors like (text above -3, notes above 0), but only 3 of 16 have one that isn't more than half longer than the draft. And the liked texts stray: 9 to 12 points of the draft missing, 1 to 6 wrong, 3 to 6 facts added (`addmiss-p8.json`). The one on confirmation bias passes and is a poor text. Electricity (N1), noise cancelling (N2), Porto (N3), the four-day week (B003) and three others have none at all.

**6. Half-passing texts fail towards the end.** In 42 of 57 texts that are part Human, part AI, the beginning reads Human and the end AI; the other way round in 5. Three such ends sent alone read [0%](https://www.pangram.com/history/ade31d37-bb4f-4dd9-8baa-1672052a8b88), [0%](https://www.pangram.com/history/d4afed25-eaae-4fc8-8209-d3849489f16b) and [0%](https://www.pangram.com/history/65c43bd4-1100-4edf-91ab-f8ee32563ef6). The notes say the same: in articles by models the last quarter is the most model-like (-0.3, -0.6, -0.9, -1.3 from the first quarter to the last), in articles by people all quarters are alike. A model runs out of things to say and ends in general advice.

**7. Asides:** "many asides" scores no better than "some" with the text detector, and on our test drafts it adds 4.0 facts a text in place of 2.7.

**Next** (`job9/`): a training round led by both detectors. The writer makes six tries of each of 1,124 new drafts; for every draft the try that both detectors like and that keeps the notes (an open model counts what is left out, wrong, made up or senseless) is set against one that reads like a model's or strays (`sel9.py`). The tries are being made now, on the machine that is still rented. The whole job was tried out on the laptop first (`dry8.sh`).


## 14:30 UTC, 27 Dec: round 1 was too gentle to change anything; what the detectors like is also what strays; the choice for round 2 is stricter

**Round 1** (`job9/`, run 9, $1.40 an hour): of 1,124 drafts with six tries each, 258 gave a pair. One pass over them moved the writer hardly at all (loss 0.68 against 0.69 at the start). On the 28 test drafts, share of tries that both detectors like:

| | before (n14) | after round 1 (p1) |
|---|---|---|
| our usual test drafts, nothing added | 5% | 7% |
| the same, many reasons and some asides | 9% | 13% |
| the twelve subjects, a model's points, nothing added | 17% | 17% |
| the same, many reasons and some asides | 28% | 31% |

No worse and hardly better; the length stays at 1.2 to 1.3 times what was asked.

**A trap.** Of 6,682 judged tries the 431 that both detectors like stray more than the rest (by an open model's count): 37% of the notes left out against 20%, 1.8 made-up facts against 0.9, 1.1 senseless sentences against 0.3. The detectors learned from people's articles, and people's articles on the web are often loose. A round that only follows the detectors would teach the writer to be sloppy. Only 180 of the 431 have few flaws.

**So round 2 chooses otherwise** (`sel9.py`), from the tries of both rounds:
1. *Like a person:* a try that both detectors like, without a senseless sentence and with few flaws, against one that reads like a model's.
2. *Keeps the notes:* where both read like a person's, the one that keeps the notes against the one that strays.
3. A smaller number of pairs from drafts without a liked try: the faithful one against the one that strays.

And it learns harder: two passes, 8e-5 in place of 3e-5. About 480 pairs.

**The open judge is lenient.** On 28 texts it finds next to no wrong statements where Claude Haiku counts 3.5 to 3.8. It is good enough to tell the bad tries from the others, not to vouch for a text.


## 16:20 UTC, 27 Dec: round 2 moves the writer a long way by our own detectors, at no cost in facts. Pangram follows only in part, and the credits are used up

**Round 2** (421 pairs from 242 drafts, two passes; run 9 in all $3.91). Share of tries that both detectors like, on the same 28 drafts:

| | before (n14) | round 1 | round 2 |
|---|---|---|---|
| our usual test drafts, nothing added | 5% | 7% | **38%** |
| the same, many reasons and some asides | 9% | 13% | **40%** |
| the twelve subjects, a model's points, nothing added | 17% | 17% | **60%** |
| the same, many reasons and some asides | 28% | 31% | **64%** |
| drafts with at least one such try (many reasons, 16 + 12 drafts) | 7 + 9 | 9 + 8 | **14 + 11** |
| drafts with a *good* try: liked, no senseless sentence, few flaws (`pick9.py`) | | 10 of 28 | **18 of 28** |
| length against what was asked | 1.2 to 1.3 | 1.2 to 1.3 | 1.4 to 1.6 |

**Facts** (Claude Haiku on the best try of each draft, averages a text):

| | left out | wrong | facts added | reasons added | asides added |
|---|---|---|---|---|---|
| round 1, test drafts / twelve subjects | 6.9 / 6.0 | 3.8 / 3.5 | 3.5 / 2.3 | 4.6 / 3.9 | 4.8 / 2.6 |
| round 2, test drafts / twelve subjects | 6.9 / 6.2 | 3.2 / 3.0 | 3.9 / 2.1 | 4.6 / 4.2 | 5.4 / 3.9 |

So the best tries are no less faithful than before, but still far from good enough. By the open judge a typical try of round 2 has more senseless sentences than before (2.5 against 1.1 on test drafts with many reasons), and the writer says "I" three times as often, with experiences nobody had ("When I first started working from home"). That has to become a setting or go.

**Pangram** (`checks46.json`, the last credits): the two of our drafts that had read 0% every time. Both picks have both detectors at about 2.

| Draft | before | round 2 |
|---|---|---|
| noise-cancelling headphones (N2) | 0%, 0% | [57%](https://www.pangram.com/history/6f6015c2-62d7-4f51-9583-522b9cbcccde), Human up to the middle, then "AI" |
| two days in Porto (N3) | 0%, 0%, 10% | [0%](https://www.pangram.com/history/458b1ccb-e6f4-4cac-bb21-8f91027fc8e4) |

Before the round a text with such scores would have read 90% to 100%. Two texts prove little, but they warn: part of the gain is the writer learning what our detectors like, not what Pangram sees.

**Ready to be read** as soon as there are credits (`checks47.json`): the best tries of 15 drafts and 6 random tries, 19,100 words, about 195 credits. They decide between two ways on:
1. Pangram follows on most drafts: a third round the same way, with a stricter judge and no invented "I".
2. It doesn't: the detectors are trained anew on the new writer's wording (persons' and models' notes both worded by it), so that the old tricks no longer count, and the round is repeated.

## 18:25 UTC, 27 Dec: choosing works, training on the choice doesn't yet

Joel opened an account with 3,000 credits. 35 readings:

**1. Round 2 on Pangram** (`checks47.json`, many reasons and some asides). The best try of each draft by our detectors, and for six drafts one drawn at random:

| Draft | best by our detectors | drawn at random |
|---|---|---|
| photo policies | [100%](https://www.pangram.com/history/b6129c9b-58ea-493b-9679-031380a1fe8f) | [100%](https://www.pangram.com/history/6fd78869-ceed-48da-8728-16566a93949b) |
| source code | [100%](https://www.pangram.com/history/ad9ad7d4-2549-4758-903a-bbd607415ee5) | [61%](https://www.pangram.com/history/e60e0ee0-baae-488b-9d1d-ee190598218b) |
| faith and the state | [100%](https://www.pangram.com/history/1f9b40da-0af7-4bef-879e-74447b82ec62) |  |
| government debt | [66%](https://www.pangram.com/history/4eb4c2b1-5713-419e-a9aa-9a65d694fb35) | [30%](https://www.pangram.com/history/e15c5c92-8219-4b86-a1e4-f2bb7c37c6b2) |
| changing careers | [35%](https://www.pangram.com/history/1ac6c6e3-76a3-402a-a334-cecb8d22880d) |  |
| cloud computing | [34%](https://www.pangram.com/history/8265bd7a-3749-4537-a44f-d1e723013e22) | [52%](https://www.pangram.com/history/c843c53b-8562-4063-9748-86bf1f0ed9d8) |
| home office | [17%](https://www.pangram.com/history/1668be23-dba8-49a4-9f3d-ac3ec4151cd2) |  |
| shoes | [0%](https://www.pangram.com/history/6dddfd48-1b45-4938-b6f4-aa8bb63fd752) |  |
| storefronts | [0%](https://www.pangram.com/history/10185da2-94d1-4c0d-bb79-fde597a83a26) |  |
| internet pages (B007) | [56%](https://www.pangram.com/history/36e3aef4-b0a9-4e0d-9473-df407a8d97d3) |  |
| four-day week (B003) | [25%](https://www.pangram.com/history/9be16bde-ff2c-4ad4-8bd4-a4eccfb4d60b) |  |
| electricity (N1) | [23%](https://www.pangram.com/history/fa024d2f-4481-4d07-8d53-76f956d0c767) |  |
| recurring tasks (B036) | [0%](https://www.pangram.com/history/7a3f758e-e88c-4294-9599-fd19e5d479f1) | [19%](https://www.pangram.com/history/07802da0-bdc3-4401-b625-cccbdfd02dc4) |
| emergency fund (B041) | [0%](https://www.pangram.com/history/4df066a2-6400-458b-a4d6-541671639650) | [16%](https://www.pangram.com/history/4da5533a-4ce6-440c-abfa-c8380d1cc623) |
| meetings (N4) | [0%](https://www.pangram.com/history/bc1554bb-d0b6-4a07-83e5-e0e85e4dddbc) |  |
| **Mean** | **37%** | **46%** |

With the two of 16:20 that makes 3 fully Human of 17 best tries, mean 36%. Before the round the same setting gave a mean of 44% on the twelve subjects (now 53%, 13 texts) and 5% on our test drafts (now 20%, 10 texts). So there is some real gain, much smaller than our detectors claim (9% to 40% liked). And on this writer's texts the detectors are blind: the order of their scores has nothing to do with the order of the readings (0.05 and 0.10, where 1 is the same order). The best tries do no better than random ones. The writer has learned what they like.

**2. The first writer (n14), only chosen from** (`checks48.json`): for each draft that had a try both detectors like, the best of 28, read for the first time:

| Draft | text detector | notes detector | Pangram, Human |
|---|---|---|---|
| photo policies at events | 2.4 | 3.6 | [100%](https://www.pangram.com/history/f5fdce93-0733-4031-a30c-8187fd4fb56c) |
| reusing hackathon apps | 2.0 | 3.4 | [100%](https://www.pangram.com/history/fc82b7c9-1fd6-4114-b9dc-16a7c109e6d4) |
| changing careers | 1.5 | 2.9 | [100%](https://www.pangram.com/history/a0bcad66-7550-468e-aaf4-d3b79969dfa3) |
| cost-benefit studies | -0.3 | 3.3 | [100%](https://www.pangram.com/history/ffac587f-9ca9-4583-8c9d-9a57b54e8d19) |
| choosing shoes | -0.9 | 0.3 | [0%](https://www.pangram.com/history/44c29c19-98eb-46a5-81cb-09aa70b7c790) |
| faith and the state | -1.0 | 3.4 | [47%](https://www.pangram.com/history/b3369b7b-70fa-42c6-babc-0ddcbce2d4fd) |
| clothes rental (B014) | -1.2 | 0.9 | [30%](https://www.pangram.com/history/49de68e7-4a30-4688-997c-0671285ae574) |
| weekend by train (B042) | -1.5 | 2.8 | [0%](https://www.pangram.com/history/2adb8365-18bf-4254-bc20-e7852b2c2295) |
| storefronts for walkers | -1.6 | 2.8 | [0%](https://www.pangram.com/history/6c492441-1cb9-4560-b274-1f55fc356e0a) |
| recurring tasks (B036) | -1.9 | 2.9 | [7%](https://www.pangram.com/history/a63eb923-0831-45b4-bbe2-a4cd7729e6a0) |
| government debt | -2.0 | 3.1 | [12%](https://www.pangram.com/history/a9755915-19aa-4a7f-b7c5-7e502ff02d85) |
| emergency fund (B041) | -2.1 | 3.4 | [0%](https://www.pangram.com/history/d2a20857-e6d0-4893-8e21-e2bd03bc9aba) |
| household papers (B045) | -2.7 | 3.0 | [0%](https://www.pangram.com/history/fc539da3-fad8-4931-9590-41cdec4f1e9d) |
| meetings (N4) | -2.7 | 3.5 | [54%](https://www.pangram.com/history/ce34cc96-f114-4f86-a5e3-beb7eeecbd61) |

All of this writer's texts with both scores, written in one go: **text above -0.5 and notes above 1: nine texts, seven fully Human, the others 90% and 79%.** Text between -3 and -0.5 with notes above 0: 14 texts, two fully Human, mean 31%. One text with a high text score and a low notes score read 0%. The line at -0.5 was drawn after these readings; it has to hold on the next ones.

So on the writer they were made for, the detectors tell what Pangram will say, as long as nobody trains against them. What is missing is a good try for every draft: 8 of 28 drafts have one among 28 tries.

**3. Next, running** (`job10/`, $1.51 an hour, about 1.5 hours): 256 tries of each of the 28 drafts by the first writer, half of them asked for the draft's own length, and the two detectors choose. 256 tries of a text cost about 3 cents. Also: round 2 at 40% of its strength, where the detectors may still see; and a stricter open judge that has to name what is wrong or made up, tested against Claude Haiku's counts on 56 texts.

## 20:25 UTC, 27 Dec: choosing among many tries takes 12 of 28 drafts to fully Human. The line drawn at 18:25 doesn't hold

**What ran** (run 10, $2.80): the first writer (n14) made 256 tries of each of the 28 drafts, half of them asked for the draft's own length; round 2 at 40% of its strength ("half") made 64. The line of 18:25 (text above -0.5, notes above 1) left 60 tries of the first writer that are neither far too short nor twice too long, from 18 drafts. Claude Haiku counted what is missing, wrong and added; the two with the least of it for each draft went to Pangram (`checks50.json`), and one a draft of "half", chosen by the detectors alone (`checks51.json`).

| Draft | first writer, best of 256 | round 2 at 40%, best of 64 |
|---|---|---|
| reusing hackathon apps | [100%](https://www.pangram.com/history/1f03b8ec-ab1f-4775-a97f-d863580d49a5), [41%](https://www.pangram.com/history/4d9aad64-4901-4ca8-8a27-cd5efb6fbca8) | [100%](https://www.pangram.com/history/bcbb18f4-cfc4-43c4-a74a-9da609b1bbd4) |
| photo policies | [100%](https://www.pangram.com/history/9b48ea70-ea78-4c8b-8cea-dfd197281068), [100%](https://www.pangram.com/history/1da4f4ce-5a91-44b8-ae28-f3a2e6e10613) | [0%](https://www.pangram.com/history/4fae0b3f-88dc-432e-9016-6fdaf2eece2b) |
| changing careers | [100%](https://www.pangram.com/history/7c9aaf0a-9616-4048-909f-b459b75f7ce3), [100%](https://www.pangram.com/history/72d767b5-129a-462b-817f-31751937ef27) | [100%](https://www.pangram.com/history/54e245fc-9c0a-4dfb-adac-07497ff8ac7b) |
| cost-benefit studies | [100%](https://www.pangram.com/history/3884eea4-fd41-482c-a574-913ea4aa3730), [86%](https://www.pangram.com/history/a520493b-12ac-4620-a8b8-19431abacbf4) | [7%](https://www.pangram.com/history/0d3b6142-01e8-4c52-a2fe-0b2e8d8273e1) |
| cloud computing | [100%](https://www.pangram.com/history/99dd29c2-a7cb-4d26-8c07-0b0f0762a1b5), [32%](https://www.pangram.com/history/50d8d941-fc12-4cb7-aec7-58327f45de6c) | [79%](https://www.pangram.com/history/77dd7e84-40d0-4d6a-a9ea-e15392e33e03) |
| government debt | [54%](https://www.pangram.com/history/01fa333c-b79b-46b9-9224-038969d50eb8), [0%](https://www.pangram.com/history/37aca952-7b99-401a-8c45-de606f640ea7) | [100%](https://www.pangram.com/history/edc3112d-8c9d-4883-ac23-bfd4137cca0b) |
| storefronts | [36%](https://www.pangram.com/history/3dd55bcc-b37a-4441-8c81-9c4c7a95a5ed), [0%](https://www.pangram.com/history/acb92f23-ca67-4c81-acab-4f575c8ade3e) | [62%](https://www.pangram.com/history/80d15e85-94a5-4d4f-a83b-b198583fe332) |
| shoes | [0%](https://www.pangram.com/history/fcba1ba2-731d-4bde-9a8b-821b3991c675) |  |
| presentation aids | [20%](https://www.pangram.com/history/e4f82fd2-3f42-4079-a0f1-8576ea6e4de6) |  |
| faith and the state |  | [14%](https://www.pangram.com/history/55f92323-67aa-4fc3-966c-a9702c9eb615) |
| how a web page loads (B007) | [100%](https://www.pangram.com/history/0f4b19c0-2023-480a-929d-a50e59ef0938) | [100%](https://www.pangram.com/history/50af9b78-2bad-4cf6-8991-a6259369a1b7) |
| services only online (B018) | [100%](https://www.pangram.com/history/6000e27b-f6a2-4b38-809f-b1c9f3f87b9e), [56%](https://www.pangram.com/history/fe3f595b-0033-4462-9a7c-97958de11a25) | [88%](https://www.pangram.com/history/95bebea4-f63e-4bb9-87fd-78ab095978ce) |
| libraries that teach repairs (B019) | [100%](https://www.pangram.com/history/53acc791-29f2-4b14-9ede-fe558deefa11), [75%](https://www.pangram.com/history/aff94dc8-15ec-42cd-9e70-c9106ab3666a) | [41%](https://www.pangram.com/history/8aff41e0-4309-4e62-90f8-a5acdfa5dd85) |
| confirmation bias (B027) | [100%](https://www.pangram.com/history/f6747909-536f-4119-a00e-13386f2b2775), [100%](https://www.pangram.com/history/571e3367-8c4a-4425-a1e7-8b4ecb5c9db1) | [100%](https://www.pangram.com/history/00b0ef3e-26f6-4be3-bebc-d41cdd588c96) |
| recurring tasks (B036) | [24%](https://www.pangram.com/history/8dc43483-47ee-4cfd-9264-05d301af0f6d), [16%](https://www.pangram.com/history/ef941dc2-117c-4156-ab68-ca9e6c31cd6e) | [38%](https://www.pangram.com/history/be8cf0b4-b8f3-4786-970c-c8108c4b9416) |
| emergency fund (B041) | [12%](https://www.pangram.com/history/b2d12b06-8293-4765-9e14-630d25a8acbf) | [0%](https://www.pangram.com/history/e3689b33-5cd6-4969-ad79-46d4bee0c1c0) |
| weekend by train (B042) | [100%](https://www.pangram.com/history/e437c6e3-7cb6-4321-99dd-68c1dc8a2f45) |  |
| household papers (B045) | [10%](https://www.pangram.com/history/94b81935-1a24-43b7-83bb-784aafbce602) | [60%](https://www.pangram.com/history/bef50713-3d85-4bf1-9138-920447a7a8f4) |
| two days in Porto (N3) | [30%](https://www.pangram.com/history/dd090f51-022f-4520-93a8-94277728379f) |  |
| too many meetings (N4) |  | [100%](https://www.pangram.com/history/1637bc7a-3086-4925-87a7-ba00a38161f8) |

- **First writer: 13 of 29 fully Human, mean 62%.** Expected by the line: nine in ten. **Round 2 at 40%: 6 of 16, mean 62%.**
- **12 of the 28 drafts now have a fully Human version:** 6 of our 16 usual test drafts (none of them had one from the writer from notes without choosing) and 6 of the 12 other subjects.
- For 6 drafts neither writer has a try over the line: electricity (N1), noise cancelling (N2), the four-day week (B003), a coastal town before a cyclone (B031), home office, source code. For 2 more (B014, B020) only tries more than twice as long as the draft.

**Why the line gave way.** A detector that is right on texts nobody chose by it is less right on the best of 256 by its own score: among so many there are always some that fool it. Within these 29 its scores hardly go with the readings any more (0.27 and 0.24). Choosing among 28 it was right 8 times out of 9.

**Facts:** the 13 that pass have on average 10 points missing, 3.5 wrong and 3 added, the others 7.6, 3.4 and 3.9. So passing isn't bought with errors, but with points left out. Length 1.36 times the draft.

**The stricter open judge failed.** Asked to name each error first, gpt-oss-20b often copied the form of the answer or broke it off (38 of 56 readable), and its counts have nothing to do with Haiku's. The lenient one at least orders texts by wrong statements (0.68 on the 17 it answered readably). A judge has to come from a bigger open model.

**Next, running** (`job11/`, $1.46 an hour, about 2 hours): **a council.** Four new detectors on four base models (Qwen3 4B and 14B, Mistral 7B, Llama 3.2 3B), taught as the first one, but a fifth of the models' side are tries that fooled the first one. What fools one shouldn't fool all. The 146 readings of this writer's texts are the exam; none goes into the teaching. Also: for the 18 drafts that hadn't passed with the first writer, notes in other shapes (without the general remarks at the end, in another order), 192 tries each.

## 23:55 UTC, 27 Dec: keep the beginning that reads Human and let the writer go on from there. 23 of 28 drafts now have a fully Human version. The texts still aren't good enough to hand over

**1. Four more detectors don't help.** They were built on other base models and taught with the tries that had fooled the first one (one of the four failed for want of a program part). On the 45 texts chosen by the first detector they go with Pangram no better than a coin (0.40 to 0.54, the first one 0.63, where 0.5 is a coin). So the choice can't be made much sharper this way.

**2. Rows of bare items are a mark of texts that fail, but choosing against them gains nothing.** Drafts that keep failing have the most of them (Porto 1.6 per 100 words, electricity 1.5, household papers 1.5; careers 0.5, confirmation bias 0.5), and a model's points produce twice as many as a person's (1.67 against 0.82). That fits what Joel said about things named without being explained. But 27 tries chosen for having few of them: 9 fully Human, mean 52%, no better than before. hackathon apps [100%](https://www.pangram.com/history/7f8a2c59-2d34-4aa0-8d51-8f8902a4d4ef), [97%](https://www.pangram.com/history/ff13e383-5895-406d-b6bb-d89de74a1854); photo policies [84%](https://www.pangram.com/history/caef5525-26c2-45d1-8f8e-f83a8770cd76); faith and the state [0%](https://www.pangram.com/history/2948635b-3b01-41ab-8fb6-152141375280), [21%](https://www.pangram.com/history/452e1923-b19a-471e-8212-216b8d386ba1); cloud computing [33%](https://www.pangram.com/history/ec684bfa-3db0-42a6-adb1-c3db6dfe9ff2), [68%](https://www.pangram.com/history/f5de36ab-d27f-48c1-9e81-b15b114a5b13); cost-benefit analysis [100%](https://www.pangram.com/history/e8d54cbd-e7ca-44d9-a6df-60bc58111ec6), [100%](https://www.pangram.com/history/6232d8ce-840d-41f2-a59f-b8dc12d7b816); storefronts [0%](https://www.pangram.com/history/f421ff82-4499-4a7e-a1a5-b435e2fa978e), [0%](https://www.pangram.com/history/21b609e1-9a44-4f11-bf8a-871f8fa402bf); careers [100%](https://www.pangram.com/history/e895b882-8d41-416b-a055-e79e8b430e47), [56%](https://www.pangram.com/history/36cd8ddf-f5ef-4fec-a09d-4b42dde223d8); government debt [100%](https://www.pangram.com/history/42fcf7ba-28d9-4ac0-94bf-552a57e9f2c3), [73%](https://www.pangram.com/history/a7d5b041-4bc2-4d41-aa5a-fea95b980eee); how a web page loads (B007) [42%](https://www.pangram.com/history/bcf16bab-ebe2-48dc-9ad2-23596f977d5c); services only online (B018) [100%](https://www.pangram.com/history/bfe121c7-c4fb-42cf-8bc3-abf2d5809ef8), [0%](https://www.pangram.com/history/5c4087a4-8047-4b70-884f-616e55298d29); libraries that teach repairs (B019) [100%](https://www.pangram.com/history/a1239fd9-54df-48db-b9c3-60503a20e757), [0%](https://www.pangram.com/history/e7b9af6d-ea7d-4141-ab0e-f06684780068); repairing instead of replacing (B020) [0%](https://www.pangram.com/history/681ad473-1d17-4c13-9237-be88eb4b656f); confirmation bias (B027) [100%](https://www.pangram.com/history/6a48bbb7-495a-43f4-a1d7-8be42b66b7a8), [100%](https://www.pangram.com/history/c6edfa87-8217-4900-a718-53464cdb0239); recurring tasks (B036) [20%](https://www.pangram.com/history/3880cdf9-41ca-4bee-b155-7b4ea9b4a936), [0%](https://www.pangram.com/history/72b94392-6858-4bfd-86cd-3a26d86e3f82); emergency fund (B041) [18%](https://www.pangram.com/history/a8fc2af4-7ffd-42c3-902f-54b24e848ad3); meetings (N4) [0%](https://www.pangram.com/history/ade12b59-34fc-4cf6-8125-a613b84779a0).

**3. Notes in another shape help the hard drafts.** For the 18 drafts that kept failing, the notes were given without the general remarks at the end, or in another order, or both with more asides. Before, 41 chosen tries of twelve of these drafts had been read: 3 fully Human, 22% on average over the drafts. Now 30 tries of all eighteen: 6 fully Human, mean 37%. Electricity, noise-cancelling headphones and recurring tasks have their first fully Human version; source code and faith and the state had one only from the writer after its second training round.

**4. The end is where it goes wrong, so only the end should be redone.** Two texts were Human down to the last paragraphs. Cutting that end was enough (in one it said the same thing a third time, in the other it was a single stray sentence): clothes rental (B014) [83%](https://www.pangram.com/history/40d9cde3-78f3-4ecc-9222-2412a376f7a1) → [100%](https://www.pangram.com/history/f9574b1b-4c6c-4f0a-98ff-5f3b2f28ad15); storefronts [91%](https://www.pangram.com/history/5984c33d-c5df-4404-a0dc-896f41f12a1c) → [100%](https://www.pangram.com/history/cd33cc61-763f-4c66-81b7-17d2333be950).

Then the general form of it (`contprep.py`, `job11/cont14.py`): keep the part Pangram calls Human, back to the last full paragraph, let the writer go on from there 128 times, choose with our own detector. **6 of 13 fully Human, mean 67%**, and these are the drafts that nearly always failed. First Human versions of the emergency fund, household papers, the town in a cyclone and repairing instead of replacing.

| draft | notes in another shape | gone on from a Human beginning |
|---|---|---|
| lower electricity bills (N1) | [100%](https://www.pangram.com/history/f248c8b0-34e8-4be3-964f-2d744ca4ceb3) without the closing remarks |  |
| noise-cancelling headphones (N2) | [0%](https://www.pangram.com/history/52050c58-6e62-45c1-a7f4-102e58ae6b93) without the closing remarks, [100%](https://www.pangram.com/history/544d20a1-2fae-4365-936e-cec3307bf8ce) all three |  |
| Porto (N3) | [0%](https://www.pangram.com/history/4516693e-c675-4028-9da3-c1b045ad8f43) all three, [0%](https://www.pangram.com/history/a865e985-ff7f-4fde-92a0-0d2f0a040184) without the closing remarks |  |
| meetings (N4) | [100%](https://www.pangram.com/history/49b72f56-883d-403b-a8ff-06f5c24d6e85) other order |  |
| four-day week (B003) | [0%](https://www.pangram.com/history/87e72b16-dce0-4c06-a41f-8fe03647a214) all three, [0%](https://www.pangram.com/history/7b113220-dbce-4110-abf7-4ab0f2ecfce0) all three | [20%](https://www.pangram.com/history/b000746f-68db-48b0-9dbd-667fc129f0bd) (kept 269 words) |
| clothes rental (B014) | [30%](https://www.pangram.com/history/1ac41df3-dfb3-44ba-a068-1986a22b4bc6) all three, [83%](https://www.pangram.com/history/40d9cde3-78f3-4ecc-9222-2412a376f7a1) all three | [100%](https://www.pangram.com/history/276d4ec2-312a-4f76-94d8-588916085788) (kept 694 words), [92%](https://www.pangram.com/history/0a976bff-c560-4e71-aab8-acac018c767a) (kept 238 words) |
| repairing instead of replacing (B020) | [16%](https://www.pangram.com/history/201ece15-2088-49b2-886f-6aaba7c4aec2) all three, [41%](https://www.pangram.com/history/b3790d11-25f6-48cc-a7ab-59285c0bc744) other order | [100%](https://www.pangram.com/history/7919e9ce-1965-4dd1-b4ae-4e6066baba20) (kept 340 words), [61%](https://www.pangram.com/history/9a3a313c-8c3f-486d-a88a-2a0444d14736) (kept 153 words) |
| a town in a cyclone (B031) | [41%](https://www.pangram.com/history/472f5dfd-78f6-4f44-a741-5cd36164a63b) all three, [26%](https://www.pangram.com/history/87b3b5dc-e717-405c-a329-f3ccffb91733) all three | [100%](https://www.pangram.com/history/31a9f9ff-c3de-4f5f-8867-5556057a9c0a) (kept 327 words) |
| recurring tasks (B036) | [100%](https://www.pangram.com/history/8a9c27ce-0317-4680-b886-9578f5cf4c61) all three |  |
| emergency fund (B041) | [30%](https://www.pangram.com/history/113ed9ad-3937-4d2f-ba8c-f221e4bfb014) other order, [0%](https://www.pangram.com/history/8b5eb706-d942-4a45-81be-9be7743a7de9) without the closing remarks | [100%](https://www.pangram.com/history/b38a6c6d-1565-4d9e-bc6e-b503c24256f6) (kept 151 words), [50%](https://www.pangram.com/history/cfdbef89-a126-4f2c-aacf-e27384d22205) (kept 155 words) |
| household papers (B045) | [0%](https://www.pangram.com/history/090f45be-4821-488b-b834-2b6bf91a724c) all three, [66%](https://www.pangram.com/history/7ec20ebb-396f-4adc-809e-85a47fdafb36) all three | [100%](https://www.pangram.com/history/e0fa5f8b-099e-4b85-8f5f-cb429ff4eb52) (kept 820 words), [49%](https://www.pangram.com/history/144c7c05-39be-4c29-a073-fed4a293a074) (kept 819 words) |
| government debt | [79%](https://www.pangram.com/history/17c6da15-3b17-44dc-816f-8f5ed59b79ac) all three |  |
| source code | [100%](https://www.pangram.com/history/12343172-4aa5-4c10-91d1-ab1d4cb8dc7a) all three |  |
| storefronts | [0%](https://www.pangram.com/history/97cf6438-1e7a-4cee-a70e-f5a43f43205c) all three, [91%](https://www.pangram.com/history/5984c33d-c5df-4404-a0dc-896f41f12a1c) without the closing remarks | [100%](https://www.pangram.com/history/a62925dc-0236-4f32-8e74-99fe4525bf1a) (kept 563 words), [0%](https://www.pangram.com/history/bbd8513d-87a5-4d07-ab64-6825919eb10c) (kept 191 words) |
| shoes | [0%](https://www.pangram.com/history/90bdf382-3c1d-4bc3-b73e-dc63132987e8) other order, [0%](https://www.pangram.com/history/28ae1444-bd49-4a1a-956b-0c3367c98d36) other order |  |
| home office | [0%](https://www.pangram.com/history/7689c197-1c51-454f-bf21-91f859e5d6cf) other order, [0%](https://www.pangram.com/history/17aa18d5-4539-48ff-9ccf-3101446ff862) all three | [0%](https://www.pangram.com/history/cc9b94d5-6f85-4c98-87b1-f0ee0245172a) (kept 173 words) |
| faith and the state | [0%](https://www.pangram.com/history/65b4505a-92bc-42dd-b6cc-b147a10747bf) all three, [100%](https://www.pangram.com/history/983789f1-d14e-4c36-821d-5dd1b93f7c99) all three |  |
| presentation aids | [0%](https://www.pangram.com/history/e4dc7925-9c0e-4913-97fe-db0f969a178f) other order |  |

**Where it stands: 23 of 28 drafts have a fully Human version** (12 at 20:25). Still none: the four-day week, Porto, shoes, presentation aids, home office. This is the count after several tries and several readings per draft, on drafts we have been working with for days. It isn't a pass rate. That needs drafts nobody has touched; twelve are on their way (below).

**What is still wrong with the texts.** Reading Human doesn't make them good. The 14 that passed today have on average 2.5 statements that contradict the draft, 4 invented facts and 11 points missing, by Claude Haiku's count. The electricity text ends with an invented author's biography, the recurring-tasks one opens with a quotation given to the wrong person, and the cyclone one is partly nonsense and invents an author and wind speeds. None of the five I read could go to a user as it is.

**Not the reason, though it looked like it:** repetition. Passing texts repeat themselves slightly more than failing ones (`repeat.py`), and within one text the marked stretches don't differ much from the others: twice as many "should" and "must", more bare instructions (`within.py`, 46 texts).

**What it would cost.** Pangram asks $0.05 per 100 words through its API ([Pangram](https://www.pangram.com/knowledge-hub/pangram-subscription-tiers)), so one check of an 800-word text is $0.40. A product that checks and goes on three times pays more than $1 a text for the checks. The writing itself costs cents.

**Two things didn't run.** The notes in which every item says what it is for: the small open model only split the rows and left out the reasons, and the writing was stopped to free the machine. The repairs: the big open model (gpt-oss-120b) didn't fit on the disk because the loader fetched a second copy. The first cost about $0.65 of machine time, the second a few cents.

**Next, running** (`job12/`, $1.50 an hour, about 1.5 hours): twelve fresh drafts go the whole way (six by gpt-oss-120b, six by Claude Haiku, as test inputs only): notes, 80 tries, one reading, then on from the Human beginning, at most four readings each. And 31 passing texts are repaired by the big open model, change by change, each change with its reason and undoable on its own; then we see whether they still read Human.

Pangram credits: 1,612 left. Run 11: $4.95.

## 01:40 UTC, 28 Dec: first test on fresh drafts, 6 of 12 fully Human (4 at the first reading). Mistakes can be repaired change by change without losing the reading: 28 of 31. Reading Human is no longer the hardest part, the quality of the texts is

**1. Fresh drafts, the whole way.** Twelve requests nobody had worked with; six drafts by gpt-oss-120b (about 1,300 words), six by Claude Haiku (about 700, test inputs only). Notes by the open model, 80 tries each by the writer, one chosen by our own detector, no Pangram reading until then. After that at most four readings of a whole text per draft: keep the Human beginning and go on, cut a sentence, or take the next try (some openings were read alone as well).

| draft | written by | readings, in order |
|---|---|---|
| balcony vegetable garden | gpt-oss-120b | [100%](https://www.pangram.com/history/90f18723-6a59-4432-85de-8d1a20b585e8) |
| sleep for students | gpt-oss-120b | [20%](https://www.pangram.com/history/8c2b204a-fe56-49b5-8b0d-1f0022d8b326), [0%](https://www.pangram.com/history/c4645843-7e87-43e9-ac19-b4f7198b3258), [0%](https://www.pangram.com/history/11c121c5-0b43-4892-922d-2b962d5e06aa), [67%](https://www.pangram.com/history/13cfa0f9-dfb6-48ca-8588-01f410ecf15b) |
| onboarding remote employees | gpt-oss-120b | [9%](https://www.pangram.com/history/1303744b-4028-4732-a5c2-5e878106a1f7), [13%](https://www.pangram.com/history/80f0a04b-3a2b-487b-b6a8-bf1963724205), [0%](https://www.pangram.com/history/7ada73c5-c145-48fb-a630-4a88f64d36b4), [50%](https://www.pangram.com/history/75445711-74d4-47dc-9930-20db8834217d) |
| electric car for a family | gpt-oss-120b | [37%](https://www.pangram.com/history/9c3e13eb-822a-4d31-aa9a-fdca7f46e1b1), [93%](https://www.pangram.com/history/13022643-1983-401b-a0e8-604afbd4d22b), [100%](https://www.pangram.com/history/a555dbb8-8b13-4ab7-a275-a13d37d322ee) |
| job interview | gpt-oss-120b | [64%](https://www.pangram.com/history/62386e67-dda0-4b96-a701-1ba70029c3e5), [0%](https://www.pangram.com/history/179095b4-78d3-4e19-80a8-84b13541b597), [55%](https://www.pangram.com/history/de2d0344-287c-4fc6-bf09-788162a030c5), [54%](https://www.pangram.com/history/4af0eb8c-376f-4153-9a32-fd531babcc12) |
| how tea became British | gpt-oss-120b | [100%](https://www.pangram.com/history/fc74af59-c8af-42d6-bbd1-499e7885eb37) |
| compound interest | Claude Haiku | [100%](https://www.pangram.com/history/d80acaed-a14b-46ab-9253-be214c32c727) |
| puppy biting | Claude Haiku | [100%](https://www.pangram.com/history/ab658938-ed38-4bf8-90c5-5251e9e8ac7f) |
| second language as an adult | Claude Haiku | [47%](https://www.pangram.com/history/840da907-977d-45d9-8b8a-91e8aaede8c8), [100%](https://www.pangram.com/history/d00a9aec-e319-435e-a1a3-0c2bb18ffbbb) |
| three days in Istanbul | Claude Haiku | [18%](https://www.pangram.com/history/29db5675-399d-4373-86ec-c06cb4f23558), [33%](https://www.pangram.com/history/663d3eff-b1c9-4778-8947-3f932a701ff5), [37%](https://www.pangram.com/history/0953e3d5-81e2-4241-be6f-be74703467ef), [36%](https://www.pangram.com/history/e311019b-b3a4-42e5-8005-bbb09fd8a4ef) |
| food waste in small restaurants | Claude Haiku | [46%](https://www.pangram.com/history/c29750e4-e76e-41c1-b816-c1a38978eba5), [56%](https://www.pangram.com/history/c4a65a16-0dd1-45cf-869e-6504a204943f), [58%](https://www.pangram.com/history/d4f2c418-fb86-42cd-936c-3fd587d9975c) |
| AI tools and teachers | Claude Haiku | [0%](https://www.pangram.com/history/c7a94fbc-415c-4096-af2f-67da540cfeb2), [77%](https://www.pangram.com/history/788c8908-b242-4d95-872c-80c40f3bdd6f), [92%](https://www.pangram.com/history/8da02d60-3982-4146-9d2a-248a76244ca2), [82%](https://www.pangram.com/history/00704ad4-2651-44dd-b044-d84204600580) |

**4 of 12 fully Human at the first reading (mean 53%), 5 after two, 6 after three, still 6 after four.** For comparison: Joel's goal is 98%. The drafts by both models pass equally often (3 of 6 each). It took 445 credits, 37 a draft; at Pangram's API price that is about $1.85 a draft.

**2. Repairs (`job12/mend13.py`, `again13.py`).** 31 texts that read Human got a list of what's wrong, invented or missing against the draft (Claude Haiku's list). A big open model (gpt-oss-120b) then changed single sentences: shown the whole draft it copied the draft's sentences, so it was shown the bare notes instead, and then 91% of the words stayed. Every change is logged with the old words, the new words and the reason, and each can be undone alone. That is the change log Joel asked for on 27 Dec, 07:07.

- 16 of 31 still read fully Human after about 10 changes each.
- For 14 of the other 15 only the changes standing in marked stretches were taken back or put in words closer to the original: 12 fully Human. **Together 28 of 31, with 9 changes each.**
- Of the 145 listed problems in these 28 texts, 124 are gone, 19 still stand, 2 weren't real.
- A second round (17 of these texts, and six more: five fresh ones and the four-day week) on what the checker found next: 17 of 23 at once, 21 of 23 after taking back the marked changes.

| text | repaired | marked changes taken back | second round | taken back again |
|---|---|---|---|---|
| hackathon apps | [76%](https://www.pangram.com/history/c243f6db-eceb-4a22-93a6-995a780717ff) | [100%](https://www.pangram.com/history/de529431-a9cc-4bc2-be2c-d19fdb95839d) | [89%](https://www.pangram.com/history/0045e9db-7962-411f-8f55-fd87e162db6c) | [100%](https://www.pangram.com/history/1e5f9557-f29d-43aa-8b49-ca777e6bb2ac) |
| hackathon apps, other try | [100%](https://www.pangram.com/history/673ba9a9-3b3d-4ac5-aa78-ee12e5e63faa) |  |  |  |
| careers | [62%](https://www.pangram.com/history/04b8d444-9550-4c22-8548-01e1f4aff6a2) | [100%](https://www.pangram.com/history/fc7a1d6f-be89-45c0-9416-1286ae757af6) | [100%](https://www.pangram.com/history/86bb4c08-2c23-4a3c-a314-39bd11204ebf) |  |
| careers, other try | [100%](https://www.pangram.com/history/fe5c886e-dbdc-4779-b498-3552c9e7bb09) |  |  |  |
| cost-benefit analysis | [100%](https://www.pangram.com/history/f140cfd7-7d3e-4579-964c-4bfbe9945c8b) |  | [100%](https://www.pangram.com/history/052593e5-09aa-45dd-a1d6-6545d8512e0f) |  |
| cost-benefit analysis, other try | [91%](https://www.pangram.com/history/4a4fe35c-6afd-49cc-89db-e9616181ea66) | not tried again |  |  |
| confirmation bias | [100%](https://www.pangram.com/history/4499ebe4-67ce-4f80-92a5-a6405cdcf516) |  | [100%](https://www.pangram.com/history/6694c943-8208-4aac-839e-e0c1f7a90bb6) |  |
| confirmation bias, other try | [62%](https://www.pangram.com/history/380b2ba4-b1af-40d7-b0a6-824626c6a17c) | [100%](https://www.pangram.com/history/082497ae-0f08-411c-9ef1-2fa601065db0) |  |  |
| libraries that teach repairs | [29%](https://www.pangram.com/history/e8ae09e1-83c6-44e4-8771-e252cf2d88a5) | [100%](https://www.pangram.com/history/4ff617e4-ce4a-472c-a97f-d142ff00d576) | [20%](https://www.pangram.com/history/473329b8-be26-490a-b99b-e87916e62895) | [29%](https://www.pangram.com/history/a3028eec-36a3-4163-939f-e34760b27daa) |
| libraries, other try | [100%](https://www.pangram.com/history/509ec908-ad7f-476b-baf4-b9df7d82c609) |  |  |  |
| services only online | [100%](https://www.pangram.com/history/42fd8c47-fe2c-4082-b4e1-5901071b34de) |  | [100%](https://www.pangram.com/history/3307d9fe-18bc-4d98-be86-2509b213e6e1) |  |
| services only online, other try | [87%](https://www.pangram.com/history/0dd9aac3-b363-40a6-a53d-aa075c475569) | [100%](https://www.pangram.com/history/cb423409-8f8f-458f-a3b4-9c2a48ce5d94) |  |  |
| photo policies | [100%](https://www.pangram.com/history/fc0b583f-e3cf-4d9d-a655-721b276cc27d) |  |  |  |
| photo policies, other try | [100%](https://www.pangram.com/history/e32a04c6-d4c9-4694-9c4f-70bc7de1d662) |  |  |  |
| cloud computing | [0%](https://www.pangram.com/history/e4d0add2-0186-4953-b779-1f86c21c449c) | [100%](https://www.pangram.com/history/98ed601b-e48c-4304-9097-6b5fd2996d3e) | [100%](https://www.pangram.com/history/f5f3fbe9-387d-461f-b5e0-c180213b338c) |  |
| weekend by train | [100%](https://www.pangram.com/history/c51c7be4-46c5-4b23-979f-2123bb191807) |  |  |  |
| how a web page loads | [100%](https://www.pangram.com/history/43583710-7718-4b46-b9a6-36d636dbb2e2) |  | [100%](https://www.pangram.com/history/4c89612e-9c10-4531-a8bc-31671023837b) |  |
| how a web page loads, other try | [48%](https://www.pangram.com/history/6b4e8863-37a2-4b74-bb2e-c0da3e84141c) | [100%](https://www.pangram.com/history/dd2b3d70-aa3e-4014-b1d6-44a053e64d86) |  |  |
| source code | [29%](https://www.pangram.com/history/42894f79-d4f8-47be-af8a-8d26f12bb034) | [100%](https://www.pangram.com/history/0a7977b4-b4c3-4c30-9ed2-ce8fac1c5f73) | [100%](https://www.pangram.com/history/d2b17dec-2688-47b4-bd40-a4f71ccec2ef) |  |
| source code, other try | [100%](https://www.pangram.com/history/e08a6d60-6390-4e76-8ef5-534c92e657cd) |  |  |  |
| faith and the state | [100%](https://www.pangram.com/history/42ccfafe-09fe-4130-9a54-68987efc73f0) |  | [100%](https://www.pangram.com/history/a4f6a50c-9018-40e8-b328-3c4537da0854) |  |
| faith and the state, other try | [11%](https://www.pangram.com/history/d238a4d8-d737-4dd7-b707-8725391221ff) | [49%](https://www.pangram.com/history/9d758b23-0121-4764-8ef7-4e7b7fcfe11d) |  |  |
| government debt | [100%](https://www.pangram.com/history/299f1d20-51b1-4abb-ad12-4f6c71ab5610) |  | [100%](https://www.pangram.com/history/9f77611e-9b9d-4364-979a-1837602516e8) |  |
| government debt, other try | [100%](https://www.pangram.com/history/9867b488-f058-48ea-a738-7479017b56c6) |  |  |  |
| meetings | [34%](https://www.pangram.com/history/2f2cf3cf-e505-48b1-9283-9e7c483ec636) | [100%](https://www.pangram.com/history/e2b98b31-429a-49d2-abf0-1b23b17640f2) | [100%](https://www.pangram.com/history/95757a0d-2ba3-4e0a-b389-20ef92e59cb5) |  |
| meetings, other try | [30%](https://www.pangram.com/history/42f88993-232f-4c47-b102-42f10c1c58b5) | [86%](https://www.pangram.com/history/8bfe01b1-6151-4f4a-8cb0-7914a4c364dc) |  |  |
| recurring tasks | [83%](https://www.pangram.com/history/ab78efcc-5010-4cdb-84ad-888d4aa6dc0c) | [100%](https://www.pangram.com/history/74aed36d-69d2-4ec3-a406-d7db9bf6a9ea) | [100%](https://www.pangram.com/history/607bd53d-fb95-4528-b0a1-7436f1ee882e) |  |
| electricity | [6%](https://www.pangram.com/history/934ba7a0-7797-491e-83ce-45d04f687e45) | [100%](https://www.pangram.com/history/bd41773b-f9c1-422b-9052-fba043b120d2) | [0%](https://www.pangram.com/history/08cda6ed-ed66-42ba-b03b-204e4dce855f) | [100%](https://www.pangram.com/history/cf061955-bdb4-41a0-a8a9-5433cbd7d8c2) |
| headphones | [100%](https://www.pangram.com/history/770e97c5-b5bd-40c2-8b0d-3a4f938d45db) |  | [100%](https://www.pangram.com/history/807a072c-229e-4c5e-8527-10347d0f0114) |  |
| clothes rental | [100%](https://www.pangram.com/history/adff6840-ad00-4ccf-9180-71e78617f8e0) |  | [100%](https://www.pangram.com/history/73135c9c-95c4-4e59-a40d-5e7b01893fd1) |  |
| storefronts | [75%](https://www.pangram.com/history/0c634820-caa2-4eee-966d-fabe2764bdf4) | [100%](https://www.pangram.com/history/19315f81-489a-4363-b22b-8acccd09af8c) | [100%](https://www.pangram.com/history/cb94c35b-02c2-4fde-aae2-94c34da46cf8) |  |
| *fresh:* balcony garden | [64%](https://www.pangram.com/history/f50d35f1-606f-4735-9811-0f86562e2911) | [83%](https://www.pangram.com/history/31be154a-5bc6-4407-a54f-15657c345743) |  |  |
| *fresh:* tea | [100%](https://www.pangram.com/history/9bf1aacb-1462-4311-b260-85239d5372db) |  |  |  |
| *fresh:* compound interest | [84%](https://www.pangram.com/history/3a2ffd42-8311-49ca-a611-f3173e444ea7) | [100%](https://www.pangram.com/history/6e2e00e0-77ac-47fa-a361-f9bada37b7c7) |  |  |
| *fresh:* puppy biting | [100%](https://www.pangram.com/history/a20a668f-4e93-4efb-a5a1-f23b8fb0e1cb) |  |  |  |
| *fresh:* second language | [80%](https://www.pangram.com/history/697f2a4c-d9e9-44e5-a5dd-d8734b2f892c) | [100%](https://www.pangram.com/history/6e12cb1a-d560-4d72-b334-7fe377aada14) |  |  |
| four-day week | [100%](https://www.pangram.com/history/525d976d-c4b8-434e-8059-a6bc8fbea588) |  |  |  |

The changes Pangram marks are the smooth ones. In the compound-interest text one added sentence made the difference between 84% and 100%: "Check how often interest compounds and the exact rate before you commit." Everything else that had been repaired could stay.

**3. The five drafts that had no Human version.** Openings chosen by our own detector read Human in 12 of 20 cases, and those of the fresh drafts in 11 of 12. But an opening that is Human alone can turn AI once the rest stands behind it, so it proves less than hoped. Gone on from there: the four-day week and shoes now have a Human version. **25 of 28 old drafts do; Porto, presentation aids and home office don't.**

| draft | openings of about 200 words, read alone | whole texts gone on from them |
|---|---|---|
| four-day week (B003) | [100%](https://www.pangram.com/history/5452e575-f52b-4ac0-b5b6-9171499f66bf), [100%](https://www.pangram.com/history/1078ae57-7fb7-4404-9327-2afbe89e63a1), [100%](https://www.pangram.com/history/027e6299-c87c-4fd5-9345-54cc2c084282), [0%](https://www.pangram.com/history/eaf3fcff-83b7-4652-ad19-cc8bd850e262) | [100%](https://www.pangram.com/history/7f985664-15a5-470e-ae43-a4e286c8abd3), [52%](https://www.pangram.com/history/64843143-0325-484e-a320-99521f2e9edd) |
| shoes | [100%](https://www.pangram.com/history/026bb3ac-0a2f-44ed-88eb-8a2f3c2adfbc), [100%](https://www.pangram.com/history/6c2e2d14-3ee6-4f90-936d-ef193a5ad655), [0%](https://www.pangram.com/history/e3499317-5306-428c-b838-8cd3542becc2), [0%](https://www.pangram.com/history/2a9f2cbc-f4cb-480f-993a-4bc403c77893) | [54%](https://www.pangram.com/history/a581d332-f7e0-4976-970e-c88a0fbee556) → [63%](https://www.pangram.com/history/8a7f2f68-2662-4358-a32d-ef0f37ed5b41) → [100%](https://www.pangram.com/history/c3c7717e-6267-4a37-97b7-991ecc277b04), [14%](https://www.pangram.com/history/92a52e3c-9272-416a-a7f7-0e6846c87e60) |
| home office | [100%](https://www.pangram.com/history/c0af1e08-b5e9-44bb-8806-23c7f7cc73c2), [100%](https://www.pangram.com/history/21e25f6f-e5bb-4e40-9396-c120c5d30614), [100%](https://www.pangram.com/history/44629e6a-9c97-4cf3-a876-a2f0cefb48a3), [72%](https://www.pangram.com/history/c2c3a0fe-05c5-4679-a4fa-45ce9ec4b74e) | [81%](https://www.pangram.com/history/b412bd00-c40c-4806-be26-6985ae3de5f4) → [49%](https://www.pangram.com/history/a6390bee-c1e6-4221-85fc-71fea4bb1d14), [49%](https://www.pangram.com/history/0befb95e-1217-429e-91b0-26819a096b72) → [25%](https://www.pangram.com/history/3f16770f-160e-4000-80cf-8be55b01fab6) |
| Porto (N3) | [100%](https://www.pangram.com/history/5d7af085-439d-48f0-9a15-7d368dc8fb08), [100%](https://www.pangram.com/history/9ec5d83f-0ee8-48e9-ae83-968f65078587), [0%](https://www.pangram.com/history/86dd99b5-0a28-4222-8cef-0403ecb50411), [0%](https://www.pangram.com/history/b5ec8de6-94c2-412b-a933-327951df4c54) | [12%](https://www.pangram.com/history/e0331928-22dc-4253-8fe2-f42708ca26bc), [0%](https://www.pangram.com/history/37359d0f-ce7a-4e8a-991d-5088315c1625) |
| presentation aids | [100%](https://www.pangram.com/history/ffa1a261-7864-4c15-8c3c-c7626f033427), [100%](https://www.pangram.com/history/63251a79-448e-401a-8d5c-063d3b0ab59c), [0%](https://www.pangram.com/history/1d8c3161-f3a8-4176-9d88-9fe9b17b9d65), [0%](https://www.pangram.com/history/b54f7d90-085f-4cb2-8ee6-e0d0540e92db) | [25%](https://www.pangram.com/history/7ae8f8d4-0654-4075-baff-847bdb06aa20) |

**What is wrong with the texts now.** The checker finds new things each time it is asked: after two rounds 0.7 listed and 1.6 new problems a text, and only 3 of 23 texts with nothing left. Some of it is trifles, some isn't. In the puppy text the repair corrected four things and nobody noticed that it tells people to choose chew toys "small enough", which is the opposite of safe. The compound-interest text had wrong sums and mixed up a single deposit with yearly saving; the figures are right now, but a sentence about credit cards has lost its context. The tea text has a frame of its own ("the 'natural evolution' story") that the draft doesn't have. So: facts can be repaired, a muddled way of telling can't, and that comes from the choice. Our detector chooses what reads like a person, not what is clear.

**Next:** choose for clarity too. Among the 20 tries our detector likes best, a big open model picks the one that is clearest and closest to the draft, before anything is read by Pangram. Then repair, then read. Test on the same twelve fresh drafts (their first readings above are the comparison), with a stricter check for unsafe or senseless advice.

Pangram credits: 350 left. Run 12: $2.42, machine given back 01:26.

## 02:05 UTC, 28 Dec: choosing for clarity makes better texts but fewer pass (2 of 12 instead of 4). Muddle and invention come from the writer itself, so it is trained again on cleaned pairs

**The test (`clear.py`).** For each of the twelve fresh drafts, the 20 tries our detector liked best were rated against the draft by Claude Haiku: how clear, how many senseless sentences, unsafe advice, wrong statements, inventions, own experiences, missing points. The best one went to Pangram (one reading each).

| | clear (of 10) | senseless sentences | unsafe advice | wrong | invented | own experiences | missing | fully Human | mean |
|---|---|---|---|---|---|---|---|---|---|
| first choice, by our detector alone | 5.1 | 2.7 | 0.8 | 2.4 | 3.9 | 3.0 | 3.8 | 4 of 12 | 53% |
| chosen for clarity too | 6.7 | 1.6 | 0.1 | 1.1 | 2.6 | 0.2 | 3.2 | 2 of 12 | 40% |

| draft | first choice (detector only) | chosen for clarity too | clear, of 10 |
|---|---|---|---|
| balcony vegetable garden | [100%](https://www.pangram.com/history/90f18723-6a59-4432-85de-8d1a20b585e8) | [0%](https://www.pangram.com/history/cfad7fb6-95a2-433c-8baa-8f7efd549816) | 5 → 8 |
| sleep for students | [20%](https://www.pangram.com/history/8c2b204a-fe56-49b5-8b0d-1f0022d8b326) | [23%](https://www.pangram.com/history/953dab08-f962-4aa5-a555-590f5d194556) | 5 → 8 |
| onboarding remote employees | [9%](https://www.pangram.com/history/1303744b-4028-4732-a5c2-5e878106a1f7) | [12%](https://www.pangram.com/history/80e9dbc0-b97f-4fe7-8895-11faf03703df) | 7 → 7 |
| electric car for a family | [37%](https://www.pangram.com/history/9c3e13eb-822a-4d31-aa9a-fdca7f46e1b1) | [0%](https://www.pangram.com/history/75ddcf89-26ea-464d-82b6-259413664b9e) | 7 → 5 |
| job interview | [64%](https://www.pangram.com/history/62386e67-dda0-4b96-a701-1ba70029c3e5) | [63%](https://www.pangram.com/history/f4292047-6660-419a-a52a-267d45a371ce) | 4 → 6 |
| how tea became British | [100%](https://www.pangram.com/history/fc74af59-c8af-42d6-bbd1-499e7885eb37) | [50%](https://www.pangram.com/history/a629d078-d8be-4030-95d7-a05fa43336f6) | 4 → 6 |
| compound interest | [100%](https://www.pangram.com/history/d80acaed-a14b-46ab-9253-be214c32c727) | [100%](https://www.pangram.com/history/5cbd99b1-b76e-4c28-bf48-3382547a34a2) | 5 → 8 |
| puppy biting | [100%](https://www.pangram.com/history/ab658938-ed38-4bf8-90c5-5251e9e8ac7f) | [100%](https://www.pangram.com/history/26d7f625-72dd-400b-b033-76c286c63ba0) | 5 → 7 |
| second language as an adult | [47%](https://www.pangram.com/history/840da907-977d-45d9-8b8a-91e8aaede8c8) | [56%](https://www.pangram.com/history/2baef350-8c3a-4087-96e0-53d66ae163f5) | 7 → 7 |
| three days in Istanbul | [18%](https://www.pangram.com/history/29db5675-399d-4373-86ec-c06cb4f23558) | [0%](https://www.pangram.com/history/58a1fd11-8a26-4eff-a0b3-a4bd06d48173) | 4 → 5 |
| food waste in small restaurants | [46%](https://www.pangram.com/history/c29750e4-e76e-41c1-b816-c1a38978eba5) | [0%](https://www.pangram.com/history/d8c1099c-b223-49fd-847b-a2336d351d3c) | 6 → 6 |
| AI tools and teachers | [0%](https://www.pangram.com/history/c7a94fbc-415c-4096-af2f-67da540cfeb2) | [72%](https://www.pangram.com/history/f0975504-71ca-4b6c-aa45-bd2708571ca2) | 2 → 7 |

**What it says.** Among the liked tries the clearer ones are liked a little less by our detector (order -0.27 over all 233), so choosing for one costs the other. And even the best of 20 is only 6.7 of 10. Choosing can't make good what the writer doesn't write.

**Where the muddle and the inventions come from (`pairlook.py`).** 32 of the persons' articles the writer learned from and 32 of its own texts, mixed and read alone: persons 7.2 of 10 with 0.4 senseless sentences, the writer 6.5 with 2.1. So it didn't learn the muddle from them; it can't yet say longer things without losing the thread. The inventions it did learn: the notes it was trained on leave out 3.5 facts, 1.1 own experiences and 2.9 other points of each article. It was shown thousands of times that a good text contains names, figures and memories that aren't in the notes.

**What is done about it, running now (`job13/`, $1.47 an hour, about 3 hours):**
1. An open model puts what is missing into the notes of all 6,045 articles, throws out bylines, author's biographies, links and captions, and says how clear each article is; only those with 7 or more stay.
2. Names, figures and own experiences are never left out of the notes any more. A new setting says how much the writer's own voice appears (none, light, own), so that an invented "I" can be switched off.
3. Two writers are trained on these pairs: the same 14B as before, and a bigger one, Mistral Small 24B (Apache licence, the version before any chat training), because a bigger model should keep the thread better.
4. Measure: clarity, inventions, our detector's liking, on 24 drafts with three settings; then Pangram on the twelve fresh ones.

Pangram credits: 195 left, enough for one such comparison.

## 04:15 UTC, 28 Dec: cleaned pairs make the writer a little clearer and more correct, but it invents as much as before. Next the points themselves are worked over before anything is written

**The pairs (`fill13.py`).** An open model put 15,308 notes in (24.8 to 27.3 an article), took captions, bylines and biographies out of 23% of the articles and dropped 372 unclear ones; 5,636 pairs. Counted again on the same 32 articles, the notes now leave out 1.8 facts, 0.8 own experiences and 2.2 other points (before 3.5, 1.1, 2.9): better, not complete.

**The writer (n15, the same 14B).** Claude Haiku's ratings of tries taken at random, twelve fresh drafts:

| | clear (of 10) | senseless | unsafe | wrong | invented | own experiences | missing | liked by our detector |
|---|---|---|---|---|---|---|---|---|
| before, notes as they come | 6.0 | 2.5 | 0.2 | 1.9 | 2.4 | 1.9 | 2.1 | 22% |
| before, reshaped notes | 5.1 | 3.1 | 0.5 | 1.7 | 2.8 | 1.6 | 4.3 | 41% |
| **now**, nothing to be added | 6.3 | 2.0 | 0.2 | 1.4 | 3.0 | 1.1 | 2.7 | 9% |
| **now**, some reasons and asides | 6.5 | 1.6 | 0.2 | 0.9 | 3.0 | 1.6 | 2.2 | 10% |
| **now**, reshaped notes | 4.8 | 3.2 | 0.2 | 2.1 | 3.6 | 1.2 | 5.2 | 13% |

So: about half as many wrong statements, fewer senseless sentences, no fewer inventions. The settings "nothing to be added" and "no voice" are followed only in part. Our detector likes the new texts much less, which was to be expected: it judges whose points a text makes, and a writer that keeps closer to the notes shows an assistant's points more openly.

**Pangram likes them better than our detector does.** Four of them (31 credits): puppy biting [100%](https://www.pangram.com/history/67d39534-2545-44d3-a612-908712472278), compound interest [100%](https://www.pangram.com/history/0cd3e049-f425-4018-85d9-f9377f689b58), tea [45%](https://www.pangram.com/history/031f08fc-0a54-46b5-bf66-420236a371e6), second language [36%](https://www.pangram.com/history/baa8165e-cf59-4d50-8b24-6acc9bb75d94). The same four drafts with the clear choice of 02:05: 100, 100, 50, 56%. The puppy text got through although our detector was against it.

**What follows.** Three times now a text got more faithful and passed less often: the points of an assistant's draft give it away, and a good writer can't hide them. Joel's own edits get through without inventing anything, because he changes the points: he cuts what everybody knows, says why a thing matters, puts first what counts. That belongs before the writing, and it is a job for a big model with judgment, not for the writer.

**Next, on the same machine (`job17/`):** gpt-oss-120b works the notes of 24 drafts over in five ways (strict editor, somebody from the practice, one thought through the whole text, a sceptical reader's questions, few changes), eight tries each. No new facts, names or experiences; every line says which old points it comes from or that it is new, and what was left out is listed with the reason, so the change log comes with it. Our notes detector, which reads bare points, chooses. Then both writers write from the old and the new points, and we see whether they pass more often without getting worse.

The bigger writer (Mistral 24B) is still training. Pangram credits: 162.

## 06:00 UTC, 28 Dec: the bigger writer is the first one that writes better AND passes more often: 5 of 9 fresh drafts fully Human at the first reading

**1. The bigger writer (n16: Mistral Small 24B, the version before any chat training, taught with the same 5,636 cleaned pairs).** Claude Haiku's ratings of tries taken at random for the twelve fresh drafts:

| | clear (of 10) | senseless | unsafe | wrong | invented | own experiences | missing |
|---|---|---|---|---|---|---|---|
| old writer (14B and two rounds) | 5.5 | 2.8 | 0.4 | 1.8 | 2.6 | 1.8 | 3.2 |
| 14B on the cleaned pairs | 5.9 | 2.3 | 0.2 | 1.5 | 3.2 | 1.3 | 3.4 |
| **24B on the cleaned pairs** | **6.4** | **1.4** | 0.2 | **1.1** | 3.1 | **0.6** | 3.1 |
| 24B, all notes in their order | 6.8 | 1.2 | 0.1 | 1.0 | 3.0 | 0.6 | 2.6 |

(The persons' articles it learned from: 7.2 with 0.4 senseless sentences, read alone.) The size of the model did more than the cleaning. Inventions stay at three a text.

**On Pangram**, nine of the twelve fresh drafts (the credits didn't reach for the other three), one text each, chosen by clarity first:

| draft | old writer, first choice | old writer, chosen for clarity | bigger writer |
|---|---|---|---|
| job interview | [64%](https://www.pangram.com/history/62386e67-dda0-4b96-a701-1ba70029c3e5) | [63%](https://www.pangram.com/history/f4292047-6660-419a-a52a-267d45a371ce) | [100%](https://www.pangram.com/history/480862e6-f520-45b2-8874-559901dfa82a) |
| sleep for students | [20%](https://www.pangram.com/history/8c2b204a-fe56-49b5-8b0d-1f0022d8b326) | [23%](https://www.pangram.com/history/953dab08-f962-4aa5-a555-590f5d194556) | [0%](https://www.pangram.com/history/fa2b6442-0dd6-4f6c-9afd-8268be1ddc47) |
| how tea became British | [100%](https://www.pangram.com/history/fc74af59-c8af-42d6-bbd1-499e7885eb37) | [50%](https://www.pangram.com/history/a629d078-d8be-4030-95d7-a05fa43336f6) | [100%](https://www.pangram.com/history/277393ec-1d81-4997-9cba-8c544cca11cd) |
| compound interest | [100%](https://www.pangram.com/history/d80acaed-a14b-46ab-9253-be214c32c727) | [100%](https://www.pangram.com/history/5cbd99b1-b76e-4c28-bf48-3382547a34a2) | [100%](https://www.pangram.com/history/1f6b7d67-6e80-4b68-a7fe-83e6e1c68fc0) |
| puppy biting | [100%](https://www.pangram.com/history/ab658938-ed38-4bf8-90c5-5251e9e8ac7f) | [100%](https://www.pangram.com/history/26d7f625-72dd-400b-b033-76c286c63ba0) | [100%](https://www.pangram.com/history/f621aabd-0a80-4b58-a04c-e222246020bd) |
| second language as an adult | [47%](https://www.pangram.com/history/840da907-977d-45d9-8b8a-91e8aaede8c8) | [56%](https://www.pangram.com/history/2baef350-8c3a-4087-96e0-53d66ae163f5) | [100%](https://www.pangram.com/history/e3cd1a7f-d2da-4648-8444-a865f049703a) |
| three days in Istanbul | [18%](https://www.pangram.com/history/29db5675-399d-4373-86ec-c06cb4f23558) | [0%](https://www.pangram.com/history/58a1fd11-8a26-4eff-a0b3-a4bd06d48173) | [34%](https://www.pangram.com/history/3059501f-d29a-423b-800d-6343a513fce9) |
| food waste in small restaurants | [46%](https://www.pangram.com/history/c29750e4-e76e-41c1-b816-c1a38978eba5) | [0%](https://www.pangram.com/history/d8c1099c-b223-49fd-847b-a2336d351d3c) | [36%](https://www.pangram.com/history/5da27271-9002-4cf2-a251-a33dc38f32b0) |
| AI tools and teachers | [0%](https://www.pangram.com/history/c7a94fbc-415c-4096-af2f-67da540cfeb2) | [72%](https://www.pangram.com/history/f0975504-71ca-4b6c-aa45-bd2708571ca2) | [47%](https://www.pangram.com/history/85ed5f42-6ef2-41b7-93fe-be1c63e0d60d) |
| **mean, fully Human** | 55%, 3 of 9 | 52%, 2 of 9 | **69%, 5 of 9** |

It is one reading per draft and nine drafts, so the difference (5 against 3) isn't proven. But for the first time a clearer text doesn't pass less often.

**2. That corrects what we wrote at 04:15.** There it said that faithful texts pass less often because an assistant's points give them away. The evidence for that was partly our own detector, which liked the new texts much less (8 to 10% against 22 to 41%). Pangram doesn't agree with it here: the second-language text had the worst mark of all from our detector (-3.5) and is 100% Human. The detector was taught with the old writer's texts and doesn't know the new ones.

**3. Working the points over first (`job17/`) didn't work with this model.** gpt-oss-120b was to change the notes the way an editor would, in five ways. It mostly squeezed them together ("shoe-mood match claim"), and left out the reasons it was asked for; only 570 of 960 plans were usable at all. Our notes detector took 1% of them for a person's, and the texts written from them were liked no more often. This says nothing about the idea, only about this model and these instructions. It is put aside while the bigger writer moves things forward.

**Next, running (`job18/`, $1.42 an hour, about 2.5 hours):**
1. A detector taught with the *new* writer's texts: it words persons' and assistants' points on 2,200 subjects, 4,400 texts. With the first detector of this kind, choosing among many tries took the old writer to 13 fully Human texts of 29 (20:25).
2. 64 tries for each of 40 drafts, chosen by it.
3. The ten best per draft are judged by a big open model, the two best repaired by it, change by change, so that the whole chain runs without Claude.
4. Then Pangram. For that the account needs new credits: 56 are left, a reading of the twelve fresh drafts takes about 130.

Run 13: $5.40, machine given back at 05:42.

## 06:32 UTC, 28 Dec: with 27 more readings the bigger writer's lead shrinks to 5 of 12 against 4 of 12. It writes better, it doesn't pass more often by itself. Our old detector does understand it

Joel opened an account with 3,000 credits at 06:18. 262 of them went into knowing what the bigger writer can do without help.

| fresh draft | first text (detector and clarity) | second text (clarity only) |
|---|---|---|
| balcony vegetable garden | [63%](https://www.pangram.com/history/5a22a483-adff-4b0c-a82b-1326d7ccebf7) | [0%](https://www.pangram.com/history/be3c8947-59a7-476e-b6cc-b32c9a878549) |
| sleep for students | [0%](https://www.pangram.com/history/fa2b6442-0dd6-4f6c-9afd-8268be1ddc47) | [0%](https://www.pangram.com/history/e2c1abe5-eb94-4142-9820-0a27aebd569c) |
| onboarding remote employees | [0%](https://www.pangram.com/history/e595e4ac-1cc7-4bc2-975c-594118b1d4f9) | [39%](https://www.pangram.com/history/e2a02e97-cbef-4308-a64d-cabe2929b5be) |
| electric car for a family | [88%](https://www.pangram.com/history/836f0089-f881-4660-b9c7-0b923f85aef4) | [33%](https://www.pangram.com/history/e675b003-ee87-454f-8ea1-fd2018417f60) |
| job interview | [100%](https://www.pangram.com/history/480862e6-f520-45b2-8874-559901dfa82a) | [49%](https://www.pangram.com/history/8772f54c-99e0-44da-84b3-9623edc97d74) |
| how tea became British | [100%](https://www.pangram.com/history/277393ec-1d81-4997-9cba-8c544cca11cd) | [100%](https://www.pangram.com/history/97821b5c-345e-4f28-a21c-c90af4316397) |
| compound interest | [100%](https://www.pangram.com/history/1f6b7d67-6e80-4b68-a7fe-83e6e1c68fc0) | [100%](https://www.pangram.com/history/128560da-6971-4624-a1e9-f4018e25ba0f) |
| puppy biting | [100%](https://www.pangram.com/history/f621aabd-0a80-4b58-a04c-e222246020bd) | [41%](https://www.pangram.com/history/8c2fdb93-0d96-41b9-835b-1e82bb136c97) |
| second language as an adult | [100%](https://www.pangram.com/history/e3cd1a7f-d2da-4648-8444-a865f049703a) | [0%](https://www.pangram.com/history/51fb48b7-cdd5-4d63-ab1c-57eef3d5b556) |
| three days in Istanbul | [34%](https://www.pangram.com/history/3059501f-d29a-423b-800d-6343a513fce9) | [0%](https://www.pangram.com/history/17ca6a54-374c-4a09-a8a6-eae14b80a8ba) |
| food waste in small restaurants | [36%](https://www.pangram.com/history/5da27271-9002-4cf2-a251-a33dc38f32b0) | [0%](https://www.pangram.com/history/9072bab3-6568-4877-aa60-b240168fe667) |
| AI tools and teachers | [47%](https://www.pangram.com/history/85ed5f42-6ef2-41b7-93fe-be1c63e0d60d) | [100%](https://www.pangram.com/history/b02c516d-d4e0-428b-8987-450e329fee2b) |
| **mean, fully Human** | 64%, 5 of 12 | 38%, 3 of 12 |

And one text each, at random, for twelve of the old drafts that have always been hard: none fully Human, mean 14% (presentation aids [0%](https://www.pangram.com/history/6ee3c417-2f7f-4c85-a1ee-31fbee1aa3fd); home office [0%](https://www.pangram.com/history/336e2816-4ec6-46af-8950-f85ccd75cbf0); shoes [91%](https://www.pangram.com/history/6200ee9b-9b0a-46cc-9424-1feb705f6cb5); storefronts [0%](https://www.pangram.com/history/696cf11c-5e8d-465a-948a-21bf270326c9); four-day week [0%](https://www.pangram.com/history/c0c80d64-7424-4c61-8858-285cec411ef6); clothes rental [0%](https://www.pangram.com/history/d26eb8c7-760a-4223-ae92-08b4d2c0b4c7); recurring tasks [0%](https://www.pangram.com/history/a972715a-9f29-4ff2-b4fc-dc143674b371); emergency fund [0%](https://www.pangram.com/history/ddccd592-cf4d-4d36-8018-05cfea540e47); electricity [24%](https://www.pangram.com/history/906c21a9-02f9-4bf7-b1a1-c6073f7ef23e); headphones [19%](https://www.pangram.com/history/9fcc2f15-a8b3-47d7-9120-ffae61a19320); Porto [0%](https://www.pangram.com/history/3b45b031-f828-4fde-bfa1-5f2dfcf83807); meetings [28%](https://www.pangram.com/history/f904da05-a1b6-4d01-a74a-51ed11d93062)).

**What it says**
- Over the twelve fresh drafts the first texts give 5 fully Human, mean 64%; the old writer had 4 and 53% (01:40). The 5 of 9 of 06:00 looked better than it was.
- Chosen by clarity alone: 3 of 12, mean 38%. At random on hard drafts: 0 of 12. So most of the passing still comes from choosing, not from writing.
- What stays: the texts are clearly better (half the senseless sentences, fewer wrong statements) and pass no less often for it.

**A second correction, of 06:00.** We wrote that our old detector doesn't know the new writer's texts. With 40 readings it does: a text that passes has the better mark in 77% of the comparisons with one that doesn't (order 0.59; marks above -1: 5 of 8 fully Human, below -3: 3 of 24). It was wrong about three of the 24 it marked lowest, and one of these three was the text we had judged it by.

**Rows of bare items again.** Of all the simple counts, "a, b and c" goes most clearly with failing: order -0.55 over all 40, -0.59 within the fresh ones. Clearer texts by Claude Haiku's rating read Human a little less often (-0.31).

**Next** stays as planned and is running (`job18/`): a detector taught with this writer's own texts, 64 tries a draft instead of 16, the best judged and repaired. The 40 readings are the new detector's exam. The start was held up for a quarter of an hour because the writer's file (740 MB) went up slowly from the laptop.

## 08:50 UTC, 28 Dec: choosing among 64 tries gives clearly better texts for all 40 drafts. Whether they pass is open, because Pangram signed us out

**Pangram.** At 08:28 the account in Claude's browser was signed out, with a "Verify you are human" box on the page. Nothing was read since 06:32. The texts are ready: [`checks77.json`](checks77.json) (the 12 fresh drafts) and [`checks78.json`](checks78.json) (the 28 old ones), about 355 credits together.

**The new detector's exam** (taught with this writer's own texts; the 40 texts of 06:32, none of which it had seen):

| what puts the texts in order | order with Pangram | apart (fully Human against the rest) |
|---|---|---|
| new detector | 0.54 | 0.75 |
| old detector | 0.59 | 0.77 |
| few rows of bare items | 0.55 | 0.77 |
| all three together | **0.68** | **0.82** |

So the new detector alone is no better than the old one. Together with the count of rows they know more than each alone. This mixture was put together on the same 40 texts, so the real figure will be somewhat lower; the texts waiting now are its first honest test.

**Choosing.** For each draft the best eight (fresh) or five (old) of 64 tries and their repaired versions, by that mixture, went to Claude Haiku on the plan as a careful reader; the choice weighs both. Texts that say a sentence twice are out, and a made-up life of the writer's own counts as heavily as a made-up fact.

| per article | clear (of 10) | senseless | wrong | invented | left out |
|---|---|---|---|---|---|
| bigger writer, at random (04:15) | 6.4 | 1.4 | 1.1 | 3.1 | |
| chosen, 12 fresh drafts | **7.2** | 0.8 | 0.9 | 2.0 | 2.0 |
| chosen, 28 old drafts | **7.4** | 0.5 | 0.3 | 1.2 | 2.0 |

Read by eye: the sleep and the puppy texts could go out after small edits. The job interview text has one sentence of over a hundred words and points to a resource that doesn't exist. The first choice for "AI tools and teachers" invented a teacher's diary and used a whole paragraph twice; it was exchanged. Weakest: the tea text (nine invented details).

**Taking the rows out of finished texts** (`job18/unrow21.py`, gpt-oss-120b on 28 texts that had failed): a third of the rows went, and neither detector liked them better (mean change 0.0 and -0.3). The edits also cost facts ("cellphones, tablets, and laptops" became "cellphones"). Not on Pangram yet and not promising; the rows have to be avoided while writing.

**Second look at the training notes** (`fill19.py`, all 5,673 articles): 0.6 notes put in and 0.4 taken out per article. That is little, so the notes are now about as good as this method makes them, and a new training on them alone isn't worth its price.

**Running now, on the same machine:** the writer learns from its own better tries (`job21/`). It writes 640 articles it has never met ten times each; both detectors, the rows and the open model as careful reader say which of two tries is better; then one round of preference learning. On 26 Dec such rounds took the small writer from 14 to 26 of 61 passages, but with a forum voice. So this time a try only counts as the better one if it is clear, true to the notes, free of chat words and exclamation marks, and doesn't invent a life of its own. No Pangram reading goes in. Then come 32 tries for each of the 40 drafts by the taught writer.

## 11:40 UTC, 28 Dec: the learning round took the rows and half of the inventions away, and made the texts too long. Pangram is still signed out, so whether they pass is open

**What was done** (`job21/`). The bigger writer wrote 640 articles it had never met ten times each (6,400 texts). Both our detectors and the count of rows put the ten in order; gpt-oss-120b read 4,476 of them against the notes. That gave 944 pairs of a better and a worse try: 776 where the better one reads more like a person's points at equal clearness (8.4 and 8.5 of 10), 168 where it is the clearer and truer one. One round of preference learning on them, 37 minutes. On 48 pairs it had not learned from, it now prefers the better try in 88%. No Pangram reading went in.

**The same forty drafts before and after, 16 tries for each of two settings, nothing chosen:**

| | before | after | after, asked for 0.6 of the length |
|---|---|---|---|
| rows of bare items per 100 words | 1.21 | **0.41** | 0.49 |
| both own detectors like it | 2% | 11% | 8% |
| length against the draft | x1.18 | **x1.87** | x1.51 |
| finished within the limit | 96% | 86% | 91% |
| chat words and exclamation marks per 100 words | 0.06 | 0.05 | 0.05 |
| the word "I" and its kin per 100 words | 0.15 | 0.09 | 0.07 |

The detectors' liking is only a hint, since the writer was taught to please them.

**Claude Haiku as careful reader**, 48 texts of each kind, side by side in the same call, at random (`rate22.py`):

| per article | clear (of 10) | senseless | wrong | invented | left out | could go without loss | words |
|---|---|---|---|---|---|---|---|
| before | 6.6 | 1.1 | 1.0 | 2.3 | 2.8 | 4.7 | 924 |
| after | 5.8 | 1.1 | 1.2 | 1.5 | 3.1 | 7.4 | 1,374 |
| after, asked for 0.6 of the length | 6.4 | 0.8 | 1.0 | **1.2** | 3.2 | 5.7 | 1,173 |

**What it says**
- The writer now says what a thing is good for instead of naming it in a row. That is what Joel described at 07:07 on 27 Dec, and it learned it without being told.
- The forum voice of 26 Dec did not come back.
- It invents about half as much.
- The price is length. The better tries were only 7% longer than the worse ones (x1.05 and x0.98 of the length asked for), and the round made far more of that than it was worth. Asking for less helps only partly. Longer means more sentences that could go, and that is what makes the clearness drop.

**The remedy is ready and not run yet** (`job21/pairs22.py`): the same tries paired again so that the better one keeps to the length asked for and is the shorter one in every second pair at least. 774 pairs, better one x0.99, worse one x1.01, longer in 44%. It costs about $2 to run. It waits for Pangram: if the taught writer doesn't pass more often than before, the money is better spent elsewhere.

**Waiting for Pangram:** [`checks77.json`](checks77.json) and [`checks78.json`](checks78.json) (the best of 64 tries before the round, 40 drafts, 355 credits) and [`checks79.json`](checks79.json) (the taught writer alone, at random: the 12 fresh drafts and the same twelve hard old ones as at 06:32, 255 credits). To be compared with 5 and 3 of 12 for the fresh and 0 of 12 for the hard ones.

**Machine:** given back at 11:34, $7.96 for all of run 18 (detector, 2,560 tries, repairs, second look at the notes, learning round). The adapters `n21`, `n21-half` and `w16` are home and proved whole. No machine is rented now.

## 13:00 UTC, 28 Dec: Pangram's answer on 64 texts. Our own detectors don't lead to passes, neither when choosing among 64 tries nor when the writer learns from them. What decides is the draft

Joel signed in again at 12:09. 64 texts, 640 credits.

| fresh draft | best of 64 tries, before the learning round | the taught writer alone, at random |
|---|---|---|
| balcony vegetable garden | [0%](https://www.pangram.com/history/5e90ae3b-050f-4491-ad9c-eb72528f5efa) | [0%](https://www.pangram.com/history/6510eb30-787d-423c-b843-ccb5039d87e7) |
| sleep for students | [12%](https://www.pangram.com/history/b6983bcc-f189-4621-b6b5-64bea83173e8) | [13%](https://www.pangram.com/history/d8ea381f-74d5-497e-af98-c7e200fbb871) |
| onboarding remote employees | [0%](https://www.pangram.com/history/4b13a172-269a-44c0-a631-bc48265095b9) | [36%](https://www.pangram.com/history/6f43d0b6-cb5b-42f8-9cd2-a01e71c4fe8d) |
| electric car for a family | [12%](https://www.pangram.com/history/cfc80347-ae58-4e1d-8a52-132a30717c31) | [0%](https://www.pangram.com/history/8e769ac5-63c0-49f1-93ed-7092f1e2bdfc) |
| job interview | [96%](https://www.pangram.com/history/3ecbaa4a-9b1b-47b0-8b9d-d2fd3df1a5e1) | [0%](https://www.pangram.com/history/a5eb239d-c305-4d6c-b883-1ad9f7084390) |
| how tea became British | [100%](https://www.pangram.com/history/e6d3f6db-3976-47d2-a559-94c320d2668c) | [100%](https://www.pangram.com/history/23c64bf4-a47b-4f6c-b4f0-e0b19e610c01) |
| compound interest | [100%](https://www.pangram.com/history/343e21e3-88ca-4748-a31f-732b8589e96d) | [100%](https://www.pangram.com/history/ab642824-599f-46f3-9b48-a3ed2d9e4a0b) |
| puppy biting | [74%](https://www.pangram.com/history/9d620770-dab4-4e50-845b-42f6b805d101) | [18%](https://www.pangram.com/history/270e95a0-113a-4198-b978-59d70e879e68) |
| second language as an adult | [54%](https://www.pangram.com/history/42a3c62e-d817-4769-b07c-f45188b21df2) | [100%](https://www.pangram.com/history/ab6c50dd-3c33-4935-933d-3415c763a99f) |
| three days in Istanbul | [16%](https://www.pangram.com/history/7939c0c9-ffa7-4bd4-b00e-01c75438867d) | [0%](https://www.pangram.com/history/afef7204-b245-45df-b4e8-ed4ea34cbda2) |
| food waste in small restaurants | [0%](https://www.pangram.com/history/6dda8b02-849f-4ab4-a8fc-007f41dda8f3) | [37%](https://www.pangram.com/history/aa765dd8-c09f-44e8-82c1-25df858f5e54) |
| AI tools and teachers | [68%](https://www.pangram.com/history/5d1d6f34-fc3d-4528-ab9d-e65b6c783d93) | [0%](https://www.pangram.com/history/53cf1a03-4863-49b2-bcaa-6bafcffb8e18) |
| **together** | mean 44%, fully Human 2 of 12 | mean 34%, fully Human 3 of 12 |

| old draft that has always been hard | best of 64 | the taught writer alone |
|---|---|---|
| presentation aids | [0%](https://www.pangram.com/history/2875d783-2a8c-4d5a-b12c-5771043425f8) | [0%](https://www.pangram.com/history/32d467bd-772d-4dec-ba43-fd8ea880f6d8) |
| home office | [100%](https://www.pangram.com/history/71a99b06-259a-4c1b-b75c-8cfc600e1b6e) | [47%](https://www.pangram.com/history/455fa735-2d49-466d-a8e6-38cf0cacd7e7) |
| choosing shoes | [0%](https://www.pangram.com/history/2232c91d-6220-4386-be31-688886ee2d75) | [0%](https://www.pangram.com/history/58fb1156-7b73-4393-aa50-85ba1af7b4ac) |
| storefronts for walkers | [53%](https://www.pangram.com/history/7fbb074b-e5a0-4ece-b745-b83ed0b0781d) | [0%](https://www.pangram.com/history/edeaeb90-6ec5-4c6a-b591-840f2941a0c9) |
| four-day week | [0%](https://www.pangram.com/history/d940808f-64c2-4b0f-ac5b-39298763f6d2) | [0%](https://www.pangram.com/history/262fa5ea-ae75-4e0d-87b7-7e2d8c3d2ba9) |
| clothes rental | [0%](https://www.pangram.com/history/64a42705-7b46-4a81-9d67-3331220d9f86) | [0%](https://www.pangram.com/history/d3815979-a10a-4458-9496-cefbf33d10b9) |
| recurring tasks | [47%](https://www.pangram.com/history/8543d0c0-a8b3-4fad-b9fb-550f5148e03b) | [0%](https://www.pangram.com/history/fce974dd-12c9-44de-b0ca-b2acb603c7ae) |
| emergency fund | [44%](https://www.pangram.com/history/ae5abbf8-fa00-43a3-8dd6-f4d7bf371369) | [18%](https://www.pangram.com/history/8ff5b9ac-59c9-40c5-8c67-10cd0d2854de) |
| saving electricity | [0%](https://www.pangram.com/history/98cf8235-105c-4a65-b1b8-2a5eb22e195e) | [45%](https://www.pangram.com/history/244f5894-4725-4a03-a7df-7c2a0f1476a5) |
| headphones | [63%](https://www.pangram.com/history/f2ee3e2a-32ba-44fe-9466-ea22aae03483) | [0%](https://www.pangram.com/history/6dea6c30-803e-4517-b38c-59b2988e4f2f) |
| Porto | [49%](https://www.pangram.com/history/38f4e7dc-3e09-4f0f-9c38-7bbd4590525b) | [0%](https://www.pangram.com/history/aeffdee1-a485-4340-a004-f7260b31e317) |
| meetings | [0%](https://www.pangram.com/history/96bea541-710e-4e85-868a-70f81b4b7629) | [0%](https://www.pangram.com/history/670fecba-50de-4816-8a7e-5da845de7cbb) |
| **together** | mean 30%, fully Human 1 of 12 | mean 9%, fully Human 0 of 12 |

The other old drafts, best of 64: reusing hackathon apps [100%](https://www.pangram.com/history/5189daaa-2652-43e3-a377-8da6ea132dff); photo policies at events [100%](https://www.pangram.com/history/d0653104-cc2d-4958-a465-9dc3df84825b); faith and the state [0%](https://www.pangram.com/history/dd17dd2b-9b73-4bf4-9bb6-9351918ed371); cloud computing for firms [15%](https://www.pangram.com/history/81a1f7ef-a6bf-4965-89bf-71fdb09e429a); cost-benefit studies [100%](https://www.pangram.com/history/3b21d740-bbe6-4e0b-b1f0-9ece1fb661c0); changing careers [35%](https://www.pangram.com/history/abfd181e-45e9-42c5-aa4a-075ebd78f044); secrecy of source code [0%](https://www.pangram.com/history/57fd64c8-d3f1-450b-8598-fe9d5c5bfbb5); government debt [70%](https://www.pangram.com/history/5e9a8c95-9b17-4873-bc47-5eaaf7c01768); CDN [100%](https://www.pangram.com/history/7a3744e4-54df-42e1-85c0-2ed16ce447ec); B018 [57%](https://www.pangram.com/history/bbf4ae8c-ff1e-430e-b4f1-8873e5d64895); B019 [100%](https://www.pangram.com/history/7f1e6cca-96df-416e-afe2-2eb302764ae1); B020 [0%](https://www.pangram.com/history/5d099171-a33f-458a-b8e8-0eee78a3ab2c); B027 [72%](https://www.pangram.com/history/15ccd7fb-a3e2-4ccc-8fb9-6cef2ea89bb3); B031 [45%](https://www.pangram.com/history/0204d209-8243-4485-a645-87626f37b3c0); B042 [52%](https://www.pangram.com/history/08c8cc09-21f6-4875-a67a-884f225d7845); B045 [0%](https://www.pangram.com/history/dc11a7bb-8db1-40b2-afec-def28c9fa48b). All 28 old ones: mean 43%, fully Human 6 of 28.

**What it says**
- **Choosing among 64 tries by our own detectors and the count of rows: no gain on the fresh drafts** (2 of 12, mean 44%; at random or by clarity 3 of 12, 38%; the first texts 5 of 12, 64%). On the old drafts it helps a little (the twelve hard ones 1 of 12, mean 30%, against 0 of 12, 14% at random). The home office draft has its first fully Human version without Joel's hand.
- **The learning round doesn't make the writer pass more often**: 3 of 12 and 0 of 12, mean 34% and 9%. It learned to please our detectors, not Pangram. Second round (`pairs22.py`) called off.
- **Why** (`read79.py`, all 104 readings of the bigger writer): between drafts our detectors do go with Pangram a little (0.32 and 0.26). **Within one draft they know nothing** (0.09 and 0.13; rows 0.04, length 0.00, figures 0.12). The 0.77 and 0.82 of this morning came from telling drafts apart, not tries. More than half of all differences (56%) lie between the drafts: compound interest 5 of 5 fully Human, tea 4 of 5; sleep, Istanbul, food waste, presentation aids, the four-day week and Porto never.
- So more tries, a better detector of this kind or more rounds are not the way. This agrees with 27 Dec, 04:20 and 05:20: a person's points passed in 37 of 39 texts, a model's in 3 of 32, with the same writer.

**What is being tried now** (`job24/`, `prep24.py`). A model's draft gets some points out of a person's article on the same subject, put in where they belong; everything in the draft stays. On the twelve subjects of 27 Dec, where both exist: (1) the draft's points alone, (2) with a quarter more from the person, (3) with all of the person's points that fit (about 45% more), (4) the same, and as many commonplaces of the draft cut, (5) with as many striking points a model thinks up, (6) the person's points alone. If (3) or (4) passes and (5) doesn't, the product can look up what people have written on a subject and work it in, each addition with its source in the change log. That would be Joel's "rarer references" with a setting for how many.

## 14:35 UTC, 28 Dec: points out of articles by people do carry an AI draft (47% to 80% Human on average), points a model thinks up don't. But the texts get muddled, and long drafts still fail

253 readings, about 2,040 credits; 47 are left. The writer is the bigger one (n16) throughout; one finished try at random for each reading, nothing chosen.

**1. Twelve AI drafts, everything in the draft stays** (`job24/`, `prep24.py`)

| subject | the draft's points alone | as many extra points by a model | a quarter more, from a person | all that fit, from a person (45% more) | the same, a few commonplaces cut |
|---|---|---|---|---|---|
| presentation aids | [0%](https://www.pangram.com/history/fd86958f-5c51-403a-8c75-7a183bd3abb9) | [0%](https://www.pangram.com/history/5e3c5fc4-dd06-499e-867e-ef1ab12206e5) | [0%](https://www.pangram.com/history/b0391d16-e95b-4b2e-8cb3-d79ef7d9d5b3) | [0%](https://www.pangram.com/history/1f5639c5-4475-4e18-85a3-aa2508629306) | [0%](https://www.pangram.com/history/3d6639a7-a10c-4ed2-80f6-a8b5d1cba7f7) |
| reusing hackathon apps | [100%](https://www.pangram.com/history/95de21fd-0574-40b3-8ed5-ef118d07d5c2) | [96%](https://www.pangram.com/history/2bea46df-9677-457c-bd52-f78f340141cc) | [100%](https://www.pangram.com/history/4f71a175-8029-4d9a-a4d9-a4ca5bccaec4) | [100%](https://www.pangram.com/history/e5741351-2a1d-4a9e-a3d8-76965b29c56b) | [96%](https://www.pangram.com/history/5cd0e27c-5650-4f92-a1db-8137144fe1d2) |
| photo policies at events | [100%](https://www.pangram.com/history/0c969616-3a9f-4801-b7fa-728d762bf5ee) | [9%](https://www.pangram.com/history/65553251-52c8-45ac-a3f2-4561451c4ce4) | [100%](https://www.pangram.com/history/0b3aca6c-90e2-4bd2-a0a7-2b545a7919ff) | [100%](https://www.pangram.com/history/758d702b-791a-4041-9d4f-894d0ef98482) | [100%](https://www.pangram.com/history/db162efd-ea2f-46bf-8e54-8a9046cdd331) |
| faith and the state | [44%](https://www.pangram.com/history/62dec489-78c9-4149-ac03-e43d70729328) | [16%](https://www.pangram.com/history/eada665e-8101-4ad7-960b-7cdf543af37a) | [62%](https://www.pangram.com/history/b3d6f50e-4fc6-4e89-a17f-917574b76ba8) | [80%](https://www.pangram.com/history/d9022cb1-d90f-414f-b2aa-75355380ad86) | [100%](https://www.pangram.com/history/ab8d10f7-eac3-4685-b810-51a66b5ad0bf) |
| home office | [38%](https://www.pangram.com/history/df6e97c6-f3ee-46c7-8f1e-600f66cd201e) | [42%](https://www.pangram.com/history/48bbac5a-3c2e-47d7-95c6-e3b26d2d6c46) | [27%](https://www.pangram.com/history/180951f9-3913-478a-8669-fdeff7b8daf3) | [69%](https://www.pangram.com/history/0c1f7a77-5ca8-4497-9eb6-6184672eac49) | [77%](https://www.pangram.com/history/4332ebea-9f87-4d4b-b31e-30d194877c4a) |
| cloud computing for firms | [0%](https://www.pangram.com/history/5d3274a9-79da-4f08-a675-00fed339340c) | [95%](https://www.pangram.com/history/7cc40963-eb79-423b-9082-4f520e29dcb5) | [0%](https://www.pangram.com/history/4bd5946e-ba38-4bc8-94c4-b27da52b4cd7) | [0%](https://www.pangram.com/history/86d8653d-9ce7-4b42-af36-89d2d66f1486) | [94%](https://www.pangram.com/history/f7391f0f-921b-43f2-b253-4dea18cb9bf4) |
| cost-benefit studies | [100%](https://www.pangram.com/history/32395fd4-94d7-497b-9085-a90afc37305a) | [53%](https://www.pangram.com/history/d5a6daca-ac19-476a-8644-05d101363e85) | [100%](https://www.pangram.com/history/1ac66a72-6f26-40ab-b676-512d14eb8e20) | [100%](https://www.pangram.com/history/1665827f-7292-4159-8ec8-ec5ba208200d) | [100%](https://www.pangram.com/history/49bd9fad-7b7c-4b6a-805e-0559ee60ecdb) |
| choosing shoes | [0%](https://www.pangram.com/history/4eccfd9d-a0fd-466a-b2e5-20dafe9a336d) | [0%](https://www.pangram.com/history/57c33779-0968-43a9-a1ee-825573a8d872) | [88%](https://www.pangram.com/history/b35e6083-b04f-4b56-908d-173f9d814f2d) | [100%](https://www.pangram.com/history/e3092c90-9fb9-4e1f-a56a-c7fa131689cf) | [0%](https://www.pangram.com/history/cf89f0a1-aed8-4929-9845-f28e21cf317b) |
| storefronts for walkers | [0%](https://www.pangram.com/history/b9b0a76e-04e9-4eed-b4b7-6cfa258005b3) | [0%](https://www.pangram.com/history/afaac363-4366-493b-92a4-9cf31bdb2091) | [0%](https://www.pangram.com/history/c5f204bf-ab82-4c86-8ca9-4c238cce6bbf) | [20%](https://www.pangram.com/history/218a5f11-3523-48e8-84a5-7c4a3c109699) | [30%](https://www.pangram.com/history/acab7a25-8856-4bfd-af07-68f7187ed889) |
| changing careers | [100%](https://www.pangram.com/history/1f4fabaf-02d0-4f82-9682-2a153ae9e033) | [100%](https://www.pangram.com/history/2063d793-53be-437f-8686-998350ec9b1b) | [8%](https://www.pangram.com/history/1dbcd07e-6c85-4bfb-9ab6-847f2f8534f3) | [49%](https://www.pangram.com/history/882e9798-0113-4e5c-8369-fd463b197dcb) | [59%](https://www.pangram.com/history/b1bbc74a-7049-40e3-884f-b7472f7cda98) |
| secrecy of source code | [0%](https://www.pangram.com/history/54c1f58c-839c-4270-9a9a-141770e971df) | [16%](https://www.pangram.com/history/418b8839-f125-4b6f-ad94-ba04dc97f8a6) | [0%](https://www.pangram.com/history/70092c84-d288-491c-8ad9-879db147e9bc) | [77%](https://www.pangram.com/history/81d1a13d-6540-4b7b-8ad0-5f32d6eac469) | [44%](https://www.pangram.com/history/4474038a-afb6-4ad5-ae38-38719d643d31) |
| government debt | [80%](https://www.pangram.com/history/ade121f5-fa12-4015-b519-35c9975d510b) | [100%](https://www.pangram.com/history/0e3181d2-556c-4db3-9ac7-a6c0897124ba) | [100%](https://www.pangram.com/history/a9c5da68-1a94-4b3b-95ab-bd1611744f23) | [95%](https://www.pangram.com/history/522feead-4157-410d-af33-ec5a5b623d0a) | [100%](https://www.pangram.com/history/011c35b2-5308-4596-bb58-2fabf202b40c) |
| **mean, fully Human** | 47%, 4 of 12 | 44%, 2 of 12 | 49%, 4 of 12 | 66%, 4 of 12 | 67%, 4 of 12 |

**2. The same with a freer editor** (`prep26.py`): Claude Sonnet cuts 30 to 50% of the draft's points, those a reader knows or that repeat others, each with its reason; figures, conditions, warnings and recommendations stay.

| subject | cut only | cut, writer adds reasons and asides | cut, with the person's points | both |
|---|---|---|---|---|
| presentation aids | [0%](https://www.pangram.com/history/e9314943-8387-4cc2-9734-008fce4c8304) | [0%](https://www.pangram.com/history/816f89ce-65f1-4212-89b5-f22ed7dcd0c3) | [100%](https://www.pangram.com/history/1a57a28a-4804-49e5-ab81-5b320b28e1e4) | [0%](https://www.pangram.com/history/32c86f95-ce86-4b53-921a-81a8ff98aef2) |
| reusing hackathon apps | [100%](https://www.pangram.com/history/561c93b6-ee18-41fa-8bf6-6f15373eaa98) | [100%](https://www.pangram.com/history/15ccb5e3-856b-42c3-b32d-ae39bf6e2a6e) | [88%](https://www.pangram.com/history/7c832b1a-f2b6-459e-9134-3cbb1b52dfa2) | [100%](https://www.pangram.com/history/938f7e98-5bea-4185-9b8c-6347a9261373) |
| photo policies at events | [100%](https://www.pangram.com/history/ae722132-df0d-4792-a191-6278c75b67e9) | [100%](https://www.pangram.com/history/73660283-756b-45c1-ab6f-cd88743f502e) | [100%](https://www.pangram.com/history/9d3ee29c-2e31-4e2d-b829-35282fb10893) | [63%](https://www.pangram.com/history/314d50a3-429b-45e3-a9fe-86c5309a006f) |
| faith and the state | [0%](https://www.pangram.com/history/86947024-d16f-4437-8d4c-6869bd7e464e) | [54%](https://www.pangram.com/history/517de770-3ecb-416c-ab72-088ed083004e) | [44%](https://www.pangram.com/history/b0d092a3-3b48-49a3-836c-ecab8f199d2d) | [100%](https://www.pangram.com/history/393350ad-21ac-4de8-a472-85e6b01f7d38) |
| home office | [100%](https://www.pangram.com/history/24db487e-f524-46d2-8c01-77b8154ac0f9) | [100%](https://www.pangram.com/history/5c58053f-93ba-448f-8d51-079672346183) | [39%](https://www.pangram.com/history/f7a5b37f-dc7f-46ba-8bb0-93ef51c4e80e) | [58%](https://www.pangram.com/history/872909f4-f646-43fa-8310-9248d99a60c9) |
| cloud computing for firms | [55%](https://www.pangram.com/history/fc46abf8-a7be-43d1-863e-1534eb490cc0) | [0%](https://www.pangram.com/history/00f12b6d-068d-43a4-b4f0-61b943e5895f) | [100%](https://www.pangram.com/history/fad4856a-b7cf-4252-9385-420df2921fa4) | [82%](https://www.pangram.com/history/74904f6f-ec24-4f9d-99a4-713e98da72eb) |
| cost-benefit studies | no result came back | [100%](https://www.pangram.com/history/d8d62f73-0345-49e7-9012-bda021e1351e) | [100%](https://www.pangram.com/history/59d73181-1508-49ac-9992-b30d334ff2c7) | [100%](https://www.pangram.com/history/31adf7d4-95f9-4de6-85dd-c9d8155df509) |
| choosing shoes | [0%](https://www.pangram.com/history/bf19a7e0-e379-4770-b977-54b54524d223) | [0%](https://www.pangram.com/history/bd9ca118-8344-4d29-87ae-c5052d56c091) | [71%](https://www.pangram.com/history/6cc65c88-a347-4c24-b136-c3b4621d19e6) | [90%](https://www.pangram.com/history/45ed24d8-f2ad-4bee-99bc-d012644978a4) |
| storefronts for walkers | [0%](https://www.pangram.com/history/7cb86e4a-f797-405a-b25f-e7f608ff6245) | [0%](https://www.pangram.com/history/1be23b08-b775-4361-b085-1687f3be5adb) | [15%](https://www.pangram.com/history/c0cf9341-a055-4887-b63b-1657f47bbdf4) | [66%](https://www.pangram.com/history/506f201d-4680-4362-96b1-06bd36314ede) |
| changing careers | [100%](https://www.pangram.com/history/0618551b-23be-460c-95b1-130ddf4eaaf4) | [100%](https://www.pangram.com/history/3d692e8a-132b-4a9e-b54a-ca96a96b5824) | [35%](https://www.pangram.com/history/79b3c7ab-34a1-4114-8a87-62658a66f184) | [100%](https://www.pangram.com/history/371cb04e-52b8-4596-8108-368116c85cb0) |
| secrecy of source code | [58%](https://www.pangram.com/history/65712193-41fe-4b78-ae5e-9a527e1b8729) | [100%](https://www.pangram.com/history/b7d02bd8-027c-40f6-93a6-204231eec71d) | [55%](https://www.pangram.com/history/3c7e7715-586f-4589-b923-907c87263f39) | [100%](https://www.pangram.com/history/d86bdd7e-1153-44d2-83c6-c6c4b7bb4fac) |
| government debt | [100%](https://www.pangram.com/history/c63a8918-8aa6-4785-a271-46b6b03092f0) | [100%](https://www.pangram.com/history/dbfa628f-4d1d-4fc6-ab6c-79578014190a) | [100%](https://www.pangram.com/history/c2baa56e-d63d-4d02-af13-95cee7672816) | [100%](https://www.pangram.com/history/56a22af4-343f-42be-84d3-ff26a9be492a) |
| **mean, fully Human** | 56%, 5 of 11 | 63%, 7 of 12 | 71%, 5 of 12 | 80%, 6 of 12 |

**3. The six fresh drafts that hardly ever passed** (1,300 words by gpt-oss-120b). The person's points come from one article each that a web search found (`web24.json`, with address and date: 2014 to 2021; the Istanbul one of 2018 was updated in 2024, two pages show no date).

| subject | the draft's points alone (free word choice) | cut only | cut, writer adds reasons | with the person's points | a few cut | freer cut, person's points | both |
|---|---|---|---|---|---|---|---|
| balcony vegetable garden | [0%](https://www.pangram.com/history/23076ad9-d9e3-4531-9c01-36407b9e9a45) | [0%](https://www.pangram.com/history/79201c9f-d333-48f0-a50a-a05df56346d9) | [43%](https://www.pangram.com/history/63cce388-393a-4778-9d08-48bb1e96ee19) | [35%](https://www.pangram.com/history/38750729-6d57-4eed-8407-d6bb265fa993) | [31%](https://www.pangram.com/history/f48a722f-da22-4cd7-8ff3-b3f1a4023044) | [29%](https://www.pangram.com/history/fac36ced-3f4b-4079-9e14-b8eaeca33a78) | [33%](https://www.pangram.com/history/bbb46de8-efd1-48cc-b03f-15d3cb01f185) |
| sleep for students | [0%](https://www.pangram.com/history/54def201-58e1-49b5-bb2f-f5249f6fbc74) | [0%](https://www.pangram.com/history/2463a779-e68d-42e6-8913-e882c6875996) | [0%](https://www.pangram.com/history/f1fc066a-8704-4e46-bbfb-fef4b5e1d57f) | [67%](https://www.pangram.com/history/a83543b4-eb04-4d38-b0ce-fd31c140686a) | [67%](https://www.pangram.com/history/a63ec02d-5f38-498b-bd60-bcffe4de87af) | [48%](https://www.pangram.com/history/18a2d530-99d8-4f9f-9b53-c7043ea24c56) | [77%](https://www.pangram.com/history/d90ebd84-dfa1-41c4-8572-8b95434289f0) |
| onboarding remote employees | [21%](https://www.pangram.com/history/a8ced818-6bfe-4d68-9c87-ad1c40d6fad0) | [0%](https://www.pangram.com/history/5d465197-ed24-4cdf-b371-eddd01edf365) | [17%](https://www.pangram.com/history/9a1864be-76e7-4876-8922-aa21b7607ca6) | [0%](https://www.pangram.com/history/e60bde0c-edbd-4386-942e-8123929f5e47) | [16%](https://www.pangram.com/history/e6f3e59b-b487-4033-9264-107bf788a9fc) | [62%](https://www.pangram.com/history/1472f56b-e6a8-4db0-9685-915e19cf9227) | [8%](https://www.pangram.com/history/8e08cea6-0e71-4f5a-a714-9471b3abef2a) |
| electric car for a family | [0%](https://www.pangram.com/history/6ed8076b-5bff-4acd-9e28-ece7bc7cb79b) | [0%](https://www.pangram.com/history/39325a7a-3444-408a-be88-c493f9a309de) | [32%](https://www.pangram.com/history/e49d8e36-2fb6-4b90-9543-f543f9c6f21c) | [4%](https://www.pangram.com/history/642fd017-2ee6-4cf1-9014-3f6946956c42) | [19%](https://www.pangram.com/history/61e6f9fc-1f26-4b4c-bf24-3d6cd2388526) | [0%](https://www.pangram.com/history/2705f2c7-cbbc-401d-98d0-9340efde2ff9) | [37%](https://www.pangram.com/history/db0cc8dc-e9f9-4409-ad94-9a15f830eb44) |
| three days in Istanbul | [0%](https://www.pangram.com/history/7488de5b-dc34-4dc8-bc83-e728c9396120) | [0%](https://www.pangram.com/history/774df04b-bc40-42ae-8dd4-7bc82aa81378) | [0%](https://www.pangram.com/history/33249d6f-e405-46d7-90bf-4fd300427f53) | [30%](https://www.pangram.com/history/2b9d2a98-2dc3-4376-9fb2-b4f2b6e5c3cb) | [0%](https://www.pangram.com/history/29ad1ecb-45e4-4647-b9ce-54b68b32af7c) | [28%](https://www.pangram.com/history/d5cdb936-1325-4a6e-a147-bf280defb855) | [20%](https://www.pangram.com/history/436cc22f-1d06-4691-b3ce-048841fa5c70) |
| food waste in small restaurants | [0%](https://www.pangram.com/history/54a93428-42f2-41e9-a8ea-5d024b3739ec) | [75%](https://www.pangram.com/history/29f79b8c-fce8-4f7a-86f9-bbd22d485a55) | [80%](https://www.pangram.com/history/e5c806cf-cf60-40a0-a33c-7f2a39996708) | [0%](https://www.pangram.com/history/2ca20ae9-a29d-41fd-a330-db598ff650b7) | [12%](https://www.pangram.com/history/0dbf976e-5080-40d3-a08a-f6224e3d2de2) | [100%](https://www.pangram.com/history/75df3339-32ab-4861-adaf-08131454d130) | [74%](https://www.pangram.com/history/7aaf41d1-343d-44e4-9a03-da58d244022d) |
| **mean, fully Human** | 4%, 0 of 6 | 12%, 0 of 6 | 29%, 0 of 6 | 23%, 0 of 6 | 24%, 0 of 6 | 44%, 1 of 6 | 42%, 0 of 6 |

All readings of the draft's points alone with free word choice, the other six fresh drafts: job interview [0%](https://www.pangram.com/history/f9349024-8ad7-436a-9487-e80942b07b5b); how tea became British [22%](https://www.pangram.com/history/5c2eb65a-5a51-4910-8639-5c9cfb8f5958); compound interest [100%](https://www.pangram.com/history/bdd0a25f-38fd-45b9-8ba6-201e77c8f537); puppy biting [49%](https://www.pangram.com/history/f1700330-b4e9-4007-a8c7-84d43d57d978); second language as an adult [45%](https://www.pangram.com/history/04e87028-0cec-4680-bd08-f97f135212f2); AI tools and teachers [0%](https://www.pangram.com/history/806177a9-916a-44f0-953c-ff1301840873).

**What it says**
- **It is where the points come from.** As many striking points thought up by Claude Sonnet change nothing (44% against 47%); a person's points on the same subject bring 66%, with a freer editor 71%, and with the writer's own reasons and asides on top 80%. Against the draft alone that is 33 points more (standard error 13; 7 better, 1 worse), against the second reading of the draft alone 37 more on 18 drafts (standard error 10). A quarter of the points isn't enough (49%).
- **The writer's own reasons and asides help too, without any source from outside**: 63% against 56%, and 7 of 12 fully Human against 5 of 11, the most of all ways. It learned them from people.
- **Fully Human rises less than the average**: 4 of 12 for the draft alone, 6 of 12 at best. With two readings, one each of the last two ways, 9 of 12 would have been through; with two readings of the draft alone 5 of 12.
- **Long drafts still fail**: 1 of 6 at best, though 42% to 44% instead of 4%. Going on from the beginning that read Human took four of them a little further at best and none through (81, 71, 27, 16%; another try of the electric car 29%).

**4. What it costs.** Claude Haiku on the very texts that were read, the added points allowed (`rate31.py`, `rate32.py`; twelve subjects):

| per article | clear (of 10) | senseless | wrong | invented | left out | Human |
|---|---|---|---|---|---|---|
| the draft alone | 7.6 | 0.6 | 0.5 | 0.6 | 1.6 | 47% |
| cut | 7.1 | 0.3 | 0.8 | 0.7 | 3.2 | 56% |
| cut, with the writer's own reasons | 6.6 | 0.8 | 0.8 | 1.7 | 3.1 | 63% |
| with a model's extra points | 6.1 | 1.6 | 0.3 | 1.6 | 1.1 | 44% |
| with a person's points | 6.0 | 1.0 | 0.2 | 0.6 | 2.0 | 66% |
| cut, with a person's points | 5.3 | 1.6 | 0.2 | 0.8 | 3.2 | 71% |
| the same and the writer's own reasons | 5.3 | 1.8 | 0.5 | 1.8 | 3.2 | 80% |

So the writer can't cope with points that were only pushed in between: the text jumps. **The muddle isn't what makes them pass**: a model's extra points muddle just as much (6.1) and bring nothing, and within one draft clearness hardly goes with the reading (-0.12, 101 texts).

**5. Word choice.** We let the writer choose only among the likelier words (top_p 0.95). On the person's points alone, short texts of 200 to 500 words:

| subject | narrower (0.8) | as always (0.95) | all words (1.0) | all words, hotter (1.15) |
|---|---|---|---|---|
| presentation aids | [0%](https://www.pangram.com/history/31af44a1-1de1-4cff-8b0c-829936caf1bb) | [100%](https://www.pangram.com/history/bcf80b52-acdd-408f-8ee1-f2bad207c466) | [100%](https://www.pangram.com/history/24ca02fe-e5f5-445e-851b-4b8471008857) | no result came back |
| reusing hackathon apps | [0%](https://www.pangram.com/history/0fa66f81-56d0-437c-85eb-d5f18a4bc170) | [0%](https://www.pangram.com/history/ff752cfa-c0d9-4444-9154-6e55022665e9) | [0%](https://www.pangram.com/history/d40614c5-4298-43da-b5be-5ec19adf0aef) | [0%](https://www.pangram.com/history/fac957fc-bcdc-417a-b9dd-77933b8ed8b1) |
| photo policies at events | [49%](https://www.pangram.com/history/0c1e1fa3-ad5d-4d7e-83d9-39440b9ac293) | [100%](https://www.pangram.com/history/0c21dc81-5c80-4956-bf57-f3c1a4d8a7eb) | [100%](https://www.pangram.com/history/18ab4970-0417-4cb7-a946-372f449a5c33) | [100%](https://www.pangram.com/history/e538f886-5945-4a99-9bfb-7050607b1b80) |
| faith and the state | [0%](https://www.pangram.com/history/aa27ad6d-6cd8-46b6-bbd9-504a317bf824) | [0%](https://www.pangram.com/history/a6edb261-61cb-4706-bd01-3b85d4d38e71) | [100%](https://www.pangram.com/history/410c0d7f-9fd0-4b62-a420-da49c51de2f4) | [100%](https://www.pangram.com/history/608a70b7-085e-4408-a050-6fe31822195b) |
| home office | [100%](https://www.pangram.com/history/ec5064b4-bd31-47e3-9246-ad3c394d5b3e) | [100%](https://www.pangram.com/history/bd8fc85f-16c3-49e1-a5ce-d06443ca08a5) | [100%](https://www.pangram.com/history/948fc495-16de-4825-8d78-788e528ab62c) | [36%](https://www.pangram.com/history/1bce87ed-205f-45f6-bfc9-131da017875a) |
| cloud computing for firms | [0%](https://www.pangram.com/history/35186b0a-2a15-400a-9b80-751dd2740b79) | [0%](https://www.pangram.com/history/8955f043-f41f-4bb9-b1be-e0c34311a98e) | [100%](https://www.pangram.com/history/7f6d26d4-b806-4a47-b0ce-a00c1b54d2ea) | [0%](https://www.pangram.com/history/74fa5ef0-c250-4cea-ae71-58f2d274ad15) |
| cost-benefit studies | [100%](https://www.pangram.com/history/6fbcd2e1-3c8a-4cf3-9aed-a86c50e9c93d) | [100%](https://www.pangram.com/history/daf99581-4bc0-445b-95fb-c0a0f472fbac) | [100%](https://www.pangram.com/history/5b02d8eb-5a23-4fdb-b780-2364b9a11412) | [100%](https://www.pangram.com/history/a2765e55-8ee9-4c14-b13c-9faf81681a29) |
| choosing shoes | [21%](https://www.pangram.com/history/c9bd8dfb-6be0-4b22-94ce-824366a478b5) | [0%](https://www.pangram.com/history/f32ea870-b725-4e15-a1f5-f78a9241c23f) | [100%](https://www.pangram.com/history/066a46cb-971c-410f-9dae-edf257dfea27) | [100%](https://www.pangram.com/history/0dca196a-43a0-4915-b8f5-852b734e3b4c) |
| storefronts for walkers | [0%](https://www.pangram.com/history/24689157-c037-4db1-aae8-1b4bde973fda) | [0%](https://www.pangram.com/history/52840d6b-88ac-402b-855d-1975ac5b0666) | [100%](https://www.pangram.com/history/84acace0-db50-4683-9eae-70ae26be0941) | [100%](https://www.pangram.com/history/c3642573-a452-462e-814b-eb29d1230857) |
| changing careers | [0%](https://www.pangram.com/history/ddba1a5a-09ad-4485-a843-7259343d032c) | [100%](https://www.pangram.com/history/3c3d14dc-809c-45ec-917a-37fd95c90714) | [100%](https://www.pangram.com/history/d09f5c3f-5c4b-4c61-9e99-bb26e040fe56) | [100%](https://www.pangram.com/history/c6ddb671-4b09-4c64-af1d-18d058fb89af) |
| secrecy of source code | [0%](https://www.pangram.com/history/23feec40-422b-4508-8487-d7d96e2ffa10) | [100%](https://www.pangram.com/history/3e9c5608-7516-45e1-895d-26d0fd349ccc) | [100%](https://www.pangram.com/history/1d9dd5c4-5136-4c97-9640-8b45d90a2090) | [100%](https://www.pangram.com/history/615e35d7-3bdc-46c5-84ab-9299aebe4640) |
| government debt | [100%](https://www.pangram.com/history/92906a59-e705-4b40-a618-b469fd4c55db) | [100%](https://www.pangram.com/history/b0bf4c87-7a88-4028-bf58-b3cf4be8197f) | [100%](https://www.pangram.com/history/d45305df-11e5-4717-9c5e-55830ac857c7) | [100%](https://www.pangram.com/history/6fb96adf-f2f1-48fd-8571-d5ab8f83c77b) |
| **mean, fully Human** | 31%, 3 of 12 | 58%, 7 of 12 | 92%, 11 of 12 | 76%, 8 of 11 |

That looked like the missing piece at 14:03. **On AI drafts it changes nothing**: 44% against 47% for the draft alone, 67% against 71% and 55% against 66% with a person's points. Narrower is clearly bad. Texts made of a person's points alone are where the ceiling is: 11 of 12.

**Speed.** The page's own clock had been slowed down in the background tab; since 13:58 it runs at full speed (five texts a minute). Two results never came back (cost-benefit studies cut, presentation aids with hotter word choice); not bought again.

**Next**
1. Keep the gain and lose the muddle: place the person's points properly (grouped with what they explain, fewer, each with its link to the neighbour), and mend unclear sentences afterwards with the log (28 of 31 texts kept their reading that way at 01:40).
2. Long drafts: section by section with its own points, since what fails is mostly the later part.
3. For the product: every added point carries its source in the change log and can be taken out with one click; how many come in is the setting Joel asked for. Facts from a source have to be checked against it (one text made "16 percent" out of "from 28 to 12 percent" and named a magazine that wasn't in the source).

Machine: $2.52, given back at 14:24. No machine is rented.


## 15:48 UTC, 28 Dec: the person's points placed properly in the twelve drafts. Ready for the writer, not written or read yet

By the RSI watcher, which spends nothing ([plan](job25/PLAN.md), [log](job25/LOG.md)). Three fresh ChatGPT chats grouped the notes, chose the points that serve a particular draft point, and gave each a short link. The result is [`placed27.json`](job25/placed27.json).

- **Nothing is cut:** all 385 draft points are there exactly once (checked by `prep27.py join`). In two drafts (presentation aids, hackathon apps) some were moved.
- **Few points were found worth having:** 60 of the 194 usable ones, 15% more points than the drafts alone. In the last round a quarter more brought nothing (49% Human against 47%) and all that fit brought 66%. So this may well come out clearer and pass no more often. The cost-benefit draft got only one point and hardly tests anything.
- **Still to do:** the writer writes from these notes, one try at random for each draft, one Pangram check each. That needs a rented machine and about 120 to 200 credits (47 are left). `placed27.json` has to be turned into the writer's prompts first; how the links and groups go in must be fixed before writing.

## 18:10 UTC, 28 Dec: a person's article as the backbone brings drafts of up to 800 words to 74% to 82% Human on average (the draft's points alone: 42%), and the repair of senseless sentences now keeps the reading. Long drafts still fail

208 new readings (about 1,640 of 3,000 credits). The writer is n16 throughout, one finished try at random for each reading, nothing chosen. The test set is now 18 AI drafts: the twelve subjects (about 500 words each) and the fresh drafts F07 to F12 (about 700 words). For these 18 the draft's points alone had brought 42%, 5 of 18 fully Human.

| subject | the plan of a model, jotted down | the person's article as the backbone | the same notes in a model's order | gaps filled from a second person | the same near the draft's length | the last one repaired |
|---|---|---|---|---|---|---|
| presentation aids | [0%](https://www.pangram.com/history/279cb774-4764-4321-a6ca-370cf62ce565) | [69%](https://www.pangram.com/history/3f0732b1-bedb-4c6e-9794-13d338f48a3c) | [0%](https://www.pangram.com/history/b0d74d46-af72-4588-83d0-c9bb4520cac8) | [59%](https://www.pangram.com/history/00fc46c1-7bb4-4c32-a745-4fab2b64f272) | [5%](https://www.pangram.com/history/6f04de60-9c08-4b8e-ba61-ec6cb3376061) | [5%](https://www.pangram.com/history/b8f6c15c-28b8-4347-9f06-c33d8cd92115) |
| reusing hackathon apps | [57%](https://www.pangram.com/history/b4640d24-e39b-4a90-9d53-afdf157ed870) | [73%](https://www.pangram.com/history/9fbc3b25-7222-4b5d-8dbf-11385024251e) | [45%](https://www.pangram.com/history/c4c37b5b-f602-4f11-adbd-dfd376f1b567) | [97%](https://www.pangram.com/history/3649bdda-d050-42a3-bddf-83f12a0efd2e) | [100%](https://www.pangram.com/history/76dffa71-f014-45c5-af05-bcd27f0b209c) | [100%](https://www.pangram.com/history/56d69307-f519-47b8-85cd-7834f17bb4dc) |
| photo policies at events | [0%](https://www.pangram.com/history/a3c2d048-3636-494b-a15f-8b2b15e21f51) | [100%](https://www.pangram.com/history/c053d486-c784-43ab-8a59-a8489410bda6) | [100%](https://www.pangram.com/history/9ad918f8-013e-4b3c-aff0-74ab338a7168) | [100%](https://www.pangram.com/history/ce278bd4-4437-46c5-9f87-db1ea87aba56) | [100%](https://www.pangram.com/history/7fe489ee-3dad-4bd4-9097-a9c6626129d4) | [100%](https://www.pangram.com/history/b2b85b83-8d79-4f5b-9a55-0a36f0c7a63d) |
| faith and the state | [0%](https://www.pangram.com/history/c427ffda-37fa-4f42-9134-f4fa72cc6d29) | [83%](https://www.pangram.com/history/79c947a1-138d-4f53-ac4e-fc416f0f4c6b) | [100%](https://www.pangram.com/history/c39adbd6-e8c1-480c-98cb-a347ae438288) | [90%](https://www.pangram.com/history/a9e3a167-9a6e-4d1c-9d4f-72d35026125e) | [100%](https://www.pangram.com/history/bf4780df-592e-4586-a399-25d9d189bc03) | [100%](https://www.pangram.com/history/35c9e8d0-1ac2-439c-b812-e707ad4d8b54) |
| home office | [43%](https://www.pangram.com/history/831a938c-ba9a-44be-8866-bb7193930903) | [100%](https://www.pangram.com/history/9178a981-09a6-42b6-8248-4a4d77f04be3) | [79%](https://www.pangram.com/history/bbc9385f-3375-4dfd-a7b7-082984e078ab) | [56%](https://www.pangram.com/history/a6bca593-fa7f-4308-857d-8e3b69662632) | [96%](https://www.pangram.com/history/1635f94a-de7d-4453-9d53-4ef2bd9d30cf) | [89%](https://www.pangram.com/history/1b15709a-2cbe-4eeb-9169-4546753b3050) |
| cloud computing for firms | [82%](https://www.pangram.com/history/06bee1bb-537d-41c7-a930-2c6a215d9290) | [85%](https://www.pangram.com/history/d1c31767-61e7-429f-af71-99c0d6708e02) | [68%](https://www.pangram.com/history/208687ad-7b12-41d8-b157-67662bf1a7cc) | [100%](https://www.pangram.com/history/2c8064ad-db22-40fb-96ba-41319e5c9754) | [76%](https://www.pangram.com/history/751fef78-cc40-4495-8bf3-b9430a8312ae) | [76%](https://www.pangram.com/history/47de6699-fe0f-4de8-89ba-4146c104e343) |
| cost-benefit studies | [100%](https://www.pangram.com/history/3af33fed-9263-4151-aaf1-e127c519b56a) | [100%](https://www.pangram.com/history/c99a9181-fc66-4c06-8172-025ce64fd0ea) | [100%](https://www.pangram.com/history/100eac80-8c7c-47fe-826a-631bc545ea72) | [100%](https://www.pangram.com/history/505ccfa1-77b8-43d1-8383-6cdf58a2ce54) | [100%](https://www.pangram.com/history/3e6c35ac-7c45-4e31-a1f5-52dd6b3b1fe4) | [100%](https://www.pangram.com/history/23298fff-244e-4cce-8bb5-e5b8b6c30941) |
| choosing shoes | [26%](https://www.pangram.com/history/e6ab9353-7274-4d64-b9d7-b30aab92258f) | [100%](https://www.pangram.com/history/74ac015d-e0b3-49b8-b23d-8a3598ac4cfe) | [100%](https://www.pangram.com/history/f41610f5-7290-44a3-a87e-a3245e72258b) | [100%](https://www.pangram.com/history/ee02d8b4-f8c7-4be8-8e49-257173731fde) | [0%](https://www.pangram.com/history/9da1312a-a922-434b-9560-825cf8c63d3e) | [0%](https://www.pangram.com/history/3a4896ab-b1e6-470f-9512-a5f57dd5e71a) |
| storefronts for walkers | [72%](https://www.pangram.com/history/9156666f-9db6-4d0d-8534-55b5b3fb9de8) | [83%](https://www.pangram.com/history/2f2308dc-a8ce-4faf-a333-e0416f5ce835) | [100%](https://www.pangram.com/history/5fa0f846-9e03-4ec6-9775-783550c4cc18) | [59%](https://www.pangram.com/history/f4be9cfd-07a7-4f58-b59e-dfc03c418dcb) | [12%](https://www.pangram.com/history/833a8c61-6040-4cf7-9aa8-164072d9a6f2) | [15%](https://www.pangram.com/history/9edf2c8d-db42-4b45-8930-542efd152b53) |
| changing careers | [100%](https://www.pangram.com/history/e214ad0e-13ff-4d98-8cdf-68c427f2f1da) | [90%](https://www.pangram.com/history/b98795a4-3854-439e-a1e8-882511ee0df1) | [91%](https://www.pangram.com/history/77a76e6a-8c61-4500-b7b1-b6daf00731d3) | [100%](https://www.pangram.com/history/be63e005-e43c-4b14-b50c-9530ea05fc4b) | [100%](https://www.pangram.com/history/56f3166f-2afb-45e8-8c92-846d190f1384) | [100%](https://www.pangram.com/history/7ba241a6-01f4-43c6-9259-0ab060d393b7) |
| secrecy of source code | [0%](https://www.pangram.com/history/a2e2cafd-e4e9-4e73-884c-5b679f875ad0) | [100%](https://www.pangram.com/history/8393fa5b-b308-456f-a250-9d9492ef37bf) | [62%](https://www.pangram.com/history/25a219a6-84a1-43bd-a1e6-7890f049f184) | [100%](https://www.pangram.com/history/957ae540-4cd3-448b-a004-a16f3f3afd40) | [100%](https://www.pangram.com/history/222cd0e9-c496-4cd8-98e1-77ca4dcd5214) | [100%](https://www.pangram.com/history/b0a0a524-5820-4b26-9558-6eb59cb6675d) |
| government debt | [27%](https://www.pangram.com/history/0b8492b5-fb84-478c-8fd3-69098713a7cf) | [100%](https://www.pangram.com/history/1fa0c627-0ef2-4d1a-9c06-bd70d138af5c) | [100%](https://www.pangram.com/history/b167fe9b-058d-4352-abf1-a41c3f4d21ad) | [100%](https://www.pangram.com/history/b80c4d2a-a6fb-43a6-8af7-98423b916059) | [100%](https://www.pangram.com/history/6a2437fc-dd70-4279-ae05-05fcdbf1a10f) | [100%](https://www.pangram.com/history/997a45b6-5f7c-4e3e-8423-e4a48e6e03f3) |
| compound interest | [100%](https://www.pangram.com/history/f5178623-bd16-4bf5-9cdf-cc867665e02e) | [100%](https://www.pangram.com/history/b0593410-5753-42d6-bb62-094d75f5ba92) | [100%](https://www.pangram.com/history/4e94e903-88fb-47da-bce0-076c65d46d09) | [100%](https://www.pangram.com/history/efae0ff1-ccbd-4e7f-92d6-490c5f1f6760) | [100%](https://www.pangram.com/history/57b3a1da-c6a3-48c2-8fd6-77fa7eb42b4a) | [100%](https://www.pangram.com/history/8c4373fe-e3cd-41e5-b4f8-26110b4fa0ec) |
| puppy biting | [100%](https://www.pangram.com/history/f43595db-08fe-4d9e-916e-6ec94632f60a) | [100%](https://www.pangram.com/history/b361ed17-ba53-4540-85a6-dc0d4e6c7318) | [0%](https://www.pangram.com/history/19b1a5a4-2467-426a-82b2-5e184abbb5c6) | [100%](https://www.pangram.com/history/0508c04e-a5c3-4cf7-8b47-f68536a22268) | [51%](https://www.pangram.com/history/5e5baddd-593e-494c-b704-75dbc0638c08) | [52%](https://www.pangram.com/history/f2e40ac0-d941-4d72-a33e-ec3048878b93) |
| second language as an adult | [0%](https://www.pangram.com/history/1bbf61a0-c3a2-4dc8-8fcc-c3e873d761fc) | [100%](https://www.pangram.com/history/147381f5-4154-4947-9502-0c145092e06d) | [82%](https://www.pangram.com/history/641b5b50-4bce-4fc7-aba0-95f18abfffc7) | [76%](https://www.pangram.com/history/2c10aa69-a7a4-4a4b-a121-c8cd9719daf0) | [100%](https://www.pangram.com/history/7037ab8c-3302-4921-9b6d-3fff434303f8) | [100%](https://www.pangram.com/history/60c7206f-bfb3-4c76-9b5d-9d00f9fdf8f5) |
| three days in Istanbul | [0%](https://www.pangram.com/history/7e8b6cee-fbcd-4365-aca2-9dafcf3f5d52) | [0%](https://www.pangram.com/history/75c55f62-6573-41dc-a3c7-4f5694780c9e) | [26%](https://www.pangram.com/history/26bc57cc-7662-44c3-8a47-8f734f7ee650) | [0%](https://www.pangram.com/history/123b268e-0694-4410-8285-49037afedf10) | [0%](https://www.pangram.com/history/66b430fe-7abd-4862-a486-f18300a57a7e) | [0%](https://www.pangram.com/history/b71e0666-5ecc-41c4-8f43-8ae30e0ab462) |
| food waste in small restaurants | [53%](https://www.pangram.com/history/f981d2c0-07f4-4302-8339-74e3c0ed817f) | [88%](https://www.pangram.com/history/dfe50f19-5e84-43d9-8966-55791754a140) | [100%](https://www.pangram.com/history/89e0c6b1-2b48-46ea-9c94-07a05a59b75f) | [23%](https://www.pangram.com/history/9ee47181-322d-4772-8c01-4e0cd53e80e9) | [100%](https://www.pangram.com/history/24955f9b-051f-4eb4-a3cf-7b53d91b2460) | [100%](https://www.pangram.com/history/ce67ce7b-7f74-4b27-8833-dff969162d15) |
| AI tools and teachers | [59%](https://www.pangram.com/history/4fcfa266-add3-412d-bcca-3f26c0f504c4) | [0%](https://www.pangram.com/history/3bd338ba-319a-4b6d-b749-725e39b806ce) | [0%](https://www.pangram.com/history/ed64c383-e802-4f06-8e63-ed34b7669723) | [29%](https://www.pangram.com/history/316e429f-a792-4520-9400-eeb7a90844a3) | [100%](https://www.pangram.com/history/d4604278-4a44-43b9-9c33-e91d7daf3922) | [100%](https://www.pangram.com/history/e47ce976-7170-4b11-b563-f99eda4c6b93) |
| **mean, fully Human** | 46%, 4 of 18 | 82%, 9 of 18 | 70%, 8 of 18 | 77%, 9 of 18 | 74%, 11 of 18 | 74%, 11 of 18 |

**The steps** (`job32/`)
1. **A model plans the article** and lets a person's point in only beside a draft point it serves (`prep33.py`). Written out in Claude's sentences, 82 to 84% of the text is copied from the plan: **7%, 0 of 18**. The plan as mere jottings (`terse35.py`): 46%, 4 of 18. Planned and written down by the open model (`open34.py`): 53%, 7 of 18. So a model's plan throws away most of what the person's points bring.
2. **The other way round** (`prep36.py`): the person's points stay in their order, and the draft's points are put in where they belong. Only numbers are chosen, no note is worded anew. 82%, 9 of 18; without the writer's own reasons and asides 67%, 5 of 18 (column not shown, `job32/read88.json`).
3. **Is it the order?** Hardly (`order37.py`): the same notes in a model's order bring 70%, 8 of 18. Difference 12 points, standard error 7. What counts is that enough of the points are a person's. So points out of several articles may be mixed.
4. **Where Pangram still sees AI** (`where39.py`, `where42.py`): in the texts that are partly AI, 46% of the words written from the draft's points lie in AI stretches, 24% of those from the person's points. In the first round it was 34% against 4%, most of it in runs of six to eighteen draft points without a person's point between them.
5. **Gaps filled** (`gaps40.py`): wherever four or more draft points follow each other, a second person's article on just that matter is looked up (all dated before the end of 2022, addresses in `gaps40.json`). 77%, 9 of 18.
6. **Near the draft's length** (`trim41.py`): every draft point that wasn't cut stays, but at most two persons' points in a row. 710 words on average for drafts of 580. 74%, **11 of 18 fully Human**, the most so far. The four ways with a person's backbone don't differ beyond chance; together they are 37 of 72. In at least one of two tries (steps 2 and 6) 14 of 18 drafts come through, in one of four 16 of 18; Istanbul and the presentation aids never.
7. **Repair** (`repair38.py`, `union38.py`): gpt-oss-120b reads each text six times and changes a sentence only where two readings agree, four a text on average, each logged with its reason. The careful reader (Claude Haiku) gives clear 6.4 instead of 5.5 and finds 0.9 senseless sentences instead of 1.5, half as many wrong claims, fewer inventions. **All 11 fully Human texts stay fully Human**, the mean stays 74%. On the texts of step 2 it was 82% before and 80% after (9 and 7 fully Human; there it also cut headings and is now asked not to). With "high" effort two thirds of its answers don't end; "medium" is right.

**Copied from the person's article**: 1 to 3% of the words lie in runs of six words that are also in it (`leak36.py`), the longest run is 17 words. None of the twelve articles was in the writer's training.

**Long drafts** (F01 to F06, about 1,300 words, `long43.py`): the same way brings 42%, 1 of 6 near the draft's length, 26%, 0 of 6 with everything. [Tea](https://www.pangram.com/history/c1aff06c-cfcc-46f0-9ef8-46920d4d797a) passes (at 535 words), [the job interview](https://www.pangram.com/history/b37e6e0b-fbdd-4388-a30c-4cab98199afd) 69%, [sleep](https://www.pangram.com/history/33fa9ab9-42c9-4b45-9c77-81142f1046bc) 35%, [the balcony](https://www.pangram.com/history/f4f6a3e3-0fd6-4c58-8865-49d7d46affc6) 30%, [onboarding](https://www.pangram.com/history/d65afccd-1955-4186-8892-e334e15050c8) 14%, [the electric car](https://www.pangram.com/history/b1f4d940-bb3c-4521-a255-f0fa3dd2fc65) 3%. Read by themselves, the first halves of eight such texts bring 31%, the second halves 26%, one of 16 halves passes. So the long text around them isn't the reason; the halves themselves read as AI. My guess at the reason: four of the six are lists of 85 to 123 short points with 7 to 18 words of text for each, against 18 to 20 in the shorter drafts. Next test: fewer points, each with room, and one section at a time.

**What isn't good yet**: about one senseless sentence and one invented detail are left in 700 words; now and then a repair is itself wrong. The points that come in from outside must be checked and shown with their address in the log. Machine $2.77.

## 19:40 UTC, 28 Dec: long drafts written section by section go from 42% to 88% Human on average. Pangram judges each section nearly by itself, so only the marked ones need writing again. More room for each point helps

141 new readings of mine (about 1,150 credits). Writer n16, repair by gpt-oss-120b, as before (`job45/`). The account was empty before the last 15 of 24 final texts were read: 20 texts that aren't from this work were checked on the same account at 19:30 UTC (about 206 credits).

**1. The six long drafts, one section at a time** (`sect45.py`): the notes are cut into runs of 10 to 24 that belong together, each run is written by itself with 20 words of room for a note, and the sections are put under each other with their headings. Then only the sections that Pangram marks are written again (`swap50.py`), the others stay word for word.

| draft (about 1,300 words) | whole, 18:10 | in sections, first try | marked sections anew | marked sections anew with more room, then repair and fact pass |
|---|---|---|---|---|
| balcony vegetable garden | [30%](https://www.pangram.com/history/f4f6a3e3-0fd6-4c58-8865-49d7d46affc6) | [62%](https://www.pangram.com/history/0775251c-94d5-44cc-b4da-7e8d6f372878) | [90%](https://www.pangram.com/history/b89d7f63-5643-47b7-882b-6693897c6291) | [90%](https://www.pangram.com/history/76f13926-9738-4614-9841-410960ce6f65) |
| sleep for students | [35%](https://www.pangram.com/history/33fa9ab9-42c9-4b45-9c77-81142f1046bc) | [76%](https://www.pangram.com/history/70d3d902-2d3b-49c3-bd68-096bee7da507) | [87%](https://www.pangram.com/history/b9aa0da5-f0ec-4327-86dc-967ba95d1be5) | [97%](https://www.pangram.com/history/a8ca1de1-d3b2-40f2-a280-43411dc60390) |
| onboarding remote employees | [14%](https://www.pangram.com/history/d65afccd-1955-4186-8892-e334e15050c8) | [47%](https://www.pangram.com/history/28d1aa38-924d-4b82-a68e-8ccc4ae146cc) | [53%](https://www.pangram.com/history/d5a6d68b-e07d-4db4-a2dd-d1e0280612cd) | [90%](https://www.pangram.com/history/fca22282-16e4-4c40-b2ad-5b136ec18bec) |
| electric car for a family | [3%](https://www.pangram.com/history/b1f4d940-bb3c-4521-a255-f0fa3dd2fc65) | [45%](https://www.pangram.com/history/6b7baa9f-d7e6-41ad-a856-1a991583dbe9) | [45%](https://www.pangram.com/history/dbb67e5a-6027-4398-b4b0-5a217cee9e35) | [50%](https://www.pangram.com/history/289cab37-0399-447a-a825-88cbcb0aef3a) |
| job interview | [69%](https://www.pangram.com/history/b37e6e0b-fbdd-4388-a30c-4cab98199afd) | [100%](https://www.pangram.com/history/a60551cf-c7f8-4405-a21f-b954a18613b9) | stays | [100%](https://www.pangram.com/history/14a6a5f7-08c5-44c6-a0fd-e9f6820746f2) |
| how tea became British | [100%](https://www.pangram.com/history/c1aff06c-cfcc-46f0-9ef8-46920d4d797a) | [100%](https://www.pangram.com/history/327b6be5-ad30-4091-8fbb-ebaa5e2ec424) | stays | [100%](https://www.pangram.com/history/6b99190c-661e-4c21-8f91-2597a3d36f50) |
| **mean, fully Human** | 42%, 1 of 6 | 72%, 2 of 6 | 79%, 2 of 6 | 88%, 2 of 6 |

The first column and the second differ in the notes too: up to 13 commonplace points of a draft were cut, each with its reason. The texts are too long: 1,980 to 2,520 words for the first four. The length setting has to come from fewer points, not from less room (see 3).

**2. A section is judged nearly by itself** (`why51.py`): of 100 sections in these texts 48 were all but free of AI marks, 47 more than half marked, only 5 in between. The Human ones are longer (384 words against 324), have more room for each note (22.4 words against 20.8), more varied sentence lengths and more "I" and "we". But it isn't quite independent: in the electric car two sections that had read Human in both texts before, and half of one that had read Human by itself, turned after the new sections were put beside them and the text was repaired and fact-checked. Which of the three did it is open, no credits left.

**3. More room for each point** (`room52.py`): the 21 sections that still read as AI after up to two tries, each read by itself. The next try with 20 words for a note: 59%, 7 of 21 fully Human. With 27 words for a note: **73%, 14 of 21**. Eight got through only with more room, one only without. After two further roomy tries for the last five, 20 of the 21 have a version that reads 97 to 100% Human by itself; the opening of the presentation aids failed all six times.

**4. The 18 shorter drafts.** Whole with 27 words for a note (`checks105.json`): 76%, 11 of 18 fully Human, 9 of 12 on the twelve subjects, the most there so far, at 930 words for drafts of 580; with 20 words it was 74%, 11 of 18 at 710 words. Cutting them into sections doesn't help on the first try (63%, 6 of 18), after one round of marked sections 77%, 7 of 18. Up to about 800 words an article is better written whole. A second random try of four of the five that had failed near the draft's length: 88, 56, 45, 28%, none fully Human.

**5. Are the facts right?** (`true46.py`, `facts47.py`, `agree48.py`)
- The borrowed points say what their article says: 134 of 137, the other three are slightly bent.
- The writer is the careless one. A strict reader (Claude Sonnet) finds 3.4 stated facts a text that are neither in the notes nor common knowledge, and 4.4 notes said differently, most of them small.
- A second pass of the open model that looks only at facts brings the new ones down to 2.0 a text (four of six readings must agree), the changed ones hardly (4.2). 10 of 11 fully Human texts stayed fully Human, the mean went from 74% to 71%. Not good enough yet.
- All 24 texts of this round (1,055 words on average): after repair and fact pass clear 6.2 instead of 5.4, 1.0 senseless sentences instead of 1.8, 4.5 new facts instead of 5.6, 6.5 changed ones instead of 6.8.

**Technical:** the 740 MB adapter goes up in 6 minutes in 12 streams (`upmany.py`) instead of more than an hour in one. Machine $1.76, given back 19:35.

**Next, when there are credits:** the 15 final texts that weren't read (`checks106.json`), the same texts before repair to see what turns a section, and fewer points with 27 words each so that the length stays near the draft's.

## 23:00 UTC, 28 Dec: room for each point is what counts, borrowed points aren't needed. On twelve drafts nothing was tuned on: 0% before, 81 to 86% Human on average after the first try, 7 to 8 of 12 fully Human. New: a first reader who asks the author, and a loop from editor to writer

133 readings, machines $3.34 (one gave out while loading, $0.56). Files in `job61/`. The writer is still n16, nothing was trained. Readings are of the first random try, nothing chosen.

**1. The texts of the last round that weren't read.** All 24 after repair and fact pass: 87% on average, 12 of 24 fully Human (18 shorter drafts 87%, 10; six long ones 88%, 2). The balcony text was [100%](https://www.pangram.com/history/c3a7921c-bd7f-4ec9-b365-6fd3c5cacc9c) before the repair and [90%](https://www.pangram.com/history/dbf771cd-7fed-4861-921a-a16dda686c2b) after it, the electric car [71%](https://www.pangram.com/history/ccedb141-0f8d-421d-bfbc-f0ce3692849f) and [52%](https://www.pangram.com/history/be648d74-3642-41ed-a36f-c44812cd126c). In the balcony text the section that turned hadn't been touched at all. So a few changed words elsewhere can turn a finished section, and Pangram has to come after the last change.

**2. Room, not borrowed points** (`room62.py`, the 18 drafts, each written whole):

| what the writer gets | words (drafts 580) | mean | fully Human |
|---|---|---|---|
| kept points and as many borrowed ones, 27 words each (19:40) | 930 | 76% | 11 of 18 |
| kept points and one borrowed for every three, 27 words | 680 | 69% | 10 of 18 |
| **the draft's kept points alone, 27 words each** | 630 | 80% | 13 of 18 |
| **the same, 36 words each** | 720 | **90%** | **13 of 18** |

The commonplaces of the draft are cut as before, each with its reason, and the writer may add reasons and explanations. This corrects 14:35 and 18:10: borrowed points helped there because they brought room, or an equal amount of other text; with enough room the draft's own points do as well or better (36 words against as many borrowed ones: 15 points more, standard error 10). Nothing from outside means no strange facts, no sources to check, no article retold.

**3. Twelve new drafts** (`fresh60.py`: six by GPT 6.2, six by Claude Sonnet; the first six read 0% Human, the others weren't read). Own kept points, 36 words each, long ones in sections (whole instead of in sections they bring 65% against 77%).

| new draft | as written | small repairs | editor and writer, one round | two rounds |
|---|---|---|---|---|
| first 5K run (GPT, 653 words) | [100%](https://www.pangram.com/history/6608278c-78c2-4624-8481-c79b1c96c239) | [100%](https://www.pangram.com/history/82d620b2-f901-4c64-92c4-5a918e154bf7) | [100%](https://www.pangram.com/history/75e68798-c25a-423f-b615-ef8cd40535e3) | [100%](https://www.pangram.com/history/46deb500-4659-419d-b098-c6f5e08f49c4) |
| reading aloud to children (Claude, 704) | [100%](https://www.pangram.com/history/0fcda1dc-021e-4774-900f-6a14eabf1644) | [100%](https://www.pangram.com/history/9599c6d8-7f08-4955-8c37-ec5cb4abca01) | [100%](https://www.pangram.com/history/bcdd603d-3870-4fd3-bf1b-57557b891495) | [100%](https://www.pangram.com/history/9950ca19-1f2e-4bb3-9e57-defc3eeba30b) |
| negotiating a salary (GPT, 756) | [100%](https://www.pangram.com/history/4454b31c-df8b-4263-beec-7def21e517da) | [80%](https://www.pangram.com/history/115264d7-9328-4ecb-a58d-809763a1e032) | [100%](https://www.pangram.com/history/1d9c1813-6499-4b64-8f70-bded0d16df9e) | [100%](https://www.pangram.com/history/9c94a104-dce6-4e9b-a007-86cfca40220c) |
| renting or buying (Claude, 770) | [100%](https://www.pangram.com/history/3d370a00-5c0c-466b-bf12-130e66c92235) | [100%](https://www.pangram.com/history/64ee8fb3-03b1-404f-967b-5685fc78d419) | [100%](https://www.pangram.com/history/cea606e5-374a-41ca-be15-74359ca4fab0) | [100%](https://www.pangram.com/history/30fe25f7-d405-440a-b215-7107fec06374) |
| how the bicycle changed life (GPT, 654) | [100%](https://www.pangram.com/history/df09b788-7320-4069-8734-b82668e8a2c7) | [100%](https://www.pangram.com/history/e0f91d0d-527b-44aa-ad0b-8e1d27c71a93) | [100%](https://www.pangram.com/history/3aa8a4fe-3bc2-46fa-8670-90a051219e79) | [100%](https://www.pangram.com/history/1abb4628-aae3-4d55-b599-9ad9705406f4) |
| cutting the electricity bill (Claude, 681) | [71%](https://www.pangram.com/history/716655f0-0c15-49ce-b0eb-749123b3c0fc) | [45%](https://www.pangram.com/history/6217ffd8-b4e1-4969-a7a0-5b9e82a20e9b) | [52%](https://www.pangram.com/history/8b1bf8c0-4c21-483c-b1a1-ffef6e837efa) | [36%](https://www.pangram.com/history/d2266094-5fb9-491e-8e2e-a39578ae8a8b) |
| social media for a bakery (GPT, 1,271) | [41%](https://www.pangram.com/history/606aa803-8694-4833-b4b5-6e7c056cbf29) | [30%](https://www.pangram.com/history/d481a800-1b6e-44b6-bf68-e15fe4056cd7) | [29%](https://www.pangram.com/history/a18d3e67-5f75-478b-b748-09bcd9236441) | [16%](https://www.pangram.com/history/2e89e5f2-2adf-4095-8e5d-138ab19ff71d) |
| nature in cities (Claude, 1,210) | [96%](https://www.pangram.com/history/d0253c6f-08a7-42f8-b127-1288aabfc058) | [95%](https://www.pangram.com/history/e7cd7384-4b00-4ba7-bedf-78afd611bea2) | [100%](https://www.pangram.com/history/368a4aa0-d9ed-488d-ae1e-bab42e82ccdc) | [100%](https://www.pangram.com/history/4be030b8-dcc6-4944-bfbd-a7ee66ab6931) |
| cover letter (GPT, 1,344) | [77%](https://www.pangram.com/history/3cc49df6-4649-4874-b116-841905e82ab6) | [57%](https://www.pangram.com/history/0fc6832a-2275-4a8a-8eb8-27d8708032a1) | [42%](https://www.pangram.com/history/f77d3bf5-3f5a-4b3d-be16-36794f483966) | [51%](https://www.pangram.com/history/8e8e140b-9246-4b5b-b81a-43b51e95038e) |
| flying with a toddler (Claude, 1,241) | [46%](https://www.pangram.com/history/e8f94d9f-fda5-4c27-8ae4-a9f1ef75bf13) | [37%](https://www.pangram.com/history/e4e2d519-0059-40c4-bd0d-ca8c94e93664) | [86%](https://www.pangram.com/history/63a2a217-13a7-4483-9db6-e3ece24f204b) | [86%](https://www.pangram.com/history/57dd163e-d6fa-49b6-b59d-fcce9d447330) |
| what causes inflation (GPT, 1,243) | [100%](https://www.pangram.com/history/aaf42cba-e5ba-4f62-99d7-c1d22312e6ff) | [100%](https://www.pangram.com/history/1f2eaef3-5a81-4fb9-af46-ea1b9a7d093d) | [100%](https://www.pangram.com/history/5574b39a-1a23-400b-96e8-ebbf81dc08e4) | [86%](https://www.pangram.com/history/cec9ebf6-80ee-45d7-841f-c2af33f74fc0) |
| solar panels (Claude, 1,175) | [100%](https://www.pangram.com/history/33799e3d-ddec-4f2f-99c3-867e2a1c9227) | [83%](https://www.pangram.com/history/35b654bb-cfde-4f9a-870f-34156ae85f52) | [100%](https://www.pangram.com/history/839400fe-90ce-4b28-b108-1e84a8360d2e) | [100%](https://www.pangram.com/history/71685ad8-fb5c-4969-8031-6a13bbd0f1de) |
| **mean, fully Human** | 86%, 7 of 12 | 77%, 5 of 12 | 84%, 8 of 12 | 81%, 7 of 12 |

Up to 800 words 5 of 6 pass in every version but one; long ones 1 to 3 of 6.

**4. How well do they read, and are they right?** Strict comparison with the whole draft (Claude Sonnet), and a careful reader (Claude Haiku), for 1,130 to 1,280 words:

| | facts of its own | said differently | missing | clear | senseless | invented (reader) |
|---|---|---|---|---|---|---|
| as written | 11.6 | 11.7 | 4.6 | 5.5 | 1.5 | 2.1 |
| small repairs, four passes | 6.8 | 10.1 | 4.1 | 6.4 to 6.8 | 0.8 to 1.0 | 0.6 to 0.7 |
| loop, one round | 9.2 | 12.0 | 3.7 | 5.6 to 6.1 | 1.1 to 1.3 | 1.3 to 2.0 |
| loop, two rounds | 6.8 | 13.2 | 3.3 | 5.6 | 1.1 | 1.2 |

This is the weak side. The strict reader counts small things too, but about ten statements an article that aren't quite the author's are too many.

**5. The loop from editor to writer** (Joel's idea, `loop77.py`): the editor (gpt-oss-120b) only says what is wrong in a passage and what it has to say; the writer writes it anew, ten tries, going on from the text before it; the editor takes the first try without a fault. In two rounds 60 of about 320 passages were written anew, 23 cut, for 25 no try was without a fault. The texts keep their reading better than with small repairs (8 and 7 of 12 against 5; too few to be sure), and nothing of the content gets lost. But they don't get clearer: a writer who has never learned to take a note makes new slips with each new passage. That is what has to be trained.

**6. The first reader** (Joel, 21:53; `screen72.py`): looks for what is confusing, contradictory, underexplained, overexplained or badly explained. What three of four readings would mend alike is mended and logged; what only the author can know becomes a question with two or three suggestions that can be put in as they stand. On 52 drafts: about one question a draft. Good ones: "Should this refer to roof lifespan or panel lifespan?" (solar draft), and whether the mortgage principal counts as a cost or as equity (the draft says both). Two faults found and changed, not tested yet: it asked the author about slips of our own writer, so now his own draft decides whether he is asked; and one suggestion had an invented figure, so suggestions with a figure or a source the draft doesn't have are thrown out. It missed the contradiction Joel had found in the emergency fund draft ("a percentage or a set amount").
**Rule from Joel (21:55):** the tool never makes something up to pass. A place it can't say right stays or becomes a question, and that isn't counted as a failure of the tool. Every round reports three numbers: passes, invented facts left, questions asked. [An example all the way through](job61/example-renting-or-buying.md).

**7. GPT's recommendations of 21:25** (`best64-source-checker-pilot-20261228/TRAINING-LANE-RECOMMENDATIONS.md`): taken over are the whole draft as the measure for the checker (`source76.py`), hard limits for training examples (no example with a wrong or invented claim or a missing condition counts as good; examples where nothing has to be changed), and quality judged apart from Pangram. Not taken over: GPT or Claude as teachers, their output stays out of training data. Its own trial shows the other side: whole texts repaired by GPT or Claude were rated 9 of 10, and all 12 read 0% Human.

**Next:** teach the writer to revise. Pairs from human texts: an open model damages a passage in a known way (wrong figure, lost condition, invented detail, muddled reason, repetition), the editor's note says what is wrong, the target is the human passage as it was; about a third of the examples need no change. Then the same twelve drafts again.

## 29 December, 04:35: an editor and a writer who revises: made-up facts down by half, readings hold about level

Joel's question of 28 December: why tiny repairs instead of a loop from editor to writer, as people do it? It works, and it needed two things: a writer who has learned to revise, and an editor who reads well.

**1. The writer learned to revise** (`job80/`, n16 goes on as n22, 87 minutes). 4,598 passages out of articles by people; the open model damaged each in one of nine known ways (a wrong fact, a lost condition, too certain, made up, muddled, a reason that isn't one, not explained, explained too much, contradictory) and wrote the editor's note. The right answer is always the person's own passage. On 60 passages kept aside he gives back exactly the person's sentence in 63% of his tries and leaves the rest of the passage alone. The training also held 4,096 whole articles with better notes. He now leaves out less: 1.9 points for 1,000 words against 3.6, and made-up or changed statements fall from 9.5 each to 8.4 and 7.8.

**2. The editor decides whether the loop is worth anything.** He holds the text against the author's whole draft, quotes the place and says in key words what is wrong and what has to be said. He never writes a sentence. The writer revises, the editor picks among his versions.

| for each text of about 1,200 words (Sonnet against the whole draft) | not in the draft | says something else | missing |
|---|---|---|---|
| as first written | 8.8 | 9.5 | 2.2 |
| open editor (gpt-oss-120b), two rounds | 8.9 | 9.7 | 2.2 |
| **GPT-6.2 Sol as editor, one round** | 6.3 | 7.7 | 2.2 |
| two rounds | 4.1 | 6.8 | 1.7 |
| **three rounds** | **4.0** | **6.1** | **1.4** |

The open editor objected to 71 of 872 paragraphs, GPT to 360 of 571, and nearly all of it is right. So reading is the bottleneck, not writing. For the product: an editor call a round for each article, of a few cents. None of what GPT writes goes into training.

**3. Pangram, one reading of each text.** Before the loop: `checks113.json`; after three rounds: `checks114.json`; the plan that cuts harder: `checks115.json`; the last version: `checks116.json`.

| draft | first writing | after three rounds | harder cut, first writing | corrected plan, short parts, free word choice, three rounds |
|---|---|---|---|---|
| H01 first 5K | [100%](https://www.pangram.com/history/91cc9cc0-3bbb-4fb9-b4c1-b713f5d2a4ea) | [100%](https://www.pangram.com/history/0198e9a2-43f8-4743-a4d2-411c757cb920) |  | [51%](https://www.pangram.com/history/afbe234f-8c20-4182-b265-edb5e069092f) |
| H02 reading aloud | [100%](https://www.pangram.com/history/6cb68dbd-decc-4bb1-b22e-abba083e5800) | [100%](https://www.pangram.com/history/9743ff2e-4987-4d37-9480-3307b1a16fe2) |  | [46%](https://www.pangram.com/history/ffd6b14b-2670-4790-a8a2-004105c49a83) |
| H03 salary | [100%](https://www.pangram.com/history/968096ea-a164-42f7-a7b4-4ae1d5f8eef2) | [100%](https://www.pangram.com/history/f16faa65-c178-44f8-9cc6-762c52a9cd67) |  | [47%](https://www.pangram.com/history/cfc8caf6-9da3-49b7-884f-d7e2fb7efc48) |
| H04 renting or buying | [95%](https://www.pangram.com/history/2b5e0a5d-512f-40c6-942f-77c60af0fd59) | [100%](https://www.pangram.com/history/1f25a2b1-1f0a-407d-b287-462066676262) |  | [27%](https://www.pangram.com/history/8d269fb4-8b35-4e81-ad0f-fe6e53ecf205) |
| H05 bicycle | [100%](https://www.pangram.com/history/a4e546c2-297e-4ab7-a990-114ab621d7f8) | [100%](https://www.pangram.com/history/511498bd-9201-43a7-9311-54be76d75765) |  | [100%](https://www.pangram.com/history/07e71a1a-ac48-42eb-ac7b-fb3af25e2cc7) |
| H06 electricity bill | [53%](https://www.pangram.com/history/a0347e90-6e59-4c75-9d98-b25b95669603) | [12%](https://www.pangram.com/history/cf6f3a7b-1310-46e8-b2f6-76da23216e02) |  | [18%](https://www.pangram.com/history/5cbab73c-b61e-4290-bd3f-457c23aca000) |
| H07 bakery's social media | [79%](https://www.pangram.com/history/e535ba87-79ac-432c-9f3f-fe0166dbd4f1) | [76%](https://www.pangram.com/history/dc49a6c2-e425-4a12-a452-d693724dfcc8) |  | [49%](https://www.pangram.com/history/37cfc833-65e5-4afa-b363-6545674ec79e) |
| H08 nature in cities | [100%](https://www.pangram.com/history/e706a4cb-1d40-4eb2-97ce-614b9bf32fba) | [88%](https://www.pangram.com/history/a039dfd9-eb7f-429b-8757-1281af66e47e) |  | [58%](https://www.pangram.com/history/93f455fc-0b8b-4f79-ad16-e6ea7371c7fd) |
| H09 cover letter | [70%](https://www.pangram.com/history/2ed2b7db-4cfc-40db-97f7-34c71ef31245) | [36%](https://www.pangram.com/history/fe06d77a-e655-42a3-aa0f-0ec93e6f2652) |  | [62%](https://www.pangram.com/history/7e0f9f65-33d6-4e05-901f-9fc304fb863c) |
| H10 flying with a toddler | [100%](https://www.pangram.com/history/da988853-2e49-4e9e-93e9-ea3c8b80ea98) | [74%](https://www.pangram.com/history/71afa509-76cd-4da0-a7d1-e6e1346a87be) |  | [29%](https://www.pangram.com/history/38de92be-b799-4231-98a0-e00c3330c1d5) |
| H11 inflation | [100%](https://www.pangram.com/history/ed5a525b-e936-466e-bbc6-4f04b0f5483e) | [100%](https://www.pangram.com/history/60012b51-be4c-450a-ac43-cd018f765645) |  | [86%](https://www.pangram.com/history/9c72d842-392c-433e-a7dd-b638de235804) |
| H12 solar panels | [100%](https://www.pangram.com/history/af045f23-33da-4b1a-baae-efda5964bec5) | [100%](https://www.pangram.com/history/e34c54cc-e75f-477b-a979-a4c824363c5c) |  | [49%](https://www.pangram.com/history/e9e71e2d-695b-4b6b-ad12-7dc8d41d5957) |
| K01 school uniforms | [89%](https://www.pangram.com/history/a299528c-e9d4-4b99-8d64-1e599330c1c1) | [80%](https://www.pangram.com/history/294e6a0d-e966-4d05-8efc-4dd5816e70b9) | [67%](https://www.pangram.com/history/b25ac21b-d617-4f5a-b17c-bda9585f50a9) | [77%](https://www.pangram.com/history/f383a37c-e04e-4e48-a0e0-e69728c056fa) |
| K02 composting in a flat | [41%](https://www.pangram.com/history/94160b95-22bf-4e11-a318-ca69e5d3881d) | [59%](https://www.pangram.com/history/3d9c7378-e19c-4186-aa9f-8275f720d719) | [91%](https://www.pangram.com/history/bc535086-8d7a-4aa2-8ebe-a669f7ab9270) | [68%](https://www.pangram.com/history/f0c14d23-cf36-48f2-b22b-96e8ed993fa9) |
| K03 history of coffee | [100%](https://www.pangram.com/history/72759634-00d2-40cb-a8be-3335831ad0e2) | [64%](https://www.pangram.com/history/25863878-204c-41ec-b1ba-cf1761bf03fe) | [100%](https://www.pangram.com/history/89387bf0-ded4-4d2f-85fa-15b68700be78) | [100%](https://www.pangram.com/history/26169f34-7787-45e5-b6ae-48402bced76d) |
| K04 late payers | [60%](https://www.pangram.com/history/0523db82-c079-428d-b857-85194fdf569e) | [50%](https://www.pangram.com/history/ee55a675-9017-4055-aede-4f1ac4a4c715) | [100%](https://www.pangram.com/history/97bdf36f-c371-4eae-b421-0822ab690866) | [25%](https://www.pangram.com/history/f1d3c79b-93e8-44d3-9a28-7384e552bf00) |
| K05 teenagers and sleep | [100%](https://www.pangram.com/history/5260715f-f805-4362-82f7-49de8e523d95) | [100%](https://www.pangram.com/history/b76bcbe7-045e-4425-aeda-5c6a4eb45a97) | [100%](https://www.pangram.com/history/da3ea613-ed9a-413b-9ae0-5dc53cc1b373) | [100%](https://www.pangram.com/history/0f332805-dc57-452c-b2da-aa4e3d56b887) |
| K06 e-reader or book | [100%](https://www.pangram.com/history/87926a59-5965-4c4f-a44a-240779490596) | [100%](https://www.pangram.com/history/c8c3a99c-c5ff-4be9-93b3-c31b73887471) | [87%](https://www.pangram.com/history/f50eeb4d-c5a7-4802-9c8e-77fa0371e9fc) | [52%](https://www.pangram.com/history/5a8c35a5-5b2d-465d-9edc-33d593d146db) |
| K07 giving feedback | [83%](https://www.pangram.com/history/d9ecc490-c4a5-4dc0-9b47-5d7083706fa7) | [62%](https://www.pangram.com/history/fa5d22a5-9e8a-41f1-b3bc-4b80bbfa1753) | [95%](https://www.pangram.com/history/413d9731-9847-4a4d-a7cb-726e5a9a9bc5) | [48%](https://www.pangram.com/history/0b7484e3-ecc8-4342-944d-91a82395e276) |
| K08 testing a vaccine | [100%](https://www.pangram.com/history/564c2423-3bba-46dd-8a99-7b1619773628) | [100%](https://www.pangram.com/history/1d46d808-cf08-48b1-86eb-b312bd06adb7) | [100%](https://www.pangram.com/history/250b7344-b7e4-484d-99af-305fa9fa20fd) | [100%](https://www.pangram.com/history/7dffb6a7-928e-4ef1-8d1f-3807b9fc6c9e) |
| K09 friendship online | [100%](https://www.pangram.com/history/163e5eee-2e71-4fa8-8175-dd8d6809e22d) | [100%](https://www.pangram.com/history/84931b2b-ea67-42f5-8cb3-913014412d05) | [53%](https://www.pangram.com/history/8c91341d-b413-4196-960b-722d091c25ad) | [45%](https://www.pangram.com/history/f43eb272-bb9e-41fb-bf06-3de3e1f31e01) |
| K10 weekend in Lisbon | [49%](https://www.pangram.com/history/12d16f12-9876-43e9-9dda-4833a2884c9e) | [39%](https://www.pangram.com/history/555d995d-7f0e-498e-8dd7-5b6ebe64d7c2) | [46%](https://www.pangram.com/history/3e2bed61-e1cb-4674-afce-1d4e6847c1c1) | [53%](https://www.pangram.com/history/f376ef10-3d23-4821-b027-fb8ae8cbb5f7) |
| K11 balcony tomatoes | [88%](https://www.pangram.com/history/cc52c77f-c188-4b0a-ab83-89217e99fcb9) | [78%](https://www.pangram.com/history/17b64b6b-bab0-465e-9e4d-3057ef5a46f8) | [56%](https://www.pangram.com/history/22f150da-e918-43f4-a604-fb99083e601c) | [64%](https://www.pangram.com/history/6c500d20-a272-439a-a2ee-f40d0be34e3f) |
| K12 credit scores | [72%](https://www.pangram.com/history/8b43ddf7-f8d5-4507-830b-640ecca95e04) | [70%](https://www.pangram.com/history/2c19ac4a-2db8-43b9-beab-79d4129036ec) | [100%](https://www.pangram.com/history/4f8c3d59-731f-4e95-a848-cf360e1a69a7) | [100%](https://www.pangram.com/history/c36af1b9-dee3-4a33-b9a6-2e2eadf8eb2b) |
| **fully Human** | **13 of 24** (87%) | **11 of 24** (79%) | 5 of 12 (83%) | 5 of 24 (61%) |

- H01 to H12 against the writer before (n16, last night): 8 of 12 and 91% now, 7 of 12 and 86% then.
- **The loop costs little** (one text up, three down) and halves what is made up. Paragraphs the writer revised aren't marked more often than those he left as they were (19% against 30%).
- **Keeping the facts costs nothing.** The planner had also cut figures and names as commonplace (Lisbon's daily budget, the drug agencies). The new plan cuts only what every reader knows, repeats and announcements, and lets side facts go along with their neighbour in one clause: 5 of 12 and 82%, against 5 of 12 and 83% with twice as much cut, at the same length.
- **The last version was a step back.** Three things were changed at once (the draft's mistakes put right first, parts of about 300 words, free word choice instead of the likelier words only). Pangram calls most of it "humanized". The first writings of short parts with and without free word choice are kept (`loop29/units95-n.json`, `units95-w.json`), so the culprit can be found with one reading each. Free word choice also makes more slips and odd words.
- **The end of a text reads more like AI than its beginning, in every version:** 6% of the first fifth is marked and 28% of the last (after the loop 10% and 35%). Short parts, each written alone, don't change that. So it isn't the writer tiring; either the later points are of another kind (tips, warnings, prices) or Pangram judges what stands late differently. A cheap test: the same text with its parts in another order (`where97.py`).

**4. Reading the draft first** (`draft93.py`, what Joel asked for on 28 December at 21:53). GPT read 36 drafts for what is contradictory, confusing, badly, under- or overexplained: 121 places that the draft itself or common knowledge settles, and **14 questions only the author can answer**, each with two or three suggestions and never a made-up fact in them. It finds real mistakes: the Lisbon draft promises 60 to 80 euros while its own table adds up to 85; the cover-letter guide asks for 250 words and its own example has 160. In `loop29/` and `draft-questions93.json`.

**5. Moving paragraphs** (`order93.py`). The writer sees only the passage he revises, so the editor moves whole paragraphs himself, each move with its reason: 24 moves in 17 of 24 texts.

**An example to read:** [renting or buying](example-renting-or-buying-2.md), with every note of the editor, what the writer made of it, and what is still wrong.

**What is left of the errors.** Four statements a text aren't in the draft, but many are harmless ("the queue can be very long"). Six say something else, mostly in shades ("could take years" became "takes time").

**Next**
1. Find the culprit of the last version: one reading each of the two kept first writings.
2. The end of the texts: the same text with its parts in another order.
3. Spelling mistakes and odd words: the editor was told to leave tone alone and lets them pass.
4. An open editor that reads as well as GPT isn't needed for the product, but the rounds should become fewer: two readings in the first round.

Machine: $7.66, given back at 04:30. No machine is rented. Pangram: 1,231 credits, 12 left. n22 is on the laptop's HDD (`claude-train/late29/n22`).

## 29 December, 09:20: what Pangram marks is advice, and our writer had hardly ever seen any

Joel loaded 3,000 credits at 08:32. Two tests (`checks117.json`, `checks118.json`), then a count.

**1. Is it the place or the part?** The same words with the last part put first.

| | before | last part first |
|---|---|---|
| H07 bakery's social media, part 3 first | 79% | [93%](https://www.pangram.com/history/15adb32a-857f-45e8-bd80-93b5ab1af343) |
| K07 giving feedback, part 2 first | 83% | [85%](https://www.pangram.com/history/87d807ca-a3f4-49f1-9815-d9b4ff617780) |
| K10 Lisbon, part 2 first | 49% | [39%](https://www.pangram.com/history/f7d933a9-6060-437e-be6c-6b4b6c644550) |
| K11 tomatoes, part 2 first | 88% | [100%](https://www.pangram.com/history/0e98f681-e2ff-4939-9b15-3abc66c897ae) |
| K12 credit scores, part 2 first | 72% | [71%](https://www.pangram.com/history/77b90d54-f7ae-4547-9c6b-2c555ce8c2bf) |
| K09 friendship, harder cut, part 2 first | 53% | [46%](https://www.pangram.com/history/9c14fab7-377f-444d-8f3d-d549b2250162) |
| K10 Lisbon, harder cut, part 3 first | 46% | [12%](https://www.pangram.com/history/6e09579d-1eb7-4c3a-a184-ed26c49ce0f9) |
| K11 tomatoes, harder cut, part 3 first | 56% | [53%](https://www.pangram.com/history/70174a4e-508c-4ac9-a012-63d0acd4c5ec) |
| H08 nature in cities (control) | 100% | [93%](https://www.pangram.com/history/b4da2071-b917-4aae-a4e2-787dac0843cf) |
| H11 inflation (control) | 100% | [100%](https://www.pangram.com/history/b3caf138-abcd-4f73-a8a2-f69318adc760) |
| H12 solar panels (control) | 100% | [100%](https://www.pangram.com/history/b4a49d1e-0609-4034-b797-f42beef7b503) |
| K08 testing a vaccine (control) | 100% | [100%](https://www.pangram.com/history/738a7508-7e01-4e9c-a7bb-cc196ba1572d) |

In six of the eight texts the mark goes along with the part; only the bakery's and one tomato part come out better in front. So the later parts are of another kind.

**2. What kind?** Every paragraph of the 60 first writings read so far, sorted by Haiku (`kind99.py`):

| what the paragraph does | words | marked as AI |
|---|---|---|
| explains how or why | 23,735 | 10% |
| tells a story, history | 6,283 | 9% |
| argues, weighs | 7,096 | 14% |
| gives prices, places, options | 2,634 | 28% |
| **tells the reader what to do** | **36,833** | **26%** |

With the best plan (long parts, `checks113.json`) it is 23% for advice against 3% for explaining and 5% for arguing. And advice makes up a third of the beginning of a text and 60% of its end, which is why the ends look worse. The electricity bill is 92% advice and 65% marked.

**3. Why?** Of the 6,045 articles the writer learned from, about 500 (8%) were advice. It was our own filter: `gather.py` only took running prose with long paragraphs, so everything with short paragraphs, headings and lists fell out, and that is how people write advice. More than half of what users ask for is advice.

**4. Short parts are no help** (`checks117.json`: the corrected plan in parts of about 300 words, likelier words only): 9 of 24, 77%, against 13 of 24 and 87% in long parts. H01 [100%](https://www.pangram.com/history/dbd2690c-fa7c-486b-ae3f-8f4cb88efb24), H02 [81%](https://www.pangram.com/history/479fc118-c8d9-4cef-b3a9-98a9cf6cf79e), H03 [95%](https://www.pangram.com/history/95a9951c-c3ee-40d3-8a6b-4da10f7b4de5), H04 [74%](https://www.pangram.com/history/3f7c2d51-fa15-4de8-ae23-aeef5ad324ed), H05 [100%](https://www.pangram.com/history/f65bfe1d-4e29-4fa0-aa11-6b274e44be26), H06 [20%](https://www.pangram.com/history/38342a87-cf46-4951-9208-b6d0e8adce38), H07 [54%](https://www.pangram.com/history/5dcf2db3-acba-4b4a-9df8-82d511d91a94), H08 [100%](https://www.pangram.com/history/f645e204-8146-4747-8ea8-5c9eda0cad2d), H09 [39%](https://www.pangram.com/history/07d0e833-e09c-41f5-b8bb-d8a3730995c0), H10 [60%](https://www.pangram.com/history/3ca3e470-fdca-4b38-bc4a-b1ded9d5fca8), H11 [90%](https://www.pangram.com/history/1e6eda02-05ae-4b55-8c86-9bc3ae8dfbc6), H12 [100%](https://www.pangram.com/history/6f5bba39-edf0-4c42-9e11-a55ddd95c39e), K01 [100%](https://www.pangram.com/history/84a45581-9c2c-4a46-9094-420515603973), K02 [86%](https://www.pangram.com/history/e95c8ddd-eef3-4fb5-9734-267e3dceb0a6), K03 [100%](https://www.pangram.com/history/583676bb-5161-41d2-b394-488532ab7f5a), K04 [60%](https://www.pangram.com/history/04c81105-7950-41d1-8217-c286bb1971d8), K05 [100%](https://www.pangram.com/history/43214922-5848-44a1-be52-18ab544fbf6a), K06 [48%](https://www.pangram.com/history/e855de54-0c8f-4f47-976d-a7ef54b3b18b), K07 [84%](https://www.pangram.com/history/528888e0-b265-44cb-8b22-d1129c3e04a7), K08 [100%](https://www.pangram.com/history/ed34e0b3-879f-4f3f-b3d0-f0cd2139c410), K09 [61%](https://www.pangram.com/history/062ee5fe-ed6f-41e4-a524-721988f28fda), K10 [55%](https://www.pangram.com/history/4cb5112b-f9b9-4551-8a9a-a9804fe880e6), K11 [43%](https://www.pangram.com/history/fd6999ef-362f-409f-ac0b-5456d5d88e5c), K12 [100%](https://www.pangram.com/history/a084fa3c-8453-4ddd-b61b-b475b6ec2a4c). So of last night's step back, about 10 points come from the corrected plan and the short parts, and about 16 more from the free word choice and what followed. Long parts and the likelier words stay.

**5. Running now** (`job100/`): the writer learns advice by people. Sources that may be used: Stack Exchange answers on everyday things (cooking, money, parenting, travel, gardening, work, home; CC BY-SA, before November 2022, well liked, readable without the question), openly licensed blogs, United States federal sites and the NHS (public domain, Open Government Licence). The open model picks the clear ones and takes the notes. The test is the same 24 plans as last night, one reading each: 13 of 24 is the mark to beat.


## 29 December, 13:47: with advice in its training the writer gets 15 of 24, but it writes less clearly

Written by the RSI watcher from Pangram's history and the laptop's logs; the lane's own session has been quiet since 12:49. One reading a text throughout.

**1. The 24 plans, writer n23** (`checks119.json`): **15 of 24 fully Human, 90% on average.** The mark was 13 and 87%. Two texts more is within chance. The hard ones stay: H06 electricity 17%, H07 54%, K10 Lisbon 54%, H10 77%, H09 83%.

**2. Clearness goes down** (`rate122.py`, Haiku, 72 ratings each):

| | clear (of 10) | senseless | invented | wrong |
|---|---|---|---|---|
| last night's writer (n22) | 6.9 | 0.9 | 2.0 | 0.5 |
| n22 after the loop | **7.6** | **0.3** | **0.8** | **0.2** |
| new writer (n23) | 5.6 | 2.0 | 2.3 | 0.8 |
| n23, uneven plans | 4.9 | 2.7 | 2.8 | 1.2 |

So the new writer isn't better as a whole: a little more often Human, clearly harder to read.

**3. Five tip drafts, five ways** (`checks120.json`: H06, H07, H09, H10, K10), fully Human of 5 and average: the same plan again 0, 74%; 60 words a point 1, 77%; uneven plan **4, 86%**; light voice 2, 74%; all words allowed 1, 43%.

**4. Uneven plans for all 24** (`checks121.json`): 14 of 24, 83%. The 4 of 5 did not repeat: the same five drafts now give 1 of 5, 61%. It was chance, and these texts are the least clear. Uneven plans are dropped.

**5. Narrower word choice, the nine worst** (`checks122.json`; n23 as it was: 2 of 9, 75%): p85 2 of 9, 74%; m10 0 of 9, 43%. No gain.

**6. The writer on people's points** (`checks123.json`): **22 of 22 texts 100% Human**, 13 with the notes as in training and 9 with one note for 18 words, as for AI drafts. The same writer on AI drafts: 15 of 24. The points or how they hang together make the difference, not the writer. (Subjects and lengths differ too: these average 640 words, the drafts about 1,300.)

**7. The draft's points linked as a person links them** (`plan108.py`, `checks124.json`, read 13:44 to 13:46): **1 of 9 fully Human, 52%**, against 2 of 9 and 75% for the same nine unlinked. H06 [100%](https://www.pangram.com/history/b32b8962-dc78-4512-9392-ed123ebb8888), H07 [12%](https://www.pangram.com/history/92efa1f5-2e82-4f8f-b0b7-f4add2aadff8), H09 [66%](https://www.pangram.com/history/7eb440fc-c735-4031-91d5-ed202db6951e), H10 [64%](https://www.pangram.com/history/87a8474d-e38d-4b65-a632-de09bf2d1619), K04 [87%](https://www.pangram.com/history/a88c06e8-311d-4a3d-8813-5f918121ccdb), K07 [33%](https://www.pangram.com/history/eecd0bca-196a-4752-86df-bc15d96431cf), K09 [90%](https://www.pangram.com/history/b75f8d33-9332-4dd9-bb4b-e202a65fa77e), K10 [8%](https://www.pangram.com/history/a4e420b8-d83c-446d-bdbf-db1ff81dc1b5), K11 [12%](https://www.pangram.com/history/7310d691-1264-40cb-9667-e35ceb32a711). Letting a model link the points doesn't help. What people's points have isn't links that a model can add afterwards.

**8. The loop on n23's 24 texts** (`loop3.log` on the laptop, 12:49), statements a text over all 24: new 10.9 before, 3.5 after three rounds; changed 12.0 before, 6.3 after. The reading of these texts is planned in [PLAN-LOOP-n23.md](PLAN-LOOP-n23.md).

**Not settled:** the drafts' points are still partly cut before writing (4 to 28 a draft in the nine above). Joel's rule of 23 December, no fewer facts, isn't met by this.

**9. The loop's texts read (13:47 to 13:54, `checks125.json`, plan frozen first): 11 of 24 fully Human, 79% on average**, against 15 and 90% before the loop. By the plan (10 to 12) that is undecided: a cost like last night's (13 to 11). So the new writer ends where the old one did after the loop. H01 [100%](https://www.pangram.com/history/7e9f2a40-8128-463f-994e-a76c7ec01778), H02 [100%](https://www.pangram.com/history/4f66331a-2022-416c-a1c4-a5f947e9014c), H03 [100%](https://www.pangram.com/history/1a0c76a4-f5c0-43b7-9846-8a2985174e22), H04 [0%](https://www.pangram.com/history/2536ad5e-562b-4934-a1b7-481f51a57e53), H05 [100%](https://www.pangram.com/history/160abafc-f447-4cef-8dc0-22ab01942dfd), H06 [30%](https://www.pangram.com/history/3e2a9d42-eaff-46b8-9a06-807fce435ad4), H07 [71%](https://www.pangram.com/history/0be045dd-c6ea-4924-aad2-029e4c1c967e), H08 [100%](https://www.pangram.com/history/30124150-479a-4481-a813-f872a3611d68), H09 [51%](https://www.pangram.com/history/b1370ef0-6b3c-4d15-95d1-cdfd8f64ef2f), H10 [45%](https://www.pangram.com/history/382ea4d0-54a9-428c-acb0-1aec0979ceb7), H11 [100%](https://www.pangram.com/history/ac2fbb9d-0ed4-44e7-a8c7-4b15c5f0a56f), H12 [100%](https://www.pangram.com/history/5908d810-1177-441c-b9e3-313e19bc91eb), K01 [93%](https://www.pangram.com/history/c0f120dc-be98-4982-b6ad-cb96ab98080f), K02 [50%](https://www.pangram.com/history/957a8e9b-c374-4caf-b00b-ad8c5f784c98), K03 [81%](https://www.pangram.com/history/2c203ac5-9551-43a9-ac18-f0899f518749), K04 [100%](https://www.pangram.com/history/83361e6e-9c91-43d0-8c44-aed6e4a5b6ee), K05 [93%](https://www.pangram.com/history/85a33266-68e6-4cad-bd77-9b9382fdd15e), K06 [100%](https://www.pangram.com/history/e6e64682-15c9-4638-9137-e3e5ca5937af), K07 [88%](https://www.pangram.com/history/114b60da-6fb8-4937-a9fe-b439d7b6c1db), K08 [100%](https://www.pangram.com/history/de3991fc-da4a-4af9-8d9c-0963423ff91b), K09 [64%](https://www.pangram.com/history/c616136a-6656-40eb-a955-1585f99cadab), K10 [38%](https://www.pangram.com/history/7f09a664-5a03-49f9-bdcd-af43dd5f9c47), K11 [88%](https://www.pangram.com/history/5b44b8be-3a71-41c4-b262-0f6e7900ee44), K12 [100%](https://www.pangram.com/history/991366f3-c423-43bc-a49b-4f4ae2f68a50).

24 checks, 299 credits; 405 left on this account.

**State at 13:55 UTC, for whoever goes on:** the machine of `run100` is still rented ($1.43 an hour, $7.18 at 13:47) and waits with n23 loaded; it gives itself back at about 22:26 UTC. n23 is on the HDD (`claude-train/late29/n23`); the watcher didn't compare its checksum with the machine's. Nothing is running or being read.

**Proposed next (not started):** the 22 of 22 say the points decide, and linking them afterwards fails. The cheapest clean test is the crossing: the same subject and the same length, once with a person's points and once with a model's, both written by n22, the clearer writer. Item 6 compared different subjects and lengths, so it doesn't settle this yet.

**State at 14:58 UTC, 29 Dec (RSI watcher), replaces the two paragraphs above:** the machine of `run100` is gone: its guard gave it back at 14:13 UTC after 90 idle minutes, about $7.79 in all. n22 and n23 are home on the HDD (`claude-train/late29/`). **The crossing is ready to write:** [plan, frozen](PLAN-CROSSING.md), prepared by `plan126.py`. The 26 prompts are in `run3/job100/gen126.json` on Joel's laptop (SHA-256 `ece188cddebae503c832b9f77681c62192629af947fe76143f58d8b45c34f015`), not here because some of the people's articles carry no licence. Checked: arm P is letter for letter `gen107.json`; request, settings and words asked are the same in both arms; the model's texts are 0 to 14% longer than the people's, the notes within a quarter. Nothing is written or read yet. **Next:** a rented machine with n22 merged writes them (8 tries each), `near94.py` chooses by length, then at most 26 checks. It waits for a yes to the rental, or for this lane's own session.

**Found on the way:** Codex loads Joel's `~/.codex/AGENTS.md` even in the scripts' plain calls (five of the seven GPT articles made today began with a date stamp). GPT texts made through `ccheck.py` are therefore not plain model texts. The default model in `fresh60.py`, `gpt-6.3`, is refused on his plan.

## 29 December, 16:45: the writer passes everything when the points are a person's; the AI draft's points are what gets caught

**1. The writer who has learned advice (n23) is better, a little.** 2,407 pieces of advice were good enough (`job100/`). The same 24 plans as last night, one reading each: 15 of 24 fully Human and 90% on average, against 13 of 24 and 87% before (`checks119.json`). What explains is marked at 1% now (3% before), advice at 18% (23% before).

**2. The loop holds the facts here too.** Three rounds with GPT as editor: 3.4 statements a text that aren't in the draft (10.9 before), 6.3 that say something else (12.0), 1.2 missing (3.1). These finished texts (`checks125.json`) haven't been read by Pangram yet.

**3. Nine drafts of advice keep failing with every writer.** What we tried on them:

| draft | n23, plan as before | uneven plan | likelier words only (0.85) | rare words cut (min 0.1) | linked points |
|---|---|---|---|---|---|
| H01 | [100%](https://www.pangram.com/history/7f9aa5d1-e892-45a8-b27c-47214593f61b) | [100%](https://www.pangram.com/history/1a6f608b-8bbe-4abe-b62c-25f036edc604) |  |  |  |
| H02 | [100%](https://www.pangram.com/history/8f798f62-a27e-4d87-b97e-e271d126ae55) | [100%](https://www.pangram.com/history/ff822c56-7bad-4c44-a1cd-911c1f5fc626) |  |  |  |
| H03 | [100%](https://www.pangram.com/history/ab7cf739-a1b9-480d-9811-ef6417e32c7d) | [73%](https://www.pangram.com/history/03d4acb5-25d2-4bab-a236-92652019ea8d) |  |  |  |
| H04 | [94%](https://www.pangram.com/history/b000eca3-e3fe-4232-9fac-fb14719d04dd) | [100%](https://www.pangram.com/history/69b354b3-8aac-4cb8-b65c-f21e049735b6) |  |  |  |
| H05 | [100%](https://www.pangram.com/history/a9e41e92-a03a-44d0-a80f-8343f462c067) | [100%](https://www.pangram.com/history/99e3995d-0d28-49d6-b30a-e19949085fcf) |  |  |  |
| H06 | [17%](https://www.pangram.com/history/9d740dea-266e-476e-b4fb-de90666ef789) | [100%](https://www.pangram.com/history/e59591cf-0e16-4000-bf12-5dd87b0b4e28) | [50%](https://www.pangram.com/history/25649e97-b0b8-4575-9cd9-53b6527fb9d4) | [0%](https://www.pangram.com/history/7c6c8679-3e7b-462f-ae69-aa6f051e3cb6) | [100%](https://www.pangram.com/history/f61a8f63-9414-45be-b9bb-51d14995e988) |
| H07 | [54%](https://www.pangram.com/history/aaab3eda-2a71-4640-8ed5-70edf18b2f1c) | [64%](https://www.pangram.com/history/ad0d2ad5-7c1d-44b7-9c1c-f14b800895b5) | [92%](https://www.pangram.com/history/61490c89-9947-4be6-bb13-da2ad4df122b) | [46%](https://www.pangram.com/history/6cc32c06-d5d5-483e-9250-0caed88213a3) | [12%](https://www.pangram.com/history/c57e9bb0-12cf-4348-a349-6f31fcbfb38e) |
| H08 | [100%](https://www.pangram.com/history/54b0a9c2-6fbc-457a-8b25-5068f0ef61c4) | [100%](https://www.pangram.com/history/8534a67f-a7e3-453f-a9c7-b9420e34ca80) |  |  |  |
| H09 | [83%](https://www.pangram.com/history/f881cfa8-e302-4550-ada8-78f3457cc85e) | [64%](https://www.pangram.com/history/1c25ee39-d37d-4bed-b308-f80d478cc096) | [90%](https://www.pangram.com/history/79ae084e-b1e2-4e47-83c2-2dad484738b0) | [9%](https://www.pangram.com/history/7491fc7e-cd85-4208-a35f-2e96834a6f6d) | [66%](https://www.pangram.com/history/ff07ba9d-5dfc-42b5-bca5-2c81f85745c7) |
| H10 | [77%](https://www.pangram.com/history/8b52d80c-ca06-4ba6-8f57-97d541521144) | [62%](https://www.pangram.com/history/45a17838-7991-410f-a6b4-e66c438f4b44) | [100%](https://www.pangram.com/history/eed315b6-100b-4669-8810-46e7b77d0cda) | [59%](https://www.pangram.com/history/83f4bf2f-2e1b-4c7a-a383-8168eb2f7be3) | [64%](https://www.pangram.com/history/5cf3133e-08bb-404f-936f-f8d1cae8980e) |
| H11 | [100%](https://www.pangram.com/history/9a5ee776-e2b4-404d-b23c-ef9f6cc606b9) | [100%](https://www.pangram.com/history/843e64d1-975e-4587-a672-d5bf2efde2de) |  |  |  |
| H12 | [100%](https://www.pangram.com/history/a306fa6a-1707-4b46-9179-e305ad57a0ae) | [100%](https://www.pangram.com/history/949a8ed3-5158-42c4-89c8-da932d4c26c1) |  |  |  |
| K01 | [100%](https://www.pangram.com/history/ee35658f-7391-4a42-92db-addb00e64470) | [100%](https://www.pangram.com/history/ad7baee9-28f6-4856-a9ff-65af1335136d) |  |  |  |
| K02 | [100%](https://www.pangram.com/history/030aa55b-df23-4b28-b0b8-61b6a20e1e3b) | [100%](https://www.pangram.com/history/4a7abad1-8a5a-4a8a-afe7-e21c93979c58) |  |  |  |
| K03 | [88%](https://www.pangram.com/history/b76e086f-b139-4492-9ae3-de49ed1df27e) | [100%](https://www.pangram.com/history/b422a43a-45d2-4ff5-b1e2-66c29a322bb3) |  |  |  |
| K04 | [100%](https://www.pangram.com/history/ffed3f79-c564-4435-9ad0-86cd3f62ad0d) | [26%](https://www.pangram.com/history/d53858dd-f40e-4665-896f-5542d1000f89) | [100%](https://www.pangram.com/history/5f9da72d-2cc2-47b6-902d-75ca8d9723df) | [87%](https://www.pangram.com/history/364f0ac3-c0d6-4284-baf6-0567e65a778d) | [87%](https://www.pangram.com/history/99aa36c9-e68f-4028-8817-3c4c6e7fd903) |
| K05 | [100%](https://www.pangram.com/history/5c25d9cf-6e28-4194-9dc7-c2ef03d945a0) | [100%](https://www.pangram.com/history/e2ae7ef4-3f42-4741-bf63-06f016e15da9) |  |  |  |
| K06 | [100%](https://www.pangram.com/history/6f920a23-b873-44d9-939a-f0683c1cca4d) | [100%](https://www.pangram.com/history/0b27d28e-bd1a-4d95-a345-b24cabddd8d1) |  |  |  |
| K07 | [88%](https://www.pangram.com/history/4162b6bf-4574-494d-b9b9-a519e936d93a) | [92%](https://www.pangram.com/history/1e883809-911e-4c37-aee4-a2098c761da1) | [65%](https://www.pangram.com/history/6d573431-566c-44f1-9301-8538579aed45) | [37%](https://www.pangram.com/history/5b84b4e5-fb37-4e69-8298-1e1218dc1ba5) | [33%](https://www.pangram.com/history/96e5e013-5c3a-4a5a-a524-364d6a615df0) |
| K08 | [100%](https://www.pangram.com/history/a20ef592-0c7b-40ec-856f-d6d0cb47fe04) | [100%](https://www.pangram.com/history/a09ea52a-b439-4c0e-a014-fd59d2a885b7) |  |  |  |
| K09 | [98%](https://www.pangram.com/history/557045fb-5c14-46a1-b18a-b74037233416) | [64%](https://www.pangram.com/history/c98b21ce-e841-48ae-a6f0-3cce924e4f81) | [43%](https://www.pangram.com/history/165ec0d5-71e5-4f08-b8fb-77deed2213bc) | [61%](https://www.pangram.com/history/5e8e72e1-2945-4960-868d-2e45d971a82e) | [90%](https://www.pangram.com/history/1e9f547b-1e32-4c10-ba98-465a63277d74) |
| K10 | [54%](https://www.pangram.com/history/fcb1b7fa-0ddf-4f5c-9bbf-b687c7a8027a) | [15%](https://www.pangram.com/history/5cbf1080-4890-49b1-8953-30d5e1af7ecd) | [26%](https://www.pangram.com/history/72170175-11d6-497e-b5a6-fd3b7ff1c220) | [14%](https://www.pangram.com/history/6b41cb98-83d6-453f-ad82-260f7d11c41b) | [8%](https://www.pangram.com/history/8e027d24-d7e9-4cc1-a6a7-b614cccf1c8e) |
| K11 | [100%](https://www.pangram.com/history/ecb365ca-2b57-4824-bc9a-5531f3f8e89e) | [38%](https://www.pangram.com/history/a6d6c2ff-37f2-4018-999c-eae59f139e80) | [99%](https://www.pangram.com/history/d705ef62-0f63-4f68-a79e-5ecc5fee05e2) | [70%](https://www.pangram.com/history/cc9ad908-fb65-4d72-96a6-2718c45b4774) | [12%](https://www.pangram.com/history/8729f069-7971-4f9f-b0b4-552e5fbb57b2) |
| K12 | [100%](https://www.pangram.com/history/f214f120-f3b1-4fd2-914e-e45d5df81829) | [90%](https://www.pangram.com/history/23af4dc1-c4e1-44e2-95a9-0092ce096eeb) |  |  |  |
| average of the nine | 75% | 58% | 74% | 43% | 52% |

- **The uneven plan** (what matters gets room, the rest goes along in groups) looked like the answer on five drafts (4 of 5, `checks120.json`). On all 24 it isn't: 14 of 24, 83% (`checks121.json`). Five texts are too few to conclude anything from.
- Word choice: 0.85 reads like 0.95, everything else is worse. Free word choice brought 43% on the five.
- **Linked points**: Claude turned the bare points into notes that hang together the way a person's do. The article on the electricity bill became far better to read and 100% Human; on average the readings fell.

**4. The test that shows where it comes from** (`checks123.json`). The same writer wrote 13 pieces of advice from the notes of people's articles he has never seen, on just as ordinary subjects: moving house, tax papers, recycling at the office, safe driving.

| | fully Human |
|---|---|
| people's points, as in training | **13 of 13** |
| people's points, put into the form we use for AI drafts (one note for 18 words, 36 words of room each) | **9 of 9** |
| AI drafts' points, all 24 | 15 of 24 |

moving house [100%](https://www.pangram.com/history/95596335-260f-4161-aa4f-64db83714296), stuffed meatballs [100%](https://www.pangram.com/history/20a7dfc2-800b-4ed4-a76b-6fe75d84c868), tax papers [100%](https://www.pangram.com/history/1ba16225-f6ae-4226-b9ad-8c9a17ad50d5), recycling at the office [100%](https://www.pangram.com/history/bbff3e1c-a109-4c9e-99b0-b8fb32277a16), safe driving [100%](https://www.pangram.com/history/7de0735c-811f-4f8f-ae6a-a6678b447b25), family reunion [100%](https://www.pangram.com/history/661d8417-c837-43a4-bf70-1b84309069a7), a sulking partner [100%](https://www.pangram.com/history/300118b1-92b0-4d59-b938-dd6eff5cf47f), who writes first [100%](https://www.pangram.com/history/ace36762-e5c2-430b-b904-baade731e614), teaching logic [100%](https://www.pangram.com/history/e9b94920-a1b4-4d16-bd8e-91b3a2be0014), trouble with an assistant [100%](https://www.pangram.com/history/82a3332d-0b77-40f5-bedc-cf4256d5fda5), problem sets [100%](https://www.pangram.com/history/230c6e5c-08a5-44ab-aa5f-8967f24ad36d), the next class wants the room [100%](https://www.pangram.com/history/631f163d-6528-4f1a-ba1d-8d583167f3bc), mosquitoes in the pool [100%](https://www.pangram.com/history/05059c04-a565-415a-8ad7-a8b9b9d935c4). In the form for AI drafts: stuffed meatballs [100%](https://www.pangram.com/history/45c2ecc8-b46e-4595-9c39-16317814a583), tax papers [100%](https://www.pangram.com/history/a2f2b89e-78e9-4d79-9a0c-556f9d254517), recycling at the office [100%](https://www.pangram.com/history/4235d266-3499-4ad5-85ec-002f275d9473), family reunion [100%](https://www.pangram.com/history/3c35e2c9-d1f9-4fac-8949-eaf5d4dba440), who writes first [100%](https://www.pangram.com/history/23650cc4-a206-4679-930f-73981c4bc399), teaching logic [100%](https://www.pangram.com/history/ff3c9aaf-1569-4890-8822-45fae4acdfa8), problem sets [100%](https://www.pangram.com/history/4ff66bc0-e6b1-4b10-aa34-03534769edfd), the next class wants the room [100%](https://www.pangram.com/history/e612eb4e-a4ba-42af-a68c-e9f1b66c033c), mosquitoes in the pool [100%](https://www.pangram.com/history/8c472653-67fe-4d88-b236-879b36e0cb28).

So our writer writes like a person. What Pangram still finds is what comes over from the draft with its points: either the ideas themselves or the way a machine puts them (complete, even, one neat piece of information after another). The linked notes speak for the second: the more of the machine's wording is in the notes, the worse the reading.

**5. Running now** (`job110/`, n23 goes on as n24). In training the notes came from people's texts, in use they come from a machine's draft. That gap can be closed: the open model writes the article a user would bring, from the points of a person's article; the notes are taken from that draft; the target stays the person's text. So the writer learns to get from a machine's points back to a person's text. First, though, n23 writes the 13 pieces once more by way of a draft from GPT or Claude (`plan110.py`): if they still pass, it is the ideas; if not, it is the way of putting them.


## 29 December, 16:36: the crossing. Same subjects, same lengths, same writer: 12 of 13 fully Human with a person's points, 4 of 13 with a model's

Written by the RSI watcher, with Joel's yes to one rental. [Plan, frozen first](PLAN-CROSSING.md); texts in `checks126.json`; writer n22, chosen by length only; Pangram 4.2, one reading each.

| subject | a person's points | a model's points |
|---|---|---|
| moving house | [100%](https://www.pangram.com/history/ba4d8f67-410c-4603-8b33-267073dfb811) | [54%](https://www.pangram.com/history/9ed314be-c333-4f50-8c3f-61b65d145743) |
| stuffed meatballs | [100%](https://www.pangram.com/history/538a0849-2a87-488f-8b58-2269eff89d39) | [73%](https://www.pangram.com/history/8ee2a0e3-6f38-49c0-abc5-f780002d2735) |
| tax papers | [100%](https://www.pangram.com/history/6384b94b-5cb7-4a3e-86be-0798ad1e303e) | [100%](https://www.pangram.com/history/cd48193a-7b0a-4161-81a2-b6769661f369) |
| recycling at the office | [100%](https://www.pangram.com/history/e5ca85b2-1ffe-4b10-9aef-0ba91a3c9773) | [43%](https://www.pangram.com/history/e4d28786-38f6-4c22-8390-71a58baa8bd5) |
| safe driving | [100%](https://www.pangram.com/history/20c44e9d-da2b-45f4-b06e-0572279851e0) | [84%](https://www.pangram.com/history/ffc2ea67-bd36-492a-ba06-010a3553f6bf) |
| family reunion | [100%](https://www.pangram.com/history/e80b4227-8355-486c-8dbb-117546fcf123) | [0%](https://www.pangram.com/history/a6cfd9f9-2388-41ac-9126-567b47292f01) |
| a sulking partner | [100%](https://www.pangram.com/history/e874d527-dd0c-4132-9e16-396c67bb4a20) | [95%](https://www.pangram.com/history/f1343273-0088-4191-b36f-41704f9a9247) |
| who writes first | [92%](https://www.pangram.com/history/8cf803cc-53d6-4644-aabf-6f78658762e9) | [15%](https://www.pangram.com/history/b62b59c1-9bc1-4f63-8aaa-adc46310b078) |
| teaching logic | [100%](https://www.pangram.com/history/4bd553f6-2159-4d75-8042-28b4c87dbc5d) | [100%](https://www.pangram.com/history/c93d5734-8065-49e0-8c6f-42bd98a92ca1) |
| trouble with an assistant | [100%](https://www.pangram.com/history/4aaa9f55-226a-47b0-bd9c-7dbe613f790e) | [100%](https://www.pangram.com/history/e72057eb-0fa5-4f53-b2ea-1355bdb093a7) |
| problem sets | [100%](https://www.pangram.com/history/59e51dab-4b00-404a-9ceb-807160ab732f) | [12%](https://www.pangram.com/history/30aaa720-36b3-422b-977a-9e11316f9154) |
| the next class wants the room | [100%](https://www.pangram.com/history/dc897b91-8fc0-43ab-b231-905e3bd59a99) | [100%](https://www.pangram.com/history/b58cf51f-7b61-4d7b-ad9f-2d35e3a5564d) |
| mosquitoes in the pool | [100%](https://www.pangram.com/history/b6917572-9964-41cb-87f0-1fa8e612e5f9) | [35%](https://www.pangram.com/history/dc3b71fb-a585-47e3-b34e-f681f5277dcb) |
| **fully Human / average** | **12 of 13 / 99%** | **4 of 13 / 62%** |

Pairs where only the person's side is fully Human: 8; only the model's: 0 (one-sided sign test p 0.004). **By the frozen rule the points decide.** Subject, length and writer are ruled out as the reason for the gap, and it shows with n22 as it did with n23.

- **Order of reading:** the model's 13 were read first, because the account held 268 credits and not 405. With 11 or more of them fully Human the answer would have been settled without the rest. The rule itself is unchanged.
- **What it doesn't show:** whether it is the ideas or the way a machine puts them. The `job110` test (a person's points by way of a machine's draft) asks exactly that; read the two together.
- **Limits:** all 13 model drafts are Claude Sonnet's. Two model texts carry remains of the draft's title or sponsor line ("Title: staying cool as group", "Sponsored by [Company Name]"), which may have cost them. The model's texts are 10% longer (12,484 words against 11,308), have 12.7 figures in 1,000 words against 4.8, and "I", "my" or "me" 5.2 times against 12.5. These are leads, not causes. Facts weren't checked here.
- **Cost:** one machine, about $0.40 (rented 16:08, back 16:26 UTC); 251 credits.

**17 credits are left on this account. `job110`'s 13 texts need about 115,** so they wait until Joel switches to an account with credits.

**Read twice by mistake:** the nine texts with linked points (`checks124.json`) were read by the watcher at 13:44 and again by the lane's session at 16:17 to 16:19 UTC, 137 credits. The nine readings were the same both times. Before sending, look at the newest commit on this branch.

## 29 December, 19:22: Joel's rules pass 4.2 when they are carried out. Two of his changes take a GPT paragraph from 100% AI to Human

Joel, 19:14: "My rules still pass pangram 4.2. gpt just forgot how to execute them." He sent a paragraph GPT had written with his rules and his own fix of it; GPT told him the fix held nothing but the rule of the curious reader, which it already had. Pangram 4.2, one reading each, 17 credits, 14 texts of 80 to 120 words (`checks135.json`, `checks136.json`, `chain135.py`).

| the dream paragraph | Pangram |
|---|---|
| as GPT wrote it | [100% AI, nearly all High](https://www.pangram.com/history/b6ebd572-47bc-475d-a3bb-6429bf2ff0b5) |
| with his opening sentence only | [100% AI, Low](https://www.pangram.com/history/fae22e94-cf64-4f9e-b005-ddf6f86b48f7) |
| with his ending only | [100% AI, Low](https://www.pangram.com/history/d59ec00e-7e46-43d4-857d-1c43d62f1de8) |
| **with both, the rest GPT's word for word** | [**100% Human**, four fifths High](https://www.pangram.com/history/d780d828-0caf-4e02-b338-703b287ff205) |
| his fix without the opening sentence | [100% Human, Low](https://www.pangram.com/history/828fc35d-f775-4bab-b019-0f3376939533) |
| **his fix** | [**100% Human, all High**](https://www.pangram.com/history/e2034c2e-a015-41d3-9016-7588b7d0e542) |
| GPT-6.2 with the rules in front of it | [100% AI](https://www.pangram.com/history/59f09976-f2c6-45b0-bb7f-46c00ba9965d) |
| GPT-6.2 with the rules carried out in writing first, two tries | [100% AI](https://www.pangram.com/history/183486c2-3ece-4e05-80d2-baea39172c38), [100% AI](https://www.pangram.com/history/356b5bb5-f86f-4d7f-87df-2501a793d4fa) |

Four other paragraphs (from Claude's drafts) done by GPT in the same way, rules carried out in writing: all [100%](https://www.pangram.com/history/35d9f41e-c40a-41d9-b76c-0b4eb822c7ff) [AI](https://www.pangram.com/history/03957fab-c01d-43cf-a09c-c93d11b96b66) [by](https://www.pangram.com/history/d8bfad11-5441-449c-85ce-c97fe3de2c99) [Pangram](https://www.pangram.com/history/c935151a-cd6d-4318-a846-fb9c8f2f454c); one with the rules only: [100% AI](https://www.pangram.com/history/c8ec61d8-405d-4a10-b8b5-8951fd0368d1).

**His two changes.** (1) A sentence in front that says why anybody asks this: "A question many people are curious about is synchronicities and how meaningful they really are." (2) The reason moves into the claim ("that type of uneventful result means you probably forgot most of those dreams"), and the last sentence, which had explained it afterwards, goes.

**What GPT did instead.** Its written steps are in `checks135-log.json`. At exactly these two places it says all is well: "The opening already gives the reader a reason to care", "The last sentence earns its place". It does ask the right question once ("leaves out what makes those dreams so easy to forget"). Then it writes the whole paragraph anew in short sentences and leaves nothing standing of what was fine.

**What this corrects.** [Wave 28](../writer-wave28-20261223/RESULTS.md) concluded that "sentences a general model writes don't pass, however good the brief", and I told Joel today that the rules no longer pass on 4.2. Both went too far: what failed every time is GPT rewriting a whole text by the rules. Here most of GPT's sentences stay as they were and the paragraph reads Human.

**What it doesn't show:** one paragraph, one reading each; Joel made the changes. GPT-6.2 was called through Codex, not in his own chats.

**What follows for the loop** (`chain131.py`): the editor writes the reader's questions down sentence by sentence, with this fix as the example, before he may send a paragraph back; notes at the two kinds of place he overlooks (why anyone should care; the reason that comes too late and the sentence after the end); everything else stays. 89 paragraphs, 165 notes, written by n24 next to the 89 of `rules131.py`. The set with the chain is read first (`PLAN-RULES-AS-EDITOR.md`, same marks: 9 of 13 or more works, 6 or fewer doesn't). After that the same directly on AI drafts, touching only the places named.


## 29 December, 20:00: an editor who doesn't see what Joel sees; a yardstick for that without credits; texts of n24 waiting

**1. A yardstick that costs nothing** (`bench137.py`). 81 drafts of a model's that Joel went over himself (joel-articles, his fixes for four articles), where he left some sentences as they were and changed others: 695 sentences, 279 changed. An editor gets the draft alone and says which sentences Joel changes, the worst first. AUC is the chance that a sentence he changed is ranked above one he left; 0.50 is guessing.

| the editor gets | GPT-6.2 | Claude Opus 5.6 | of the sentences marked, Joel changed |
|---|---|---|---|
| Joel's rules in eleven lines | 0.59 | | 41% |
| the reader chain in writing, with his fix of the dream paragraph | 0.51 | | 42% |
| eight of his other fixes, no rules | 0.64 | 0.66 | 48%, 51% |
| thirty of his other fixes with what he said about them | | 0.62 | 46% |
| marking everything | 0.50 | 0.50 | 40% |

For comparison, without any reading: the later a sentence stands in the paragraph, the likelier he changes it: 0.66. He changes 59% of the last sentences and 37% of the others.

So GPT with his rules marks most sentences and hits what he changes no better than chance; writing the reader's questions down first doesn't help it. Joel said it at 19:14 ("gpt just forgot how to execute them"), and it is more than forgetting: it carries the rules out and comes to other answers. His own fixes as examples help a little more than the rules do. That fits what he said early on: what helps is his rewrites, not the lessons drawn from them.

Limits: some of his changes are about facts or meaning, which nobody can foresee from the draft, so 1.00 can't be reached; how much can is unknown. The drafts come from guides about bad trips, the inner child, neuro de-armoring and Inner Signal, not from everyday advice. "Changed" means less than nine tenths of a sentence's words stand in one of his.

**2. Written and waiting for Pangram** (0 credits left; what each needs is about):

| file | what | credits |
|---|---|---|
| `checks131.json` | 13 texts of the crossing after the editor with the reader chain (51 of 89 paragraphs revised by n24) | 135 |
| `checks127.json` | a person's points by way of a machine's draft (n23) | 139 |
| `checks128.json` | model's points under few matters (n23) | 143 |
| `checks132.json` | model's points as they were (n24) | 147 |
| `checks133.json` | model's points under few matters (n24) | 137 |
| `checks134.json` | the 24 drafts, plan as before (n24) | 345 |
| `checks139.json` | openings of 13 AI drafts with only the marked places changed, and the same openings as they were | 78 |

`checks139.json` is weak already before the reading: of 43 paragraphs sent back the editor took only 16 revisions, and 95% of the words are still the draft's. The writer mostly changes too little for such notes, and sometimes writes something else altogether.

**3. n24** (learned from machine drafts; `claude-train/late29/n24` on the HDD, checksum compared) reads as clear as n23 on the same 13 sets of points (6.1 and 6.2 of 10, Haiku, 39 ratings each) but makes up more (1.9 a text against 0.9), claims more experiences of its own (1.3 against 0.1) and leaves more out (2.7 against 0.5). Unless Pangram shows a big gain, n23 stays.

**4. Machine:** given back at 19:40, $4.96 for `run110`.

**5. Next.** More examples and a bigger model don't bring it. So the open model learns the move itself, on people's texts, by undoing it: take a paragraph a person wrote, let the open model take out the sentence that says why anybody should care, or pull the reason out of its claim and hang it on behind, or round the paragraph off with a last sentence; the target is what the person wrote. No notes in the prompt, so it has to find the place itself. The yardstick above says for free whether it finds the places Joel changes; Pangram only after that.

## 29 December, 20:22: the training planned at 20:00 isn't started, because it failed on 27 December. An index of what has been tried

Before renting a machine for point 5 of 20:00 (people's paragraphs with Joel's move undone, the writer learns the way back) this file was searched. The same idea was trained on 27 December (06:15 to 08:00): 1,058 pairs, 0 of 17 fully Human, mean 8 to 9%, and the model made things up, because it had learned to add what the other side lacked. Nothing in tonight's plan would have changed that reason. So it isn't run. [TRIED.md](TRIED.md) now lists what has been tried, by question.

**Correction to 19:22.** That two changes were enough for the dream paragraph is the light end of what Joel does. In 130 of his recorded fixes the median share of his words that already stood in the draft (runs of three or more) is 44%; in the 48 where he says that the result reads human it is 21%, and his versions are a quarter longer. So an editor who touches only marked sentences can't be expected to do the same; most of the time he writes the place anew.

**The remaining arms of the yardstick** (81 fixes, `bench137.py`): rules and eight fixes together 0.59 (GPT-6.2) and 0.62 (Claude Sonnet), the reader chain with Claude Sonnet 0.57. Still nobody above "the later the likelier" (0.66).

**Next, when there are credits:** `checks131.json` (135), then the nine drafts of `checks119.json` that failed: only the marked sections written anew by n23, up to three tries a section, each read by itself, and the whole text once at the end (about 250 credits, a machine for about an hour, rented only then).


## 30 December, 01:00: Joel's rules as the editor change nothing in the count, the new plan is worse, writing only the marked places anew takes 15 of 24 to 20

Joel loaded 3,000 credits at 00:37 (a fresh account). Read so far: 1,048 credits.

**1. The reader chain as the editor's notes, our writer revises** (`checks131.json`, plan of 29 December, 18:32 and 19:21): before 4 of 13 fully Human, 62% on average; after **4 of 13, 62%**. By the frozen mark (6 or fewer) it doesn't help in this form. One text went from 84 to 100%, one from 100 to 89%, the rest stayed within ten points or fell by 15. That fits the free yardstick: the editor doesn't mark the places Joel would. The second set of notes (rules without the chain) isn't read: the same writer, the same editor, less chance.

**2. Few matters, each developed** (`plan113.py`, `plan114.py`, writer n23)

| texts | plan as before | few matters, developed |
|---|---|---|
| the 13 sets of model points of the crossing (`checks128.json`; before: n22) | 4 of 13, 62% | 6 of 13, 81% |
| the 24 drafts (`checks129.json`; before: n23) | **15 of 24, 90%** | **10 of 24, 85%** |

On the 24, where the writer is the same, it is worse. By the frozen marks no gain in either. Not adopted. The gain on the 13 may come from n23 alone; that isn't worth 138 credits any more.

**3. Pangram in the loop** (`swap137.py`): the nine of n23's 24 texts that weren't fully Human. Only the marked section is replaced by the next of the writer's other tries, or a marked end is cut; the rest stays word for word; one reading of the whole text a round.

| | fully Human of 24 | mean of all 24 | credits |
|---|---|---|---|
| first writing | 15 | 90% | |
| round 1 (`checks140.json`) | 19 | 94% | 137 |
| round 2 (`checks141.json`) | 20 | 97% | 88 |
| round 3 (`checks142.json`) | 20 | 97% | 74 |

What is left after round 3 (`win142.json`): H07 65%, H09 96%, K07 98%, K10 62%. So a third to a half of the stubborn ones get through a round at first, then it stops: the parts that stay marked stay marked whatever the try.

**This isn't good enough by itself.** These are first writings: 11.6 statements a text that aren't in the draft, 13.8 that say something else, 4.7 missing (nine texts, Claude Sonnet).

**4. Not read on purpose:** `checks127.json` (a person's points by way of a machine's draft): 26 December, 21:25 has the answer, 14 of 14 fully Human when a machine wrote a person's points up first. `checks132.json` to `checks134.json` (n24): the writer makes more up. `checks139.json` (only marked places in AI drafts changed): 95% of the words are the draft's.

## 30 December, 02:55: pass and be true at the same time: 19 of 24 fully Human, 97% on average, with 3 made-up statements a text in place of 11

Plan: `PLAN-PASS-AND-TRUE.md`; the last step `PLAN-SMALL-CHANGES.md`. All 24 drafts, writer n23, editor GPT-6.2, about 740 credits, machine $2.3.

| | fully Human of 24 | mean | made up | different | missing (a text) |
|---|---|---|---|---|---|
| first writing (`checks119.json`) | 15 | 90% | 10.9 | 12.0 | 3.1 |
| after the fact editor (`checks125.json`) | 11 | 79% | 3.4 | 6.3 | 1.2 |
| marked sections anew, each through the fact editor, round 1 (`checks144.json`) | 15 | 85% | | | |
| round 2 (`checks145.json`) | 18 | 89% | | | |
| round 3 (`checks146.json`) | 18 | 94% | **3.1** | **6.1** | **1.3** |
| small changes in the six that were left (`checks149.json`) | **19** | **97%** | not judged again | | |

So the two don't pull against each other when only the marked parts are written anew. By the frozen marks (20 or more with at most 5 made-up) the count after three rounds, 18, is **undecided**; the facts are well inside. The small changes weren't part of that plan and add one text. This is a count after four to six readings a stubborn text, with Pangram choosing, on drafts used since yesterday. It isn't a rate for new drafts.

**The last step, one small change at a time** (`small147.py`, `small148.py`, `checks148.json`, 137 credits). [What Joel did tonight](joel-steps-30.md) with four of our passages: one change, look, the next; most words stay. GPT names three places in a marked passage after three of his fixes; then the one sentence is changed.
- **Of the ten passages marked inside their texts seven read 100% Human alone.** The mark comes from what stands around them. So a marked part has to be read inside its text.
- Of the three that read AI alone two got a fully Human version from GPT's changes (three changes together: 0 to 100% twice; single ones: one of six), the third only from our writer's. By the frozen rule (half or more) it is kept, but three is a small number.
- Small changes can also turn a Human passage: the three together did it in two of seven.
- Put back into the six texts: all six went up (53 to 77, 69 to 74, 86 to 100, 87 to 87, 94 to 96, 81 to 84%), one is fully Human.
- GPT's notes and changes look like Joel's ("Start with the ones you use the most, since the longer you leave a light on, the more electricity you'll save"). Our writer hardly carries such notes out ("Do the ones that are used the most first!").

What is left: K10 77%, K02 74%, H09 87%, H07 96%, H06 84%. Readings: [H10 100%](https://www.pangram.com/history/bf99d245-3ad8-41f3-9cb7-31b85b23ffa2), [K10](https://www.pangram.com/history/f46faf05-8a90-48b3-959e-b50c99d6e735), [K02](https://www.pangram.com/history/f1bb19d7-6275-4512-8960-76764a2387b7), [H09](https://www.pangram.com/history/21f44235-210e-479f-bc74-fda2d617b171), [H07](https://www.pangram.com/history/455e803c-6ea8-40e3-b311-ddfc6d604113), [H06](https://www.pangram.com/history/477030f8-6856-4fab-b791-8501eca79885).

**Next:** the same way from beginning to end on drafts nobody has seen (twelve new ones), to get an honest rate, the number of readings and the price; the small changes read inside the text from the start.

## 30 December, 03:03: Joel's five fixes: Human alone, AI inside our texts

He sent back all five passages of `five-passages-to-fix.docx` with reasons and links (`joel-five-30.json`). All five read 100% Human alone (checked in the history). 133 credits for what follows; 706 left.

**My mistake first.** I chose the five by their marks inside the whole texts and never read them alone. Four of the five read Human alone **before** he touched them (`checks150.json`, `checks151.json`); only the toddler passage was AI. So his five fixes show one passage turned from AI to Human, not five.

| passage | ours, alone | his, alone | words, ours to his | his words in runs of 3 or more from ours |
|---|---|---|---|---|
| Renting or buying | Human | Human, High | 292 to 216 | 69% |
| Toddler | **AI, High** | Human, High | 237 to 256 | 44% |
| Lisbon | Human, High | Human, High | 202 to 195 | 92% |
| Bakery | Human, Low | Human, High (first sentence Medium) | 220 to 242 | 45% |
| Electricity | Human | Human, High (tiny Low places) | 231 to 221 | 67% |

**1. Put back into their texts his versions read AI too** (`checks152.json`; the texts after the fact editor, everything else word for word).

| text | whole text before | with his passage | his passage in there |
|---|---|---|---|
| H04 (renting) | AI, High from beginning to end | AI, nearly all High | AI, High |
| H10 (toddler) | AI Low, Human Low, AI Low | AI at first, Human in the middle, AI at the end | AI, High |
| H06 (electricity) | Human Low, then AI Low | Human Low, then AI, much of it High | AI, Low to High |

Three texts, one reading each. But it is his own hand, High alone, and it still goes with its surroundings. So a reading of a passage alone says little about the passage in its text, in both directions. What a passage needs can't be found by mending it alone. H04 became 100% Human, High, in round 1 when the marked rest was written anew (`checks144.json`).

**2. A general model that sees four of his fixes with his reasons and does the fifth** (`five150.py`, `checks150.json`; two tries each, alone): GPT-6.2 1 of 10 fully Human, Claude Opus 5.6 3 of 10. Of the 16 tries on passages that read Human before, 13 came out with AI marks. On the toddler passage 1 of 4. They write 43 to 71% in runs from ours, he 44 to 92%, so the share kept isn't the difference. Not adopted: general models name and plan, our writer writes.

**What follows for the loop:** every reading is of the whole text; nothing is chosen because it reads Human alone; for a stubborn place its neighbours are up for change as well. If Joel is asked again he gets a whole text, not a passage out of one.

## 30 December, 04:38: twelve drafts nobody has seen: 7 of 12 so far, not finished

Plan: `PLAN-FRESH-12.md`. The way of the 24 on new drafts. **Stopped in the middle at 257 credits** (the frozen limit is 250): three texts of round 2 aren't read, round 3 and the small changes are still to come. So no verdict by the marks yet.

| draft | after the fact editor (`checks153.json`) | round 1 (`checks154.json`) | round 2 (`checks155.json`) |
|---|---|---|---|
| L01 first steps in cooking | [100%](https://www.pangram.com/history/c97d13ed-c070-4669-828d-2ae8a6e36b10) |  |  |
| L02 a dog from the shelter | [59%](https://www.pangram.com/history/e2c1b632-748b-4182-8d1c-9a005c886703) | [59%](https://www.pangram.com/history/64825fbd-ce1a-4764-86fb-77e7068ec385) | [22%](https://www.pangram.com/history/22075624-9b3c-4c07-a048-d3d08caf733e) |
| L03 a language with half an hour a day | [0%](https://www.pangram.com/history/0a347ffb-f76e-41fe-b213-447660e3af4e) | [0%](https://www.pangram.com/history/37cd0efb-af14-4b85-ac51-c66248b36e0e) | [18%](https://www.pangram.com/history/c0b25728-f1ad-42af-90bb-e395cd4bd0cc) |
| L04 should tipping go | [100%](https://www.pangram.com/history/48a36efc-117a-4f3d-ba81-4a97e88c98ed) |  |  |
| L05 how the refrigerator changed eating | [33%](https://www.pangram.com/history/d257b157-7cbf-4926-a01b-a529d6b25e73) | [100%](https://www.pangram.com/history/ff2d38d3-e836-4d0d-a168-e317d607b6a0) |  |
| L06 gas or induction | [0%](https://www.pangram.com/history/c7579150-4425-42fe-9056-7e362a671b76) | [0%](https://www.pangram.com/history/94c5aa5a-17ae-47ad-b16a-3c50d76d74b7) | [100%](https://www.pangram.com/history/14700574-f9cc-4cd5-ac5f-5790182bc79a) |
| L07 speaking in public | [90%](https://www.pangram.com/history/6b7d3c05-3b53-432a-81c9-d1c5d61c27f4) | [100%](https://www.pangram.com/history/7b3c7942-289c-461e-add4-f6eb3b200024) |  |
| L08 how weather forecasts are made | [100%](https://www.pangram.com/history/ec959f5c-bccc-46b4-a090-86251e9de0e0) |  |  |
| L09 free public transport | [73%](https://www.pangram.com/history/1c865c94-3e79-45a1-ab94-0b2d950d2b70) | [82%](https://www.pangram.com/history/f81e0abe-34c1-48a6-b537-160dfb548855) | not read |
| L10 a parent who lives alone far away | [35%](https://www.pangram.com/history/3d5bd65b-aee8-45b2-af59-fd37de5dbbf1) | [77%](https://www.pangram.com/history/f5eed367-8150-48be-b842-c60c7a3af8a6) | not read |
| L11 high altitude and hikers | [100%](https://www.pangram.com/history/a1e97bce-4905-4e53-811b-b1ff35deab96) |  |  |
| L12 freelancers and their prices | [57%](https://www.pangram.com/history/cc950768-080e-427e-b2e4-b73446f7c2a1) | [72%](https://www.pangram.com/history/6700b4a0-fdaa-44ff-abe6-83931c49f61b) | not read |
| **fully Human** | **4 of 12** | **6 of 12** | **7 of 12, three not read** |
| **mean** | 62% | 74% | 81% (the three with their last reading) |

An empty cell: already fully Human, not touched again. On the 24 the same steps gave 11, 15 and 18 (79, 85 and 89%). In shares: 46, 63 and 75% there, 33, 50 and 58% or more here. **So new drafts do come out lower at the same step.** With twelve texts that can still be chance.

**Facts** (Claude Sonnet, as before; a text): first writing 7.8 made up, 10.2 different, 1.7 missing; after the editor 2.7, 5.5, 0.9; after round 2 (`judge150-r2.json`) **3.2, 5.5, 0.7**. Inside the mark of 5.

**What it costs:** 283 credits up to here, 24 a text on average, drafts of 970 words on average. The machine cost $2.26 for 98 minutes (18 of them until the writer was ready), 19 cents a text; given back at 04:50. From the prompts to the whole texts it took 27 minutes, a round 10 to 15; the editor's reading of all tries (`codex`, eight at a time) takes most of it.

**Ready for going on without a machine:** the next version of every section of L02, L03, L09, L10 and L12 is written and through the fact editor (`run150/keep/units150-r3.json` on the HDD), not put in and not read. About 52 credits for the three unread texts, then round 3 and the small changes: 150 to 200 together.

**Seen on the way**
- L06 went 0, 0, 100%: every section new each time. So a text at 0% isn't lost, and a round can also lose something: L02 went from 59 to 22%. The product should keep the best version read so far; this test goes on as frozen.
- A look over all 36 texts after the editor (these 12 and the 24), eleven simple features against the share read as Human: texts with fewer sentences that give an order do better (14% of the sentences in those that pass, 22% in the others; rank correlation -0.39), likewise fewer beginnings such as "Next", "Another", "However" (6 and 9%; -0.29). Sentence length, its spread, paragraph length, brackets, figures: nothing. One of eleven can come out by chance, so it is a question for the next test, not a finding. It agrees with what Joel said about the renting passage (the same form again and again).

## 30 December, 07:29: the twelve new drafts finished: 8 of 12 fully Human, 90% on average, 2.4 made-up statements a text

Joel said yes at 07:19 to going below 250 credits. By the frozen marks (`PLAN-FRESH-12.md`: 10 or more holds, 7 or fewer doesn't) **8 is undecided**. With twelve texts the true rate can lie anywhere between about 35 and 90%.

| step | fully Human of 12 | mean | made up, different, missing (a text) | the 24 at the same step |
|---|---|---|---|---|
| after the fact editor (`checks153.json`) | 4 | 62% | 2.7, 5.5, 0.9 | 11 of 24, 79% |
| round 1 (`checks154.json`) | 6 | 74% | | 15, 85% |
| round 2 (`checks155.json`) | 7 | 78% | 3.2, 5.5, 0.7 | 18, 89% |
| round 3 (`checks156.json`) | 8 | 84% | 2.3, 5.9, 1.3 | 18, 94% |
| small changes inside the text, once (`checks157.json`) | **8** | **90%** | about **2.4** made up | 19, 97% |

The plan allowed a second reading after small changes; the credits (62 left) didn't. That is the only step left out.

| | after the editor | round 1 | round 2 | round 3 | small changes |
|---|---|---|---|---|---|
| L02 dog | 59 | 59 | 22 | [0](https://www.pangram.com/history/d2188309-0ff2-4087-a069-02643b565c0e) | [59](https://www.pangram.com/history/95e3c940-90ac-4b64-bff3-ce01928b70f8) |
| L03 language | 0 | 0 | 18 | [53](https://www.pangram.com/history/561e54f5-da99-4930-ba32-20412906c92d) | [61](https://www.pangram.com/history/7fd5a411-4f2a-4d6c-9df8-4ee631edcc62) |
| L09 transport | 73 | 82 | [85](https://www.pangram.com/history/47f0303d-5018-430b-9fba-4c8f4a3209d6) | [89](https://www.pangram.com/history/680d7fc0-b263-4269-9a30-330a200671a1) | [93](https://www.pangram.com/history/74d189fa-0d4f-48f1-b1cd-b4be0e60aff8) |
| L10 parent | 35 | 77 | [65](https://www.pangram.com/history/aa7fdce4-980a-421d-aaeb-2f936f5a2904) | [67](https://www.pangram.com/history/63e00e94-f095-4dca-ad95-01d29c648402) | [72](https://www.pangram.com/history/75d583b5-ec37-45bc-8c13-306f029158e0) |
| L12 prices | 57 | 72 | [46](https://www.pangram.com/history/4b182172-9c7b-4aba-9a27-79ccfc9fb37f) | [100](https://www.pangram.com/history/3af6f976-f0f5-4a80-b99d-d632afda4bc2) | |

**What this shows**
1. **It is a real way to pass and stay true, not yet a sure one.** The first reading passes 4 of 12, the whole way 8. New drafts came out lower than the 24 at every step.
2. **Small changes did best for their price.** They raised all four texts (0 to 59, 53 to 61, 89 to 93, 67 to 72) and, last night, five of six, the sixth stayed. Between 86 and 97% of the words stay, made-up statements go from 13 to 14 over the four texts, and no machine is needed (GPT makes them on the plan). Only four texts, one reading each.
3. **Writing a section anew can also lose:** of 19 readings after a rewriting 4 came out fully Human, 8 higher without getting there, 3 the same, 4 lower.
4. Three of the four that are left are advice (dog, language, parent).

**Price of the whole way:** 467 credits, 39 a text (35 readings, about 3 a text), machine $2.26 (19 cents a text).

**Next** (needs about 250 credits): start from the best version read so far, never from the last; small changes in rounds, each time only in what is still marked; a section is written anew only when a round of small changes no longer raises it. On L02, L03, L09, L10 and the five that were left of the 24. Second question, by itself: fewer orders ("Next, spend ten minutes ...").

## 30 December, 13:47: small changes in rounds: 3 of the 9 stubborn texts through, the nine from 79 to 90%

Plan: `PLAN-SMALL-ROUNDS.md`. GPT-6.2 names three places a marked passage and changes each by a sentence at most; the whole text is read; the best version stays the base; places that didn't help aren't named again. No machine. 329 credits (planned: 300 at most).

| text | start | round 1 (`checks158.json`) | round 2 (`checks159.json`) | round 3 (`checks160.json`) | best |
|---|---|---|---|---|---|
| L09 transport | 93 | [100](https://www.pangram.com/history/7fe96ddd-5873-4db5-8951-58f0d7c00a79) | | | **100** |
| K02 compost | 74 | [64](https://www.pangram.com/history/e7ec9948-6ab4-4aab-a21d-12f910cde964) | [100](https://www.pangram.com/history/66d72f68-81bb-4ace-a0cf-9e26f181dd2f) | | **100** |
| H07 bakery | 96 | [89](https://www.pangram.com/history/22c8bd9c-4425-4e3b-9ab3-2281e1e7d77a) | [95](https://www.pangram.com/history/e3b6c70d-c57b-42db-a9db-cd4b57f509a0) | [100](https://www.pangram.com/history/f17191ff-a719-4ae9-aa55-03c52ab22488) | **100** |
| L02 dog | 59 | [94](https://www.pangram.com/history/0139d890-0a28-4715-b290-c039e6d93f68) | [90](https://www.pangram.com/history/93871a89-9cda-408f-8ad8-12026c779e14) | [92](https://www.pangram.com/history/79c0499b-ba0f-4777-9459-073a6289600c) | 94 |
| L10 parent | 77 | [79](https://www.pangram.com/history/28c3d627-f703-45d0-b0b9-297881a4792f) | [94](https://www.pangram.com/history/06959d9b-ef42-482b-98dd-6e1f09b9da7c) | [94](https://www.pangram.com/history/b66e9cb6-53ea-42a7-b9ec-8a6d148cd2eb) | 94 |
| K10 Lisbon | 77 | [83](https://www.pangram.com/history/45c8e4ff-3b3d-4c89-a790-22e5fea15a16) | [88](https://www.pangram.com/history/8af8de44-3674-4678-9289-ad8e49ac75c9) | [92](https://www.pangram.com/history/5a93e31c-9995-4ec3-b1bc-528a572dfdfe) | 92 |
| H09 cover letter | 87 | [87](https://www.pangram.com/history/afb5e5fa-fb4a-4e0c-999a-42b37bd5c0f5) | [85](https://www.pangram.com/history/4bc2afa0-f7ec-49f5-bac0-40385d15c577) | [84](https://www.pangram.com/history/7786ba07-098a-41ec-bf77-ec4be1257e8b) | 87 |
| H06 electricity | 84 | [82](https://www.pangram.com/history/c139c8ee-36e8-4016-8577-69f8cede95b8) | [80](https://www.pangram.com/history/727f78df-5dde-4bf9-8da8-b6e33257669b) | [68](https://www.pangram.com/history/1e473d6f-20e3-4a30-a2ec-9c8cf43d0b9e) | 84 |
| L03 language | 61 | [61](https://www.pangram.com/history/fca6f3ef-7099-4c4d-87ff-4028ec18c460) | [44](https://www.pangram.com/history/e529fae0-d8ca-4b9e-a85c-145b77e14e8f) | [43](https://www.pangram.com/history/e5a46004-02cd-40be-a429-66ce4f2c45fe) | 61 |

**By the frozen marks 3 of 9 is undecided** (5 or more: the standard step; 2 or fewer: no).

1. **It works on some and not at all on others.** Six rose (three to the end), three never moved in three tries: H06, H09, L03. All three are steps in a row ("Next, spend ten minutes ...", numbered tips). Other sentences don't help there, so what is left to change is the order and the form.
2. **91 to 98% of the words stay.**
3. **Facts:** the judge counts 15 made-up statements in the six risen texts before and 26 after. Held against the changes themselves that is mostly the judge: H07 went from 3 to 6 though its only changes are two orders turned into questions. K02 got one real addition (a little water if the bedding is too dry). A judge's count of one run is off by about three a text; whoever compares two versions has to look at the changes, not at two counts.

**Where the whole way stands with this step:** the twelve new drafts 9 of 12 fully Human, 96% on average (the frozen count without it stays 8 of 12, 90%); the 24 known ones 21 of 24, 98%.

**Next:** for steps in a row another form, not other sentences: fewer orders, the reason first, two or three steps told together (the hint of 04:38). H06, H09 and L03, and the first writing of new advice texts.

## 30 December, 16:17: orders told in another form make it worse; what the surroundings do; H06 passes with the same words in another order

**1. The new form (`PLAN-ORDERS-IN-A-ROW.md`, `checks164.json`, 18 texts, about 260 credits).** The marked places of six texts, whole texts read. Share read as Human:

| | best so far | oa: new form, our writer | ob: notes as they were, our writer | oc: new form, GPT writes |
|---|---|---|---|---|
| L03 language | 61 | [37](https://www.pangram.com/history/89419940-e70e-42a6-b79d-21125b8bcecd) | [67](https://www.pangram.com/history/f443a0fa-0b7c-429b-bc80-9d069746b3a3) | [53](https://www.pangram.com/history/3fa15797-ce37-45e8-a3ae-89a2e6947770) |
| H06 electricity | 84 | [80](https://www.pangram.com/history/9e0a2dd3-d9fe-4ef2-908f-87df0ea75f20) | [75](https://www.pangram.com/history/1df8d40c-4230-4019-b51d-ad6a5deb7c69) | [81](https://www.pangram.com/history/440ac579-e88d-482a-bf72-9b3d0936d59c) |
| H09 cover letter | 87 | [79](https://www.pangram.com/history/bbe6f86f-b44f-45d6-bab0-4f3188695363) | [66](https://www.pangram.com/history/2327266e-a59c-4e85-ae51-7ecb96c42d7d) | [87](https://www.pangram.com/history/a48d688d-7030-4f22-8afa-f3026c25977f) |
| L02 dog | 94 | [92](https://www.pangram.com/history/4f997b17-a730-4de9-9db4-f8cdd9136077) | **[100](https://www.pangram.com/history/88dff3f3-ba52-4e28-9af3-a6296b8b5374)** | [92](https://www.pangram.com/history/979a20c3-0f62-45ad-8da6-00b6d1f8c914) |
| L10 parent | 94 | [94](https://www.pangram.com/history/b83d2cb3-05aa-4537-b4b9-d8a470465add) | **[100](https://www.pangram.com/history/de178922-d9d3-4669-af94-481134babb4f)** | [87](https://www.pangram.com/history/d9ab0620-83c7-4f80-9638-62de1930cde8) |
| K10 Lisbon | 92 | [97](https://www.pangram.com/history/c260c60c-861d-435f-b373-16ee543ced5e) | [97](https://www.pangram.com/history/37da6074-7b6d-4f41-bcf5-89a985125a8a) | [92](https://www.pangram.com/history/d8fef739-534e-4846-9ea9-bedde78ebcc4) |

By the frozen marks: the new form is higher in 1 of 6, the control in 4 of 6. **The form isn't it; the rule is not taken.** It also writes badly: half sentences without a verb ("Same waste of heat in the kitchen — a whole oven for one small meal"), "Which leaves" at every turn, "I" where the text says "you".

The control, a new writing of the small marked place alone, brought L02 and L10 to the end. L02 keeps every question, nothing made up. L10 and K10 said things twice that stand elsewhere in the text (house keys, who goes first in an emergency, the picnic). **Cause:** the fact editor holds a place against the whole draft without knowing what the rest of the text already says, and orders the "missing" point. With the repeats cut (nothing added): L10 [100](https://www.pangram.com/history/18820614-dc49-4e06-8349-102de416493f), K10 [97](https://www.pangram.com/history/93ff5f6f-ae41-4009-97e8-517bceea8d9f).

**2. What the surroundings do (`PLAN-WHERE-IT-SITS.md`, `checks165.json`, about 280 credits).** In H06, H09 and L03 all three writings are marked in the same place, and in H06 the tips before and after it, orders too, read Human High.

| | H06 | H09 | L03, last place |
|---|---|---|---|
| the text as it was | 84 | 87 | 61 |
| without the place | [100](https://www.pangram.com/history/3eaa35fc-de43-4dde-811e-33ac2528aa7e) | [100](https://www.pangram.com/history/4cbc7b8a-8af7-4f30-b593-9b15582c2087) | [72](https://www.pangram.com/history/290c7bb6-faed-4c55-8892-70b8f85bdd4f) (its beginning is marked) |
| two paragraphs before it out | [65](https://www.pangram.com/history/9f9c04c0-2ffe-452d-b5a7-f651ac5e9ad6) | [93](https://www.pangram.com/history/50fe5bbc-524f-44f7-b441-721d85ca55af) | [60](https://www.pangram.com/history/8e67763c-80ae-44fb-a513-4612eb00e5d5) |
| two after it out | [83](https://www.pangram.com/history/d2a9bd75-2153-4777-bd78-0045a4dac310) | | |
| only what is near | [84](https://www.pangram.com/history/aa68aedf-2e0b-4a60-9d54-92656c43ca61) | [59](https://www.pangram.com/history/b9c79c0a-92b7-4fc7-aa7d-7fa321ed2136) | [49](https://www.pangram.com/history/560da18c-8fc3-41c9-b2b7-60e531e041a4) |
| **the place in the dog text** | **[Human](https://www.pangram.com/history/e1dce694-9e87-4bc9-a06c-af2943057754)** | [a third marked, Low](https://www.pangram.com/history/c073e52b-a5ec-4125-86c8-6ed654b1de2a) | [AI, most of it](https://www.pangram.com/history/8c4e4709-0d90-48e3-9179-e0585b389da6) |
| **the place in the transport text** | **[Human](https://www.pangram.com/history/5aa7fe58-f963-4cc0-81c0-14ee552afbaa)** | [half marked, Low](https://www.pangram.com/history/99879e8b-ee7a-4955-9636-845f3d796843) | [AI](https://www.pangram.com/history/6cb8b509-f3a3-487c-93a7-cba0a5893d88) |
| a dog passage in its place | [100](https://www.pangram.com/history/48e6d2b2-6cce-4a89-a9ab-2f1aa7c18c5a) | [100](https://www.pangram.com/history/1a274615-65aa-4216-8a8e-0bc96623f820) | [Human there](https://www.pangram.com/history/ad4d6669-8549-4903-ab90-7bcb4c1f295c) |
| a transport passage in its place | [88, marked](https://www.pangram.com/history/46ea1115-08ce-4fe3-ba35-44dcc48e6af4) | [92, marked](https://www.pangram.com/history/d525261e-9339-48b1-92ef-89ef7a72ee67) | [AI](https://www.pangram.com/history/ca2c8555-ab23-46dc-b3d9-d7843ac1f74a) |

By the frozen rules this is mixed, so no rule for all three. Text by text it is a diagnosis: **H06: the words are fine, only together with the rest of its own text do they read AI. L03: the words of the place. H09: between the two.** And the same transport passage reads Human at home and is marked in all three strange texts.

**3. H06 in another order (`checks166.json`, five orders, no word changed, 40 credits):** [the biggest consumers first](https://www.pangram.com/history/dc159611-29e4-445b-87ed-a1f0e2857188) **100**, [spread by room](https://www.pangram.com/history/2f665efc-e550-4410-b0d1-0febcc68892f) **100**, [the bulbs after the place](https://www.pangram.com/history/9658a920-49ee-47c7-9037-0bd72302e74d) **100**, [the place after the fridge](https://www.pangram.com/history/0624f15b-5d8f-4d3b-8070-41ddddbb36b0) 30, [the place just before the end](https://www.pangram.com/history/d0f04eb4-94f2-47ee-8c80-61015cca35bb) 64. The old text names heating as the biggest consumer and begins with light bulbs; the first order keeps what it announces and reads better too. **The same 774 words read anywhere from 30 to 100% by their order alone.** Three of five, so by the rule added beforehand the order becomes a step to test before any rewriting. H06 had been read at least eight times in other wordings without getting there. Only one text so far.

**Where the 36 stand:** new drafts 11 of 12 (L03 is left), the 24 known ones 22 (K10 97%, H09 87%). These are best versions after many tries, not a rate.

**Machine:** about $2.30 for the writing (the run that did the work cost $0.70). It took eight rentals: one never answered, three loaded at 7, 19 and 44 MB/s, one stood still in the download after 14 GB, one twice couldn't read the Python package list. `drive.py` now tests both downloads first, asks for a fresh list of offers and doesn't take a failed machine again.

## 30 December, 16:40: the order alone isn't the first step: 2 of 21

Plan `PLAN-ORDER-FIRST.md`, `order167.py`, orders with their reasons in `order167.json`, texts `checks167.json`. The 21 texts that were marked after the fact editor, in an order GPT-6.2 could defend as an editor, no word changed. About 235 credits, no machine.

A second reader (Claude Sonnet) stumbled over 10 of the 21 first orders (a thing used before it is introduced, a list torn from its introduction); after mending, two were left, both back in the author's own order. For H04, K01 and K03 the author's order was the best one; they count as not passed.

**2 of 21 fully Human** (K02, K05), the mean from 54 to 61%; 9 higher, 4 lower. In the same place of the way, writing the marked sections anew brought 6 of 21 through, mean 69%. By the frozen marks (3 or fewer) the order **isn't the first step**. The second orders were not read.

| | after the fact editor | another order | marked sections anew (known) |
|---|---|---|---|
| H04 | 0 | no better order found | 100 |
| H06 | 30 | [24](https://www.pangram.com/history/911ceb94-6ff4-4a48-bc3a-d697bf224687) | 0 |
| H07 | 71 | [72](https://www.pangram.com/history/28284517-af29-4c61-b136-ec674b3786d3) | 74 |
| H09 | 51 | [67](https://www.pangram.com/history/b5d17b7d-6431-47e9-9e0b-8271aab22bf9) | 50 |
| H10 | 45 | [36](https://www.pangram.com/history/4847823e-5e2f-456e-bdeb-98d42110953f) | 82 |
| K01 | 93 | no better order found | 100 |
| K02 | 50 | [**100**](https://www.pangram.com/history/6559215b-45bc-483a-aea9-5af738511aba) | 66 |
| K03 | 81 | no better order found | 86 |
| K05 | 93 | [**100**](https://www.pangram.com/history/5a6f7520-8f5e-451b-b80c-5971c88d1e08) | 100 |
| K07 | 88 | [83](https://www.pangram.com/history/3d563d02-e1be-493e-8ad0-477f12dda92d) | 95 |
| K09 | 64 | [69](https://www.pangram.com/history/e8e72bc3-eaea-4442-a9b5-51cc1b774556) | 100 |
| K10 | 38 | [38](https://www.pangram.com/history/aa64168b-f8c6-4475-bc41-2b2ab520b22c) | 36 |
| K11 | 88 | [78](https://www.pangram.com/history/693db05c-30fd-44e9-b7b4-1922369427ed) | 60 |
| L02 | 59 | [79](https://www.pangram.com/history/8094c835-ec62-4080-86a3-e2892c4f6447) | 59 |
| L03 | 0 | [0](https://www.pangram.com/history/87efb897-74a6-40cc-bcbb-2326b16f7728) | 0 |
| L05 | 33 | [33](https://www.pangram.com/history/e598ebff-0558-42ef-a3c1-c4a43b136826) | 100 |
| L06 | 0 | [34](https://www.pangram.com/history/23660abd-dc82-4041-b82b-4622c92a8478) | 0 |
| L07 | 90 | [90](https://www.pangram.com/history/def53bbb-99c6-4b64-8235-2fd3965e897c) | 100 |
| L09 | 73 | [73](https://www.pangram.com/history/ca78b1c0-e236-4ca1-8ac9-ac4342f9afea) | 82 |
| L10 | 35 | [54](https://www.pangram.com/history/cae710b2-dcd5-416e-bcba-413ebdad59ca) | 77 |
| L12 | 57 | [72](https://www.pangram.com/history/b269b90f-24b5-4d9b-a133-fc84d470ecbc) | 72 |

**What this says about H06:** in its earlier wording another order did nothing (30 to 24). It did everything in the version where small changes had left one single marked place that reads Human elsewhere. So the order is a tool for the end of the way, not for the beginning.

**The end of the way now, as a recipe to test:** when one or two places stay marked, put the place into a text that passes (about 12 credits). Human there: its words are fine; two or three sensible orders of the text's paragraphs. AI there: the place is written anew from its notes, by the writer, and the editor sees the rest of the text, so that he doesn't order what already stands elsewhere.

**Next:** build that in (the editor sees the rest) and measure the whole way on twelve new drafts nobody has seen, against 8 of 12.

## 30 December, 19:00: twelve more unseen drafts: 10 of 12 fully Human, 98% on average, 2.3 made-up statements a text; but a reader stumbles as often as over people's careless writing

Plan `PLAN-FRESH-M.md`, frozen at 17:00 before anything was written. Drafts `fresh-M.json`, best versions with their history `best170.json`.

**By the frozen marks (10 or more of 12, at most 5 made-up statements a text) the whole way holds on new drafts.** With twelve texts the true rate can still lie anywhere between about 52 and 98%. Together with L01 to L12 (8 of 12 with the shorter way) nothing can be added up, the ways differ.

| step | fully Human of 12 | mean of the best versions | L01 to L12 at the same step |
|---|---|---|---|
| after the fact editor (`checks170.json`) | 5 | 77% | 4, 62% |
| marked sections anew, round 1 (`checks171.json`) | 7 | 85% | 6, 74% |
| round 2 (`checks172.json`) | 8 | 86% | 7, 78% |
| round 3 (`checks173.json`) | 9 | 92% | 8, 84% |
| **new:** the marked place alone, round 1 (`checks174.json`) | 9 | 94% | |
| round 2 (`checks175.json`) | **10** | 97% | |
| small changes, three rounds (`checks176.json` to `checks178.json`) | 10 | 98% | 8, 90% (once) |
| the end: the two places in the dog text (`checks179.json`) | 10 | 98% | |

| | editor | sections 1 | 2 | 3 | place 1 | place 2 | small changes | made up, different, missing | reader stumbles |
|---|---|---|---|---|---|---|---|---|---|
| M01 houseplants | [46](https://www.pangram.com/history/2c9d0cbf-0699-4b31-9289-7bcf2ab943f9) | [45](https://www.pangram.com/history/cd43deea-b88a-4c5c-80d8-4b238a729b97) | [52](https://www.pangram.com/history/24632ac0-4540-4cce-9e10-012e9f9f85c7) | [66](https://www.pangram.com/history/f83bd608-2aea-4f2c-8c57-df2a96f57a5c) | [53](https://www.pangram.com/history/f969ea4c-f71a-40fe-b1c0-babb368de382) | [52](https://www.pangram.com/history/0167bce6-d458-464d-b550-aaf7335b1b71) | [77](https://www.pangram.com/history/529e92b1-e036-444b-9628-12130551bc02) [85](https://www.pangram.com/history/40d3920f-66ca-4561-8c25-f11e8353a4cb) [71](https://www.pangram.com/history/69fa9d6a-eb1c-4bb8-9550-cc91703c1d52) | 2, 5, 2 | 8 |
| M02 used car | [45](https://www.pangram.com/history/65946394-64d1-43d7-af2d-069f874e974c) | [22](https://www.pangram.com/history/03eb6078-4f94-486e-a2d0-6dd4d0d76709) | [43](https://www.pangram.com/history/63c72f56-3095-4418-9fa9-9e7ab0b1730a) | [**100**](https://www.pangram.com/history/ff07459d-2b5c-4aac-b17f-ddd811b593e7) |  |  |  | 2, 2, 0 | 13 |
| M03 names | [**100**](https://www.pangram.com/history/4cd52083-29e0-4ccb-a793-b68c51a81100) |  |  |  |  |  |  | 2, 2, 0 | 4 |
| M04 homework | [**100**](https://www.pangram.com/history/9a8e73c6-8b21-4823-b731-271c17b15c70) |  |  |  |  |  |  | 4, 6, 0 | 10 |
| M05 elevator | [**100**](https://www.pangram.com/history/c8c22488-c9bc-4a7a-83ff-596ced39f63a) |  |  |  |  |  |  | 1, 1, 0 | 13 |
| M06 cargo bike | [74](https://www.pangram.com/history/61160065-2879-4eab-a486-bc153a532d43) | [**100**](https://www.pangram.com/history/ba934741-f85f-4c1b-80bc-54c26dadca62) |  |  |  |  |  | 1, 5, 0 | 9 |
| M07 camping | [**100**](https://www.pangram.com/history/1bb74d14-1d1f-440b-b70c-d26fd677a970) |  |  |  |  |  |  | 3, 6, 1 | 25 |
| M08 earthquakes | [**100**](https://www.pangram.com/history/053c97ec-4c5e-4aba-b0b2-e9e85aa12145) |  |  |  |  |  |  | 2, 4, 1 | 5 |
| M09 museums | [96](https://www.pangram.com/history/70ccc495-0bd6-4f1f-97c9-4624b72f34e9) | [**100**](https://www.pangram.com/history/860ee586-f7b2-430c-8f4a-00c6fd20644c) |  |  |  |  |  | 0, 7, 0 | 13 |
| M10 learning to drive | [59](https://www.pangram.com/history/f102c78f-3223-4ce1-a6cd-8876303252b3) | [96](https://www.pangram.com/history/91ee9cff-1021-4d16-9beb-029ab7312f40) | [**100**](https://www.pangram.com/history/eaefd399-4dce-4928-9521-90ecbf0d3382) |  |  |  |  | 5, 7, 2 | 19 |
| M11 fever | [29](https://www.pangram.com/history/a4e7c2b6-f84a-41f4-85d9-2a5a54abaaf6) | [53](https://www.pangram.com/history/1c63925f-1fe2-4225-9d3b-cce251985656) | [65](https://www.pangram.com/history/f1cf4a5f-d299-442e-9051-e7da4c344d95) | [61](https://www.pangram.com/history/132e1e58-44ce-4385-8582-050f23746e88) | [73](https://www.pangram.com/history/e0ea304e-8ec8-4d98-8ca7-9eb167d2b357) | [**100**](https://www.pangram.com/history/80b6be15-5e7b-43fe-8ded-6cf87e25be2b) |  | 6, 5, 1 | 9 |
| M12 bad reviews | [75](https://www.pangram.com/history/b512d0b3-ffa5-4eca-bd82-748b45a3ec7f) | [61](https://www.pangram.com/history/8b170541-368c-4781-bee8-87d8210bd864) | [70](https://www.pangram.com/history/37a2dd8f-8d11-40c0-977e-7339070b8281) | [61](https://www.pangram.com/history/d73a3399-f020-43b0-8699-7ab49eb4a6b3) | [92](https://www.pangram.com/history/a8077820-3f45-423e-b28d-f0a716c60454) | [90](https://www.pangram.com/history/e0f2c1ec-b0fa-48f3-8722-39899194ea5e) | [84](https://www.pangram.com/history/fdc53b74-6674-4f13-b484-cdea5c5759c6) [97](https://www.pangram.com/history/715eaea4-1307-4300-a648-74733b00effa) [94](https://www.pangram.com/history/c79de495-c5b6-4160-b6e8-93639c9b5cfc) | 0, 6, 3 | 21 |

M01 and M12 are what is left (best 85 and 97%). Both places are marked in the dog text too ([M12](https://www.pangram.com/history/ec9b8787-a72b-469f-bb5d-ff1ccad699c1), [M01](https://www.pangram.com/history/8c124815-e28c-4271-bb97-3ea927e25e3b)), so there the words decide; by the plan another order wasn't tried, and no machine was up for a third writing of the place.

**What the new steps gave:** the place alone brought M11 from 65 to 100 and M12 from 75 to 92, and did nothing for M01. Small changes brought M01 from 66 to 85 and M12 from 92 to 97, neither through. Starting from the best version instead of the last mattered three times (M02 went 45, 22, 43, 100; M12 75, 61, 70, 61).

**The editor sees the rest of the article** (`patchrest.py`). Tried first on L10 and K10 without Pangram: in place of "decide who has a spare key" he now writes "cut the paragraph, the emergency section already covers the key", and in place of "restore the picnic" he has the second one cut. The cause of the repeats was that he had been told "this is all of it" about a single place.

**Facts** (Claude Sonnet, as before): made up 2.3, different 4.7, missing 0.8 a text (after the sections 2.4, 4.6, 0.8), so the later steps cost nothing. L had 2.4, 5.9, 1.3.

**Price:** 544 credits, 45 a text; machine $2.70, 22 cents a text.

### How it reads

Nobody had asked that. Reading M01, its last two lines turned out not to be sentences. So a first reader (Claude Sonnet, `reader170.py`) named every place where he stumbles, in the twelve texts, in the untouched drafts, and in twelve articles written by people from our pool of training targets; he wasn't told which is which.

| | places a text | per 1,000 words | broken grammar | unclear | jumps | said twice | odd |
|---|---|---|---|---|---|---|---|
| the AI drafts | 0.8 | 0.9 | 0 | 4 | 4 | 0 | 2 |
| **our texts** | **12.4** | **10.2** | 42 | 48 | 26 | 17 | 16 |
| articles by people | 10.1 | 10.5 | 66 | 33 | 11 | 10 | 1 |

Our writer is as careless as the people he learned from, but in another way: people make slips of grammar; he more often leaves a reader not knowing what is meant, jumps, or says odd things ("Take the radio off", "the one you just discovered you had down the hall"). M07 (25 places) also has the note maker's own remarks in it, "(heading: familiar dinner)"; that is a fault of our program. **A customer would send such a text back. Passing and true isn't yet good.**

One reading by one judge; he counts strictly ("whether there's unresolved safety recalls" is a place too).

**Next:** mend what the reader stumbles over with the smallest change, look whether the texts stay Human, and count again. That decides whether the way can be sold.

## 30 December, 19:33: a last reader: 9 of 10 stay fully Human, and he stumbles half as often

Plan `PLAN-LAST-READER.md`, frozen at 19:16. `mend180.py`; every change with its reason and what was taken back in `state180.json`. The ten texts of the M drafts that pass, and the two that don't.

The reader (Claude Sonnet) names the places where he stumbles, GPT-6.2 mends each with the smallest change, twice in a row.

| the ten that pass | places a text | unclear, jumps, odd, said twice | broken sentences | per 1,000 words |
|---|---|---|---|---|
| before | 10.7 | 7.7 | 3.0 | 8.9 |
| after one round | 6.5 | 5.6 | 0.9 | 5.5 |
| after two rounds | 5.3 | 4.3 | 1.1 | 4.5 |
| final, after changes were taken back | **5.1** | **4.2** | 0.8 | **4.3** |
| articles by people (19:00, one reading) | 10.1 | | | 10.5 |

| | before, % Human | after two rounds | marked changes taken back | changes, taken back | stumbles before | final |
|---|---|---|---|---|---|---|
| M01 | 85 | [67](https://www.pangram.com/history/1c5ae63f-e9f2-4076-a10d-61d27953f397) |  | 22, 0 | 9.5 | 3.8 |
| M02 | 100 | [**100**](https://www.pangram.com/history/5ed49ca9-b556-4657-8d0f-56dccbb4bd01) |  | 15, 0 | 11.0 | 2.8 |
| M03 | 100 | [**100**](https://www.pangram.com/history/8e09919c-0a4a-49f3-9fb8-fa2c5b5490e0) |  | 5, 0 | 2.5 | 0.2 |
| M04 | 100 | [**100**](https://www.pangram.com/history/ac8611af-beba-4ee7-be0e-d36a557bceb8) |  | 14, 0 | 10.0 | 3.0 |
| M05 | 100 | [54](https://www.pangram.com/history/d401c814-e728-483e-8ad8-0a0f33d27453) | [**100**](https://www.pangram.com/history/bfde5058-6d07-4f97-86f9-048d395b480b) | 14, 8 | 11.5 | 4.5 |
| M06 | 100 | [**100**](https://www.pangram.com/history/a27d2ef9-830b-4f36-83de-52170faa7c4f) |  | 16, 0 | 9.0 | 5.8 |
| M07 | 100 | [**100**](https://www.pangram.com/history/f468eec0-25f4-4ea9-8566-b72caa77c7f0) |  | 34, 0 | 18.5 | 6.0 |
| M08 | 100 | [**100**](https://www.pangram.com/history/9ba10fe8-9c5c-4759-8d64-f9786211b883) |  | 13, 0 | 6.0 | 5.5 |
| M09 | 100 | [52](https://www.pangram.com/history/1d90ac0b-9d39-4738-88eb-fe375fa6b59c) | [**100**](https://www.pangram.com/history/fa832423-6253-4e9d-ab45-36e7c908912a) | 32, 18 | 12.5 | 13.0 |
| M10 | 100 | [87](https://www.pangram.com/history/ceabfa2f-cf05-4139-aaa6-b71ec38249c8) | [87](https://www.pangram.com/history/6b26cff4-f566-4189-9e97-d97261249445) | 32, 4 | 16.5 | 5.0 |
| M11 | 100 | [**100**](https://www.pangram.com/history/b5e4b180-cf6a-49f5-86ca-de0d4040777d) |  | 20, 0 | 9.0 | 5.2 |
| M12 | 97 | [91](https://www.pangram.com/history/95c7c406-a299-4ba3-9ed8-d902655b4bf1) |  | 37, 0 | 18.0 | 6.2 |

**By the frozen marks: undecided.** Of the two conditions one holds, 9 of 10 stay fully Human (8 needed; 7 of 10 at once, two more after changes in the marked paragraphs were taken back). The other doesn't: 55% of the unclear, jumping, odd and repeated places are left, at most a third was the mark. The reader finds new places in every version, also in people's articles, so a third may have been too much to ask of this judge; but it was the mark.

**Facts after two rounds** (same judge): made up 2.7, different 3.8, missing 0.8 a text, before 2.3, 4.7, 0.8. Between 84 and 97% of the words stay.

**M10 turned in a place in which nothing had been changed.** With the changes *before* it taken back it reads [96](https://www.pangram.com/history/8ee2c9e8-7b75-41e7-b9c8-eb026c2e4127), with those *after* it [88](https://www.pangram.com/history/ac151c43-a296-48a7-bda0-9ea316aacdf8). So what stands before a place counts more than what follows. One text; outside the count.

**M09** has 13 places again after 18 of its 32 changes were taken back: it is Human or easy to read, not yet both.

223 credits, no machine. The note maker's remarks ("(heading: ...)") are cut and kept out of the notes from now on.

**What Phrasly sells** (public scores of HumanizerEval, 29 December, [leaderboard](https://www.humanizereval.com/api/leaderboard.json), 50 texts, Pangram 4.1; the test is run by StealthGPT Labs, a maker of such a tool, and judged by models): passes 49 of 50 on Pangram; readability 73 of 100, meaning 76, completeness 73, grammar 70, **free of additions 0**. WriteHuman, second: quality 62.5 against Phrasly's 73.9. Reading well and adding nothing isn't solved by anybody there. So the next step is our way on their inputs, held against their published scores for the same inputs.

## 30 December, 21:21: on the texts Phrasly was tested on: 4 of 15, clearly behind

Plan [`PLAN-SAME-INPUTS.md`](PLAN-SAME-INPUTS.md), frozen at 19:53. Fifteen of the 50 AI texts HumanizerEval used in November, three from each of five models, all ten kinds of text. Phrasly Ultra passed all fifteen (Pangram 4.1), we pass **4 of 15** (Pangram 4.2). Stopped after the first round of new sections, because even the undecided mark (12) was out of reach. By the frozen marks: **clearly behind**.

| | kind of text | after the fact editor, % Human | marked sections anew, once | the passing ones after the last reader | our quality | Phrasly's quality, published |
|---|---|---|---|---|---|---|
| N01 | Argumentative essay | [**100**](https://www.pangram.com/history/87ba76d1-5f7f-4d95-9b99-dd5dad0bd890) |  | [**100**](https://www.pangram.com/history/e0ec9258-1714-4eef-be25-17a7967a8db2) | 72 | 83 |
| N07 | Technical explainer | [**100**](https://www.pangram.com/history/78659223-a6e9-4a29-b5d2-5ba23685afb0) |  | [**100**](https://www.pangram.com/history/976054d2-2e90-4779-bdba-e86e78b83f2e) | 80 | 83 |
| N26 | Research explainer | [**100**](https://www.pangram.com/history/074e604f-3718-4cd3-8761-0414d5274d9d) |  | [**100**](https://www.pangram.com/history/3d32e61e-5e27-4a90-9ddc-fcc4da0560a0) | 79 | 83 |
| N29 | Research explainer | [76](https://www.pangram.com/history/09c33b7b-fabf-4d7f-bd01-1021bc22efdc) | [**100**](https://www.pangram.com/history/f5860833-54ff-4d2b-a8ec-702812e857fd) | [**100**](https://www.pangram.com/history/2a1996e1-2d90-4d0b-8990-eaf2f136da81) | 68 | 71 |
| N18 | Opinion article | [91](https://www.pangram.com/history/52c12c6d-636c-46f2-914e-94ac4678ecd2) | [66](https://www.pangram.com/history/573036b1-63b0-4798-85ce-5a3e6d9fa907) |  | 75 | 60 |
| N41 | How-to guide | [85](https://www.pangram.com/history/842584df-1eac-47be-a5bb-a74ad0221f93) | [82](https://www.pangram.com/history/e0356822-fa7e-44e8-ab15-772df98b6e4a) |  | 75 | 56 |
| N09 | Technical explainer | [44](https://www.pangram.com/history/4b461822-ab63-4e1f-bed9-419872547fad) | [69](https://www.pangram.com/history/aa5de3a3-8075-41cd-af74-4ceb7a6eca93) |  | 74 | 74 |
| N38 | Workplace report | [68](https://www.pangram.com/history/1983e213-2970-438a-8af2-899aa5c0f2a4) | [49](https://www.pangram.com/history/7323a5a7-5e1d-4ace-a3de-f71bfd5a044c) |  | 69 | 64 |
| N47 | Reflective essay | [47](https://www.pangram.com/history/e32d7489-aee8-4c04-8b56-d2d9908974fa) | [0](https://www.pangram.com/history/2e92a20e-70fb-4579-b31c-13a19fb742b5) |  | 78 | 68 |
| N32 | Science article | [0](https://www.pangram.com/history/7ad2b3a7-b4a8-4e6b-b5ad-d18dbf89993c) | [45](https://www.pangram.com/history/6ec88b22-5849-4baa-8e82-d7b396b26723) |  | 63 | 69 |
| N49 | Reflective essay | [39](https://www.pangram.com/history/a5ec76a5-095f-434e-be04-707a88802355) | [42](https://www.pangram.com/history/1cc6a11d-0a2e-497a-a2e7-e6d6a40668cf) |  | 66 | 71 |
| N16 | Opinion article | [19](https://www.pangram.com/history/590d624a-aaf2-4f5e-b32f-1d07b9e552ee) | [22](https://www.pangram.com/history/f5ce124b-80d5-4b2a-9820-efca0aa4126b) |  | 66 | 74 |
| N15 | Business case study | [0](https://www.pangram.com/history/15fa746f-78e5-404f-aa06-f2b78912eabd) | [10](https://www.pangram.com/history/86f85420-08e6-457d-82c3-e1f9578b4e2a) |  | 86 | 74 |
| N24 | Personal statement | [0](https://www.pangram.com/history/43dc608f-3125-4a73-a8b5-245fa4537e53) | [0](https://www.pangram.com/history/72e6cb79-2ed8-46eb-9b76-a79221820e94) |  | 82 | 71 |
| N40 | Workplace report | [0](https://www.pangram.com/history/e0249b9b-be79-437d-a6da-9dc7a852e7db) | [0](https://www.pangram.com/history/aba0c6ce-ebfd-4e62-b121-72af44e1f1ca) |  | 82 | 74 |

Mean of the best version of each: 59%. The four that pass stay at 100% after the last reader's changes.

**The kind of text decides:** the argument and three of the four explainers pass. The guide (85%) and one of the two opinion pieces (91%) come near. The personal statement, the case study, both workplace reports, both reflective essays and the science article don't. On our own drafts M01 to M12 (guides, explainers, essays) the same way got 10 of 12. **So that figure holds for such texts, not for everything a user may bring.**

**Quality is level.** By HumanizerEval's public judging prompt, two of their three judges, 15 texts: ours **74.3 of 100** after the last reader (65.5 before him), Phrasly's published average for the same 15 is 71.7. Under 10 points isn't a difference by our plan. On the four that pass: ours 74.6, Phrasly 80.0. The eleven that don't pass weren't read again after the last reader.

| average of 15 | readable | meaning | structure | facts right | complete | grammar | nothing added | stance |
|---|---|---|---|---|---|---|---|---|
| ours, before the last reader | 65 | 73 | 66 | 57 | 66 | 87 | 10 | 65 |
| ours, after him | 74 | 76 | 71 | 93 | 67 | 97 | 13 | 71 |
| Phrasly, published | 61 | 64 | 73 | 80 | 100 | 87 | 20 | 97 |

**Are our judges stricter or milder than theirs?** Checked on the 20 rewrites by Emulate and WriteHuman that we have had since 26 December and whose marks they have published (`calib190.py`): Emulate 60.0 by our judges, 55.9 by theirs; WriteHuman 62.6 and 63.9. The totals agree within about four points; the single marks don't (facts 25 to 35 by ours, 60 to 80 by theirs; grammar 70 to 85 by ours, 20 by theirs). So totals can be compared, single columns can't.

Our own strict fact check before the last reader: made up 2.3, different 4.5, missing 1.3 a text. Stumbles of a first reader: 9.8 a text before, 3.3 after two rounds.

**Two ideas about the cause, both refuted** (frozen marks: 30 points or three texts more). The eight that fail worst, first writing only, no editor:

| | kind | as written | voice "own" or "light" | a blog post asked for instead |
|---|---|---|---|---|
| N15 | Business case study | [0](https://www.pangram.com/history/25e3ac80-1b8c-4819-9617-708dbb37b756) | [0](https://www.pangram.com/history/8b6312ea-56eb-41b7-a92f-a317ddf310e1) | [24](https://www.pangram.com/history/b4dea999-3678-4e0a-91f4-db83da3d2d30) |
| N16 | Opinion article | [0](https://www.pangram.com/history/2f09c64f-19c5-4ade-bfe3-19d3260d71aa) | [31](https://www.pangram.com/history/54ad470f-dab3-4e38-95c5-7f37ab564305) | [19](https://www.pangram.com/history/b72ca6d2-33f1-48ee-bdb6-7c0494737f49) |
| N24 | Personal statement | [31](https://www.pangram.com/history/4bee3a7a-5bfa-4331-8f3e-6dba5ece3a30) | [0](https://www.pangram.com/history/d2d714dc-ba6b-462e-9793-4083697e6d0e) | [89](https://www.pangram.com/history/a5e88062-751d-4909-947c-ef0d15231f0a) |
| N32 | Science article | [**100**](https://www.pangram.com/history/d4dc2dc0-145a-423e-84ba-a664cc889e72) | [**100**](https://www.pangram.com/history/114c6109-1880-4b8b-aed8-058af0d54282) | [26](https://www.pangram.com/history/0f48160f-df6e-497e-8afb-2c9ffe6e854d) |
| N38 | Workplace report | [59](https://www.pangram.com/history/ef659230-6206-4e77-b0e3-eb8155b1108f) | [0](https://www.pangram.com/history/c3100096-34cf-4f8c-b4d2-8dc46db6b64e) | [0](https://www.pangram.com/history/a7d2ac72-5cc3-47e5-8506-f5ef4ca3ed58) |
| N40 | Workplace report | [0](https://www.pangram.com/history/297f126e-8bea-4c3b-93bc-8c6ced70087d) | [0](https://www.pangram.com/history/1b886fbb-11a8-4f82-8412-3e3ce7d4812e) | [0](https://www.pangram.com/history/06d0fe44-80d0-43dd-9fc3-0f517db51da6) |
| N47 | Reflective essay | [0](https://www.pangram.com/history/ca6a422d-d370-4c5b-bb4a-4f1e60d1acb1) | [28](https://www.pangram.com/history/4f531605-4640-485d-ba4d-02aba3e45c38) | [0](https://www.pangram.com/history/3a5e8e11-61c9-4c32-b9a8-66f36621a614) |
| N49 | Reflective essay | [50](https://www.pangram.com/history/b98fe707-2eee-4a71-9718-85226a5f2b88) | [15](https://www.pangram.com/history/e47a2450-0711-4f35-977b-a46ff8af2c9c) | [23](https://www.pangram.com/history/97ed1688-b268-4d27-b58e-2a22479a81df) |
| mean | | 30 | 22 | 23 |

Neither the voice setting nor the formal request is it. The editor isn't it either (30% before him, 22% after), but he cost N32: 100% as written, 0% after his changes.

**A correction.** I had counted that only 3% of the writer's 6,045 training articles are reports, case studies, statements or reflective pieces. That counts the wording of the requests. By the sorting done when the articles were gathered, 686 are about business or work and 553 are personal stories, of 4,299 that were sorted. It has seen such subjects; it has seldom been *asked* for a report or a statement. So "train it on more of them" isn't an obvious answer, and is tested first (`PLAN-KINDS.md`).

540 credits, 411 left. Machine $1.80, given back at 21:06. `best190.json`, `state190.json` (every change with its reason), `judge190.json`, `eval190.json`, `calib190.json`, checks up to `checks196.json`. Pangram's version differs between the two columns: theirs is a 4.1 figure. On 4.2 only StealthGPT Super has a published figure, 47 of 50 on other texts.

## 30 December, 22:06: the points decide again, and a writer who gets the machine's points through, but not yet honestly

Plan [`PLAN-KINDS.md`](PLAN-KINDS.md), frozen at 21:23. Eight texts of HumanizerEval that fail with us, first writings, one reading each, no editor. % Human on Pangram 4.2.

| | kind | as written (n23) | *people*: a person's points | *example* in front | *clean* notes | *n24* writes | n24's most faithful try |
|---|---|---|---|---|---|---|---|
| N15 | case study | [0](https://www.pangram.com/history/25e3ac80-1b8c-4819-9617-708dbb37b756) | [**100**](https://www.pangram.com/history/88e54199-669f-4edc-b563-4a48783e5a8e) | [21](https://www.pangram.com/history/b07f3360-4c0b-4555-a211-6de0ef87b53b) | [9](https://www.pangram.com/history/2869a8be-31ee-436d-904b-81ae32d06010) | [47](https://www.pangram.com/history/c56370d8-fd14-4aaf-8e15-24dd0715675c) |  |
| N16 | opinion piece | [0](https://www.pangram.com/history/2f09c64f-19c5-4ade-bfe3-19d3260d71aa) | [**100**](https://www.pangram.com/history/9be363d7-1644-485d-9a2f-0383274c5ee6) | [43](https://www.pangram.com/history/f6ddf0be-7309-4faa-ad68-112859121a5d) | [32](https://www.pangram.com/history/ccb4aa97-94c3-40d4-9fc6-112dbe5fae53) | [**100**](https://www.pangram.com/history/8e0c2fa5-8bda-489c-8f5d-71e7656b3710) | [**100**](https://www.pangram.com/history/f14cc835-2d27-4d2a-9120-02957d9ce588) |
| N24 | personal statement | [31](https://www.pangram.com/history/4bee3a7a-5bfa-4331-8f3e-6dba5ece3a30) | [**100**](https://www.pangram.com/history/384e2fa8-b463-43a5-91a7-8e1a73067b71) | [8](https://www.pangram.com/history/17bcb102-7b8a-4242-9b20-c76adf7a9beb) | [0](https://www.pangram.com/history/fd792101-2597-403f-8b29-63f8f96c7882) | [**100**](https://www.pangram.com/history/e396c1a4-4609-41cd-8d60-f25b01d910cd) | [**100**](https://www.pangram.com/history/45c0bad6-2216-4ffe-8d5e-e2077b5498ba) |
| N32 | science article | [**100**](https://www.pangram.com/history/d4dc2dc0-145a-423e-84ba-a664cc889e72) | [**100**](https://www.pangram.com/history/d5eac3ba-e91f-4a56-8bca-aaa60ee17dd5) | [**100**](https://www.pangram.com/history/81a127c7-8b85-4a07-963c-bf8869afe930) |  | [**100**](https://www.pangram.com/history/7e41ffc8-76b4-4db2-9553-43487bb0fe19) | [**100**](https://www.pangram.com/history/2c0b5c82-aa4c-44fb-a11d-c550c233e697) |
| N38 | workplace report | [59](https://www.pangram.com/history/ef659230-6206-4e77-b0e3-eb8155b1108f) | [**100**](https://www.pangram.com/history/38a4ee45-41e0-47e5-875b-2b10aa66c9ce) | [76](https://www.pangram.com/history/a5314b3b-6607-4b34-a785-a653ed4bceda) | [17](https://www.pangram.com/history/50ef4270-b038-4770-84db-cc28f9851718) | [75](https://www.pangram.com/history/88fe3183-24c6-4862-83fc-568db032e484) |  |
| N40 | workplace report | [0](https://www.pangram.com/history/297f126e-8bea-4c3b-93bc-8c6ced70087d) | [**100**](https://www.pangram.com/history/1007ff7a-6584-4e1d-9b44-dbdb1a941e31) | [14](https://www.pangram.com/history/b6f8ca2a-635f-4103-82eb-750019d53b07) | [0](https://www.pangram.com/history/583b0124-b361-4a34-9f5f-f2a3a20a7fc1) | [**100**](https://www.pangram.com/history/60ded911-d55d-4fa1-bbf3-342a231219f6) | [45](https://www.pangram.com/history/cdd622e9-02f4-4d8b-b21a-cf27f1fe5567) |
| N47 | reflective essay | [0](https://www.pangram.com/history/ca6a422d-d370-4c5b-bb4a-4f1e60d1acb1) | [**100**](https://www.pangram.com/history/553fe49d-5567-46be-a846-0a7786dc5b4a) | [85](https://www.pangram.com/history/cbc37c95-789d-4999-b33d-af6d64135bba) | [0](https://www.pangram.com/history/cceb1d7b-cb0b-4972-acd6-c7d0ab2ea523) | [**100**](https://www.pangram.com/history/a77ed00b-0d82-4bd8-b797-e92732e53286) | [**100**](https://www.pangram.com/history/01e8500c-092f-4ee8-8b38-ce4c37f2f728) |
| N49 | reflective essay | [50](https://www.pangram.com/history/b98fe707-2eee-4a71-9718-85226a5f2b88) | [**100**](https://www.pangram.com/history/66ef65fa-88f4-4901-9b3d-1b51101c6e1e) | [0](https://www.pangram.com/history/ccdb3c79-4ab3-463e-8bd9-b8cc9f2c17ae) | [25](https://www.pangram.com/history/b3db5bbf-ed89-4814-8f75-5b48231a30e7) | [**100**](https://www.pangram.com/history/52fef6f9-2d76-46a2-8cff-e4b77ae857e3) |  |
| | mean | 30 | 100 | 43 | 12 | 90 | 89 |
| | fully Human | 1 of 8 | 8 of 8 | 1 of 8 | 0 of 7 | 6 of 8 | 4 of 5 |

**1. The writer can write reports, statements and reflective pieces.** Given the points of a person's text of the same kind, all eight read 100% Human, without an editor. So more training on such kinds isn't needed. What fails are the machine's points in these kinds. (The same as on 27 December: 23 of 23 against 1 of 24.)

**2. An example in front doesn't help enough** (43 against 30%, the mark was 30 points), **taking out "fictional" doesn't help at all** (the same seven texts: 12% against 20%).

**3. n24 gets the machine's points through: 6 of 8, 90%.** n24 is n23 trained on from notes of machine drafts to people's texts (29 December, never read until today).

**But it departs from the draft.** The strict check, a text of about 1,000 words, first writings:

| | made up | different | missing |
|---|---|---|---|
| n23, as written | 6.9 | 11.9 | 2.6 |
| n24, the tries that were read | 15.0 | 10.5 | **13.6** |
| n23 from people's points | 12.8 | 6.9 | 2.1 |

By HumanizerEval's prompt its texts get 46 of 100 (most faithful tries: 53); Phrasly's published average is 72, WriteHuman's 48. That is what the weaker tools sell: passed, but not the author's text any more. For us it's no way as it is.

**Does it pass because it departs?** Frozen before reading: of eight tries the most faithful one, for the five texts where that one has fewer than 29 faults. **4 of 5 fully Human**, by the frozen mark: faithful tries pass too. N16 with 15 faults and N47 with 19 are about as true to the draft as n23's versions (24 and 17), which read 0.

**Next,** [`PLAN-WALK.md`](PLAN-WALK.md): n24 writes in steps of 200 words, sixteen continuations a step, and a reader keeps the most faithful one; then the editor, who now also asks for missing points. First counted, then read.

355 credits, 56 left. Machine $0.51. `checks200.json` to `checks202.json`, `facts200.json`, `facts201.json`, `people200.json` (ids and hashes of the people's texts).

## 30 December, 23:03: n24 held to the draft: the five hardest texts from 23 to 74%, one of five through; the credits are used up

Plan [`PLAN-WALK.md`](PLAN-WALK.md), frozen at 22:05. n24 wrote all fifteen inputs in steps of 200 words, sixteen continuations a step, the most faithful one kept; then three rounds of editor and writer, the editor also asking for missing points.

**What costs no credits**, 15 texts, same strict judge, a text:

| | made up | different | missing | quality (HumanizerEval's prompt, two judges) |
|---|---|---|---|---|
| n24, a whole text at once (8 texts) | 15.0 | 10.5 | 13.6 | 46 |
| n24, the walk | 9.8 | 8.8 | 9.1 | 61 |
| **n24, the walk and the editor** | **4.2** | **6.1** | **4.3** | **65** |
| n23 with the editor, before the last reader | 2.3 | 4.5 | 1.3 | 65.5 |
| Phrasly, published | | | | 72 |

By the frozen marks (4 or fewer made up and missing: read; above 7: don't) that is just in between, so the reading decides. Seven of the fifteen have at most three missing points; N15, N16, N40 and N49 have eight or more.

**The five that were chosen beforehand to be read first**, % Human, at the same place in the way (after the fact editor):

| | kind | n23 | n24 with the walk | n24: made up, different, missing |
|---|---|---|---|---|
| N15 | case study | [0](https://www.pangram.com/history/15fa746f-78e5-404f-aa06-f2b78912eabd) | [70](https://www.pangram.com/history/9b3c2335-2833-4733-9c60-c7dba2b0da48) | 5, 9, 11 |
| N24 | personal statement | [0](https://www.pangram.com/history/43dc608f-3125-4a73-a8b5-245fa4537e53) | [65](https://www.pangram.com/history/696b9d07-e255-48c7-9b2b-8d607aa1c155) | 3, 3, 5 |
| N38 | workplace report | [68](https://www.pangram.com/history/1983e213-2970-438a-8af2-899aa5c0f2a4) | [**100**](https://www.pangram.com/history/a2363685-6c4d-45ef-8ff1-4b82b07c8f3d) | 7, 7, 5 |
| N40 | workplace report | [0](https://www.pangram.com/history/e0249b9b-be79-437d-a6da-9dc7a852e7db) | [56](https://www.pangram.com/history/077eaa56-26f3-462b-aca0-baf70625caf3) | 6, 7, 10 |
| N47 | reflective essay | [47](https://www.pangram.com/history/e32d7489-aee8-4c04-8b56-d2d9908974fa) | [77](https://www.pangram.com/history/bd2e1ea7-8638-4a5b-b8e7-9969a35db705) | 4, 4, 0 |
| mean | | 23 | **74** | |

**One of five fully Human, no text at 0 any more.** What is marked now are places, not whole texts: the moral at the end of N47, the last third of N40, the solutions and the discussion questions of N15, the two scenes in the warehouse of N24. That is the state from which M01 to M12 went from 5 to 10 of 12 with new places and small changes. The frozen marks speak of all fifteen (10 or more: it becomes the way; 6 or fewer: it doesn't help), so **nothing is decided yet**.

**Open:** the other ten (`checks212.json`, 114 credits), then a round of small changes in the four that are marked (`checks215.json`, about 45; not `checks213.json`, see below). Credits left: 3. Not known yet either whether n24 or the walk did it; n23 hasn't walked.

53 credits. Machine $1.21, given back at 22:54.

**Added at 23:10: the small changes themselves have to be checked.** Before they were read, each of the 18 changed places in the four texts was held against the author's draft (`smallcheck.py`). **10 of 18 said something wrong or lost a point**; one made the tester the designer of the dashboard. They were taken back. An editor who sees the draft, the refused change and the objection then made another one for each of the ten (`smallagain.py`); all ten passed the same check at the first try (`small215-log.json`). From now on no small change goes in without this check. The twelve drafts M went through small changes without it; their made-up statements were counted afterwards as a whole (2.3 a text), so their figure stands.

## 31 December, 01:47: all fifteen fully Human on 4.2, quality level with Phrasly's; not yet as true to the draft as we want, and not yet a clean test

[`PLAN-WALK.md`](PLAN-WALK.md) and its addition of 00:37. The fifteen AI texts Phrasly was tested on, writer n24.

| | kind | n23, best at the end | n24 with the walk, first reading | now | made up, different, missing (mean of three counts) |
|---|---|---|---|---|---|
| N01 | Argumentative essay | 100 | [30](https://www.pangram.com/history/5e8f6f62-261c-4e2c-a0d8-383711bc3f09) | [**100**](https://www.pangram.com/history/4a22c725-37c6-4673-a3e4-f9f2ad65c8c7) | 0, 5, 0 |
| N07 | Technical explainer | 100 | [**100**](https://www.pangram.com/history/2e6787a7-2b16-4a63-93bf-79b55cf8107b) | [**100**](https://www.pangram.com/history/bd940649-f81b-4262-ab4a-c9c4a5b35254) | 0, 2, 0 |
| N09 | Technical explainer | 69 | [**100**](https://www.pangram.com/history/9b77546e-12f0-4a1f-b859-718404ee6f8c) | [**100**](https://www.pangram.com/history/8f395203-6a52-4d27-80d8-996d43cced5d) | 1, 1, 0 |
| N15 | Business case study | 10 | [70](https://www.pangram.com/history/9b3c2335-2833-4733-9c60-c7dba2b0da48) | [**100**](https://www.pangram.com/history/4e1b2e98-2a70-495d-a2c8-b94118aa5553) | 5, 9, 9 |
| N16 | Opinion article | 22 | [**100**](https://www.pangram.com/history/35d5251a-82e7-4693-8915-9560d8644c81) | [**100**](https://www.pangram.com/history/56ceaf67-c0d2-43c0-a662-adc8df6534d0) | 4, 3, 0 |
| N18 | Opinion article | 91 | [**100**](https://www.pangram.com/history/91530209-f449-47b2-b959-5dfd8442067e) | [**100**](https://www.pangram.com/history/3bc90e2d-fd6b-4a03-bdfb-f5119aa7c921) | 1, 3, 0 |
| N24 | Personal statement | 0 | [65](https://www.pangram.com/history/696b9d07-e255-48c7-9b2b-8d607aa1c155) | [**100**](https://www.pangram.com/history/0669d100-5f83-420f-8ca8-5890bf8829ae) | 4, 5, 2 |
| N26 | Research explainer | 100 | [**100**](https://www.pangram.com/history/6f48c7fc-fee2-4298-a22e-9bd1362de3f2) | [**100**](https://www.pangram.com/history/9bc73312-2bac-4bf1-b7f6-941e33d5ec01) | 2, 2, 2 |
| N29 | Research explainer | 100 | [**100**](https://www.pangram.com/history/3f576da7-e2de-48d1-a954-034808377fd2) | [**100**](https://www.pangram.com/history/dcae48ef-f6ce-44a3-a422-672992dd5f6d) | 1, 1, 0 |
| N32 | Science article | 45 | [86](https://www.pangram.com/history/2ac5ae64-2b4a-4ccd-b898-1391b7d0625d) | [**100**](https://www.pangram.com/history/51626403-8782-42a7-a8db-5929c596c76e) | 2, 4, 0 |
| N38 | Workplace report | 68 | [**100**](https://www.pangram.com/history/a2363685-6c4d-45ef-8ff1-4b82b07c8f3d) | [**100**](https://www.pangram.com/history/ff4c7ca8-edb5-485d-92de-6201ba584117) | 2, 3, 2 |
| N40 | Workplace report | 0 | [56](https://www.pangram.com/history/077eaa56-26f3-462b-aca0-baf70625caf3) | [**100**](https://www.pangram.com/history/13faf33c-33e0-4d7b-9252-07deef14eec4) | 3, 5, 6 |
| N41 | How-to guide | 85 | [90](https://www.pangram.com/history/245dfb9a-0758-4b26-b62c-b025e9163834) | [**100**](https://www.pangram.com/history/3bc0cdcc-4333-4082-833c-17597e93806d) | 2, 1, 0 |
| N47 | Reflective essay | 47 | [77](https://www.pangram.com/history/bd2e1ea7-8638-4a5b-b8e7-9969a35db705) | [**100**](https://www.pangram.com/history/5a8ba73f-7a04-457a-a0b9-c929f8e9ef8a) | 3, 3, 1 |
| N49 | Reflective essay | 42 | [**100**](https://www.pangram.com/history/055e341f-5541-4bd5-bdbf-5ce28f346497) | [**100**](https://www.pangram.com/history/0a15bdb7-2be3-424b-8765-5448271f5bb7) | 5, 6, 4 |
| | fully Human | 4 of 15 | 8 of 15 | **15 of 15** | |
| | mean | 59 | 85 | 100 | **2.4, 3.6, 1.7** |

Every one of the fifteen is word for word the text that was read (compared by hash). `final250.json`.

**Held against the frozen marks:**
- *Passing* (14 or 15 of 15: level with the best): **met.** Phrasly Ultra had 15 of 15 of the same inputs on Pangram 4.1; on 4.2 nobody has published a figure for it.
- *Honest* (at most 2 made up and 2 missing a text): **not quite.** Missing 1.7, made up 2.4. Eleven texts are fine (1.7 made up, 0.5 missing); the case study N15 (9 missing), the report N40, the essay N49 and the statement N24 are not.
- *Quality*, HumanizerEval's public prompt, two judges: **71.1, Phrasly's published 71.7** for the same inputs: level.
- *How it reads:* a first reader stumbles 8.5 times a text, 7.8 in 1,000 words (people's articles 10.5).

**What did it**, in this order:
1. The marked places anew by n24: 8 to 11 (seven texts), 11 to 13, then N40. N15 came through with small changes that had been checked.
2. **The author's points by smallest repairs** (`factmend.py`: judge, GPT repairs, every repair checked against the draft): made up 5.0 to 2.4, different 5.8 to 3.0, missing 4.5 to 1.2 on the first eight. But five of the eight turned (with the last reader's changes). The writer making the same repairs himself (`ownmend.py`) kept to the draft hardly better than before (3.0, 4.4, 3.6).
3. **A repair that turns a text is tried in other words, said in passing** (`reword.py`): N16 and N18 stayed at 100 with it, N38, N47 and N49 didn't.
4. **Repairs one by one** (`parts.py`): halves, quarters, single ones; what stays at 100 is kept. N49 took 4 of 6, N40 8 of 15, N24 3 of 8, N15 only 1 of 12, N38 and N47 none.

**What this shows about Pangram:** some of these texts stand on an edge. In N47 "phoned Priya" to "contacted Priya", one word, takes it from 100 to [78](https://www.pangram.com/history/96d9f0c8-de19-4b9e-9fb2-36dc005f4e7c); in N15 taking out half a sentence, 100 to [70](https://www.pangram.com/history/cc39ac99-1ef5-4a2e-9926-5bc679dfb6b4). A user who edits such a text has to have it read again.

**Why this isn't a clean test:** steps 3 and 4 and a third round of places weren't in the plan, they were made up tonight while looking at these fifteen texts. With about ten readings a text, some would come through by trying alone. Whether the way holds is only shown by inputs nobody has seen, with every step frozen. 35 of the November inputs are left for that.

**Cost:** 143 readings, about 1,650 credits, **110 a text** (M01 to M12: 45), $2.54 of machine, 17 cents a text. Too dear to sell like this; fewer readings are the next thing to work on. 1,400 credits left.

## PLAN-UNSEEN: twelve unseen inputs, first reading (31 December, 03:01 UTC, checks 261)

Before any place was written anew: 3 of 12 fully Human (N08, N33, N44), mean 50%; N02 50, N13 0, N14 21, N19 0, N22 77, N25 0, N27 86, N39 38, N50 30. 125 credits. Links by id: N08 /89b67a8b-23d9-4504-8fba-0981ef934e38, N33 /bc60dff8-22ef-4f67-80a2-4f09d9d0d2e1, N44 /7b51558d-ee57-4c80-bac4-de2bf9739c48. The rounds with marked places written anew follow (checks 262 to 264).

After round 1 of places written anew (03:27 UTC, checks 262, 103 credits): still 3 of 12 fully Human, mean 68%; N02 55, N13 0, N14 93, N19 52, N22 80, N25 42, N27 86, N39 74, N50 36.

## 31 December, 04:16: the clean test: 9 of 12 unseen inputs fully Human on 4.2, true to the draft, for a third of the credits

[`PLAN-UNSEEN.md`](PLAN-UNSEEN.md), every step fixed at 02:00 before anything was written; nothing was added on the way.

| | kind | first reading | places 1 | 2 | 3 | small | delivered | made up, different, missing | quality, ours / Phrasly's | words, draft to ours |
|---|---|---|---|---|---|---|---|---|---|---|
| N02 | Argumentative essay | 50 | 55 | 100 |  |  | [**100**](https://www.pangram.com/history/a09224c5-d991-4eff-91a0-5b3e1f217fdc) | 0.7, 2.7, 0.3 | 70 / 60 | 711 to 1287 |
| N08 | Technical explainer | 100 |  |  |  |  | [**100**](https://www.pangram.com/history/89b67a8b-23d9-4504-8fba-0981ef934e38) | 1, 0.7, 0 | 74 / 69 | 715 to 1167 |
| N13 | Business case study | 0 | 0 | 30 | 16 | 0 | no: best [30](https://www.pangram.com/history/c94bf668-9c8d-405b-965b-ed99f1f4f3e3) |  |  | 650 |
| N14 | Business case study | 21 | 93 | 100 |  |  | [**100**](https://www.pangram.com/history/27324c6c-16c6-4a4f-955f-05ce7ff31adb) | 1, 1.7, 0 | 67 / 52 | 678 to 1405 |
| N19 | Opinion article | 0 | 52 | 100 |  |  | [**100**](https://www.pangram.com/history/159a33f6-5337-43f4-945e-0249f2b60ed5) | 0, 2, 1.3 | 74 / 74 | 758 to 1125 |
| N22 | Personal statement | 77 | 80 | 100 |  |  | [**100**](https://www.pangram.com/history/15280d26-a649-4203-b1e8-4439f2c82d4a) | 0, 3, 0.7 | 76 / 78 | 632 to 982 |
| N25 | Personal statement | 0 | 42 | 17 | 0 | 40 | no: best [42](https://www.pangram.com/history/96e1a69a-1e58-44f1-9b0e-7354e2ae89f3) |  |  | 637 |
| N27 | Research explainer | 86 | 86 | 100 |  |  | [**100**](https://www.pangram.com/history/83cc0b34-d322-4d49-8c7f-bf856c066277) | 0, 2, 0 | 79 / 76 | 795 to 1118 |
| N33 | Science article | 100 |  |  |  |  | [**100**](https://www.pangram.com/history/bc60dff8-22ef-4f67-80a2-4f09d9d0d2e1) | 0.7, 2, 0 | 72 / 78 | 641 to 1060 |
| N39 | Workplace report | 38 | 74 | 94 | 80 | 100 | [**100**](https://www.pangram.com/history/94798c4a-4d31-4135-98ae-2223391d2da1) | 2.3, 2, 0 | 65 / 76 | 755 to 1380 |
| N44 | How-to guide | 100 |  |  |  |  | [**100**](https://www.pangram.com/history/7b51558d-ee57-4c80-bac4-de2bf9739c48) | 0, 0, 0 | 72 / 61 | 743 to 874 |
| N50 | Reflective essay | 30 | 36 | 29 | 21 | 35 | no: best [36](https://www.pangram.com/history/93fb1a95-0216-4b2c-beb8-87928e633fa4) |  |  | 699 |
| | fully Human | 3 | 3 | 8 | 8 | 9 | **9 of 12** | **0.6, 1.8, 0.3** | 72.0 / 69.3 | 1.6 times as long |

Every delivered text is word for word the one that was read (compared by hash, `final260.json`).

**Held against the frozen marks:**
- *Passing* (10 or more holds, 7 or fewer was luck): **9, undecided**, one text short. With twelve texts the true rate can be anywhere from about 43 to 95%. The 15 of 15 of the night before had extra steps and more than twice the readings; nine is what the way gives without them.
- *Honest* (at most 2 made up and 2 missing a text): **met: 0.6 made up, 0.3 missing**, 1.8 said differently, no text above 4. The night before: 2.4 and 1.7. What is new is that the author's points are brought home before the first reading. Whether that costs something in passing can't be told from this: 3 of 12 passed the first reading, the night before 8 of 15, on other texts.
- *Quality*: **72.0 against Phrasly's published 69.3** for the same nine: level (10 points or more would be a difference).
- *Cost* (60 credits a text or fewer): **met: about 465 credits, 39 a text** (the night before 110). Machine $3.15 for two hours, 26 cents a text.

**What did it:** round 2 of places took five texts at once from 52 to 93% to 100. Round 3 brought nothing (all four lower than before). The small changes brought one (N39, 94 to 100) and don't help texts under 50.

**What doesn't pass: a business case (N13), a personal statement (N25) and a reflective essay (N50).** Not the kind alone: the other business case and the other statement passed (N14, N22). What the three have in common: they declare the whole text to be made up ("This case study is entirely fictional", "This personal statement is a work of fiction", "Elena is fictional"). The nine that pass either don't use the word or only for an example inside the text. That was seen afterwards, on three texts, so it was a guess to be tested, not a finding (tested at 04:33: wrong); with n23, taking "fictional" out of the notes didn't help (12 against 20%, 30 December). If it is so, it concerns the benchmark more than users, whose statements aren't invented.

**A weak spot that no mark asked about: our texts are 1.6 times as long as the drafts** (N14 twice as long). Structure is the lowest quality mark (58; Phrasly 70 on its 27 texts). Somebody who hands in 700 words wants about 700 back. That has to become a mark of its own.

**A repair can still turn a text:** N27's three repairs together 100 to [86](https://www.pangram.com/history/f4d2fb1a-fdbd-477d-855d-1b85bb6dbb90); by halves two of them stay at 100, the third (one sentence of advice) doesn't.

## 31 December, 04:33: cutting a text back to the draft's length costs the pass; "this is fiction" doesn't matter

[`PLAN-LENGTH.md`](PLAN-LENGTH.md), A and B. No machine, 81 credits.

**Where the length comes from:** the writer was asked for 1.3 times the draft (36 words a note), and every place written anew came out longer than it was: N02 844 to 1,287 words, N14 1,028 to 1,405, N19 818 to 1,125.

**A. Cutting only** (`trim.py`: GPT takes out sentences or words and may not write any; a reader names the gaps, the strict judge the points that are gone, sentences come back):

| | words: draft, before, cut | Pangram before | after | missing points after |
|---|---|---|---|---|
| N33 | 641, 1,060, 753 | 100 | [**100**](https://www.pangram.com/history/7f0d4073-7e0a-4485-a560-e1d712d74db7) | 0 |
| N02 | 711, 1,287, 892 | 100 | [94](https://www.pangram.com/history/48655efc-cb7c-4276-8dc1-2dfd9406d003) | 2 |
| N08 | 715, 1,167, 835 | 100 | [93](https://www.pangram.com/history/640d5b18-c565-480a-b45c-46295595f7fe) | 2 |
| N22 | 632, 982, 690 | 100 | [66](https://www.pangram.com/history/b4c1d3a5-333c-4ded-991e-cd3ec20664c3) | 1 |
| N19 | 758, 1,125, 799 | 100 | [50](https://www.pangram.com/history/c3341129-94af-45fc-9c6c-677316fd461e) | 1 |
| N27 | 795, 1,118, 799 | 100 | [44](https://www.pangram.com/history/b9b807b6-e173-415c-9880-1689f90068d1) | 1 |
| N39 | 755, 1,380, 776 | 100 | [39](https://www.pangram.com/history/75a02927-f7fc-42a3-b81d-2634756a0e3b) | 1 |
| N14 | 678, 1,405, 982 | 100 | not read, still 1.45 times | 1 |

One of seven stays. Not a word was added, so the marks come from what is gone: the loose sentences between the author's points. What an editor leaves standing is nearer to the bare points of the draft. About 30% of the words went in every text (N39 44%), so how much was cut doesn't explain which one stays.

**B. Without the sentence that says the text is made up:** N13 [12](https://www.pangram.com/history/6623583e-1547-4bb8-a3cf-582acdaa351e) (before 30), N25 [37](https://www.pangram.com/history/7b878adc-0f7c-46fd-816b-06d6a930a10d) (42), N50 [35](https://www.pangram.com/history/a9c8ae6c-825b-4cc0-a07a-4119a7775ecd) (36). The guess of 04:16 was wrong. Why these three don't pass isn't known.

**Next:** the writer held to the length while he writes (C, running).

## 31 December, 06:45: at the draft's length 7 of 12; the hard texts fail at the writer, not at the editing

[`PLAN-LENGTH.md`](PLAN-LENGTH.md) C and [`PLAN-WHICH-STEP.md`](PLAN-WHICH-STEP.md). 302 credits, machine $2.78.

**Written at the draft's length from the start** (the same twelve inputs as the clean test, so no clean test itself):

| | first reading | after round 1 | after round 2 | length | made up, different, missing | quality |
|---|---|---|---|---|---|---|
| 1.3 times asked (run 260) | 3 of 12, mean 50 | | 8 of 12 | 1.6 | 0.6, 1.8, 0.3 | 72 (the nine that pass) |
| the draft's length asked (run 280) | 2 of 12, mean 35 | 4 of 12, 53 | **7 of 12, 68** | **1.27** | 0.8, 1.7, 0.1 | 75 (all twelve; Phrasly's published marks on the same twelve 69.5) |

Undecided by the frozen marks (8 holds, 5 doesn't). Best versions: [N02](https://www.pangram.com/history/2eeecbf1-9bf8-4e99-97db-b704442a55a0), [N08](https://www.pangram.com/history/1b9ab609-8dba-40de-bed2-e88c4c0fa7e3), [N22](https://www.pangram.com/history/1926f4f6-04ff-434a-8c15-68e59efe231f), [N27](https://www.pangram.com/history/844742c5-64d1-45ac-a1b0-0d6213deee91), [N33](https://www.pangram.com/history/edb9fa3b-3237-41ec-a6e4-eb76559ec813), [N39](https://www.pangram.com/history/8d98624e-43af-425d-80f8-1ca3f0a53f4d), [N44](https://www.pangram.com/history/62e3d984-649a-4329-a72c-eb58b20543b9). Places written anew still come out longer than asked (0.9 asked, about 1.1 and more got).

**The five that don't pass** (N13, N14, N19, N25, N50) don't pass in the writer's own words either (24, 0, 0, 0, 28), so GPT's editing doesn't turn them.

**Same words at the beginning of sentences** (N25: "I would like to understand how" three times in a row): more often in failing texts (14.1 against 7.6 % of the sentences), but inside mixed texts equal in the parts marked human and AI (10.2 and 10.8 %). Not the cause.

**Next:** one of the three that never passed (N25, N50, N13) by Joel, if he likes; without him, a plan for what the writer is given on such texts. No machine is rented until there is one. 181 credits left; the last clean test on the 23 unused inputs needs about 900.

## 31 December, 07:44: the hard texts fail because they were written in steps; in one go they rise from 10 to 45% on average

[`PLAN-IN-ONE-GO.md`](PLAN-IN-ONE-GO.md). 81 credits, machine $0.44.

The five that don't pass (N13, N14, N19, N25, N50), written by the same writer from the same notes with the same settings, once in steps of 200 words (the most faithful of 24 continuations each time) and once in one go (the most faithful of 24 whole texts):

| | N13 | N14 | N19 | N25 | N50 | mean | faults a text |
|---|---|---|---|---|---|---|---|
| in steps | 24 | 0 | 0 | 0 | 28 | 10 | 17.3 |
| **in one go** | 0 | [93](https://www.pangram.com/history/7fddb823-b28c-42eb-837b-5513d63fc69e) | 0 | 39 | [92](https://www.pangram.com/history/e829c110-ae2d-4054-8967-259c1308c683) | **45** | 19.0 |
| in one go, more room and explaining | [100](https://www.pangram.com/history/5a010968-4a99-4f32-bdc5-ff2c41113a5b) | 19 | 38 | 0 | 51 | 42 | 21.4 |

3 of 5 higher by 30 or more: by the frozen mark the steps are the trouble. A likely reason, not tested: whoever takes the most faithful continuation every 200 words takes the point-by-point one each time, and the text never gets a weight of its own. The walk was brought in on 30 December to make n24 more faithful; its price wasn't seen, because nobody had put the two side by side.

**Limits:** one reading each, and versions of one text lie far apart. None of the ten can be handed over yet (14 to 34 faults). Whether the points can be brought home without losing the pass is part B.

**Counted besides, no credits** (`whole_vs_walk.py`, `draftwords.py`, 125 versions): inside the same input the passing versions are longer in 10 of 10 inputs and have fewer three-word runs of the AI draft in 9 of 10; inside one text the AI parts have 8.7% of such runs, the human parts 7.2%. Too little to explain a text.

**B and C, 08:00: the points come home, the pass goes.** GPT mended about 20 places a text, each checked: 0.8 made up, 2.0 different, 0 missing, and the five fall from 72 to 20% on average, none of the three passing ones stays. Without the points he added, only his cuts and corrections: N13 60, N14 92, N50 8. So both kinds turn a text, and what is needed is a text that is truer before anybody mends it, with the missing points in the writer's own words. 66 credits, no machine. 34 left.

**D and E, 09:03: the hard texts pass when the writer departs from the draft.** His own mending on GPT's notes takes away 31% of the faults, too little (16 a text left). His training pairs already departed from their notes (16.9 faults a pair), and he does it twice as much (33.4). Two texts whose truest tries read 0 and 39 were read again in tries with many faults: N25 [100](https://www.pangram.com/history/3a82d5b7-3f8a-4004-880f-f2e9c83f6b30) and [100](https://www.pangram.com/history/ad866d02-c5e9-4dc6-8b5c-5f4ec51d7381), N19 [40](https://www.pangram.com/history/ef34daaf-feea-40ed-8018-2d157eaf920c) and [51](https://www.pangram.com/history/1e7aa6fc-6abc-4531-9e0d-da6cda7ae086). By the frozen mark undecided (2 of 4), but all four are higher, and N25's version lives on an invented story with 17 of the author's points gone. So writing in one go isn't an honest way through yet, only the sign of where the pass comes from: from content of a person's own. No machine is rented, 2 credits left; the next step is Joel's version of N25 or a new plan.

## 2 January 2027: the editor and the wording are two things; my yardstick for "true to the draft" was wrong

[`PLAN-TASTE.md`](PLAN-TASTE.md), [Joel's Green Crate against the draft](joel-rewrites/GREEN-CRATE-JOEL.md). Joel, 05:05 UTC: "it looks like the main problem is still a lack of adherence to the rules. editorial quality on those samples was abslutely terrible even if they could pass pangram".

1. **His own edit has 21 faults by the count used here since 29 December** (7.7 made up, 7.7 different, 5.3 missing; allowed were 2 and 2). The count takes cutting, joining and giving reasons for inventing. So "the hard texts only pass by departing from the draft" (31 December, 09:03) was too strong; that a made-up life is no way through stays true. The quality scores here (75.2 and the like) come from models whose taste is a coin against his.
2. **Models don't see what he sees, until they are told that the smooth one was turned down, and with his pairs they see it well**: 53% by "which is better", 73% by "which one did he write", 94% with twelve of his pairs.
3. **Their own wording reads as AI whatever the plan is.** 24 whole texts written or finished by GPT in five ways, none fully Human: the loop with his taste ([N25](https://www.pangram.com/history/2f7689ae-e43f-41ef-a1fa-686047bef3d6), [N50](https://www.pangram.com/history/51da2cd5-f5c0-4378-9db6-bfee0db55627)), "this is bad" six times, after his own beginning (GPT's part 44%), after n24's (2%).
4. So a tool needs both: an editor taught by his pairs, and a writer who learned from people's texts. Running: part 3, GPT thinks, n24 says it.

About 290 credits, no machine so far.

**07:10, part 3: the two halves are found.** The same five plans: in GPT's words 0% each, in n24's words [100](https://www.pangram.com/history/0492b3c0-582b-476a-8845-c8cd11926333), [63](https://www.pangram.com/history/8798c510-279d-4038-a3dc-0882f6c4318a), [100](https://www.pangram.com/history/ec2fc7d7-e7b4-4ac7-a55f-74af6f3ac180), [87](https://www.pangram.com/history/abe0f46d-13d7-4bc1-ae4a-662b319493be), [100](https://www.pangram.com/history/cd4fcb02-c861-414b-9b0d-62badd88cd30), first readings, in one go. But n24 gets 18 to 41 things a text wrong and muddles the thought; readers who know Joel's taste keep GPT's version 28 of 30 times. Missing is a writer with n24's wording who says what the plan says. Running: part 4, the truer writers we already have.

**09:20, parts 4 to 6: the older writer is truer and passes as often, and what turns a text is leaning on the notes.** [`PLAN-TASTE.md`](PLAN-TASTE.md), 447 credits, machine $2.02.
- **n23 from the same plans:** five of six fully Human at the first reading (100, 100, 51, 100, 100; N13 100) with 22 faults; half n23 half n24: 82% on average, 18 faults. From 28 to 18 faults the reading hardly moves, so truth as such isn't what costs the pass.
- **The muddle came from my thin keyword notes.** With fuller notes 8 faults instead of 22; three of five fully Human. Writing step by step, each step held against the edited text, adds nothing and reads lower. In the telegram form he learned from: 4 of 10 at 90 or higher, 13.5 faults.
- **Over all 59 readings:** texts whose content words stand in the notes to 74% and more pass 4 of 21 times, the others 25 of 38. His own words or the exact sense: he can do one of the two, because in no training so far did he see something complete and exact in other words than the person's text. The rewriters of December learned from pairs in which 79 to 83% of the person's words already stood in the machine's version.
- **Quality stays the open question:** readers who know Joel's pairs let 0 to 4 of 30 through against GPT's edited version (which was chosen by the same readers, so the bar is high).
- Running: n25, trained on exactly that (part 7).

**13:20, parts 7 to 9: a writer who says it exactly and passes on most of the texts that had never passed.** [`PLAN-TASTE.md`](PLAN-TASTE.md), 591 credits, machine $3.84 with the training.
- **n25** (from n23, 1,797 pairs: a person's text and the same content, complete, in other words, by gpt-oss-120b; 4 to 5 faults a pair, 46 to 48% of the content words kept). It is exact and reads far better than any writer before; GPT's own smooth text it only copies, so it has to get it told in other words.
- **From notes in other words, the most faithful of many tries: 6 of 10 at 90 or higher on plans of N25, N50 and N19**, which had all failed the whole way on 31 December; 10.0 faults against the edited text with 100 tries, 8.0 with 300. Personal statement, library essay and Green Crate pass every time at 300 tries; the reflective essay doesn't (0, 0, 35, 43).
- **From a full retelling: 1 of 10, 59 and 56%, but 3.7 and 3.1 faults**, and the best to read. It makes no difference whether the retelling is natural or stiff, so it isn't the words. What the retelling fixes and the notes leave open is how the thought runs from sentence to sentence, and that is GPT's.
- No Pangram in any choice; all first readings.
- The readers with Joel's pairs keep GPT's edited version in about nine of ten comparisons; against the AI draft every version of ours wins, which says nothing.
- Running: part 10, the same way on ten drafts nobody has worked with.

**14:50, parts 10 and 11: the way holds on ten drafts nobody had seen.** [`PLAN-TASTE.md`](PLAN-TASTE.md), 369 credits, machine $0.89.
- HumanizerEval's N03, N10, N11, N17, N23, N28, N34, N36, N42, N48, one of each kind, rule fixed beforehand, everything else taken over unchanged: **9 of 10 fully Human at the first reading** (the second try of each: 8 of 10); on 31 December the older way had 3 of 12 at this place. Not: the how-to N42 (53%).
- The mark for the truth wasn't met: 3.2 serious faults a text against the AI draft (1 allowed). **GPT puts them right with about six small changes a text, and all nine stay at 100%; 0.4 are left.** With the places mended as well where a first reader stumbles (15 more changes), eight of nine stay at 90 or higher, seven at 100.
- By HumanizerEval's judge (two of its three models) the final texts have 68.8, Phrasly 70.8 on the same ten; readability 75 against 56, completeness 62 against 100, because our editor cuts.
- So what stands now is a whole way from an AI draft to a text that reads Human, is true to the draft and can be read. Whether it is good enough, Joel has to say; no model here can.
