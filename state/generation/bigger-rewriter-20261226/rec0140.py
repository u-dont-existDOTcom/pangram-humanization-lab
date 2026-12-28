R = '../repo/state/generation/bigger-rewriter-20261226/'; u = 'https://www.pangram.com/history/'; l = lambda p, i: '[%s%%](%s%s)' % (p, u, i)
FR = '''F01|balcony vegetable garden|gpt-oss-120b|100 90f18723-6a59-4432-85de-8d1a20b585e8
F02|sleep for students|gpt-oss-120b|20 8c2b204a-fe56-49b5-8b0d-1f0022d8b326|0 c4645843-7e87-43e9-ac19-b4f7198b3258|0 11c121c5-0b43-4892-922d-2b962d5e06aa|67 13cfa0f9-dfb6-48ca-8588-01f410ecf15b
F03|onboarding remote employees|gpt-oss-120b|9 1303744b-4028-4732-a5c2-5e878106a1f7|13 80f0a04b-3a2b-487b-b6a8-bf1963724205|0 7ada73c5-c145-48fb-a630-4a88f64d36b4|50 75445711-74d4-47dc-9930-20db8834217d
F04|electric car for a family|gpt-oss-120b|37 9c3e13eb-822a-4d31-aa9a-fdca7f46e1b1|93 13022643-1983-401b-a0e8-604afbd4d22b|100 a555dbb8-8b13-4ab7-a275-a13d37d322ee
F05|job interview|gpt-oss-120b|64 62386e67-dda0-4b96-a701-1ba70029c3e5|0 179095b4-78d3-4e19-80a8-84b13541b597|55 de2d0344-287c-4fc6-bf09-788162a030c5|54 4af0eb8c-376f-4153-9a32-fd531babcc12
F06|how tea became British|gpt-oss-120b|100 fc74af59-c8af-42d6-bbd1-499e7885eb37
F07|compound interest|Claude Haiku|100 d80acaed-a14b-46ab-9253-be214c32c727
F08|puppy biting|Claude Haiku|100 ab658938-ed38-4bf8-90c5-5251e9e8ac7f
F09|second language as an adult|Claude Haiku|47 840da907-977d-45d9-8b8a-91e8aaede8c8|100 d00a9aec-e319-435e-a1a3-0c2bb18ffbbb
F10|three days in Istanbul|Claude Haiku|18 29db5675-399d-4373-86ec-c06cb4f23558|33 663d3eff-b1c9-4778-8947-3f932a701ff5|37 0953e3d5-81e2-4241-be6f-be74703467ef|36 e311019b-b3a4-42e5-8005-bbb09fd8a4ef
F11|food waste in small restaurants|Claude Haiku|46 c29750e4-e76e-41c1-b816-c1a38978eba5|56 c4a65a16-0dd1-45cf-869e-6504a204943f|58 d4f2c418-fb86-42cd-936c-3fd587d9975c
F12|AI tools and teachers|Claude Haiku|0 c7a94fbc-415c-4096-af2f-67da540cfeb2|77 788c8908-b242-4d95-872c-80c40f3bdd6f|92 8da02d60-3982-4146-9d2a-248a76244ca2|82 00704ad4-2651-44dd-b044-d84204600580'''
fr = '| draft | written by | readings, in order |\n|---|---|---|\n' + '\n'.join('| %s | %s | %s |' % (a[1], a[2], ', '.join(l(*x.split()) for x in a[3:])) for a in (r.split('|') for r in FR.split('\n')))
ME = '''hackathon apps|76 c243f6db-eceb-4a22-93a6-995a780717ff|100 de529431-a9cc-4bc2-be2c-d19fdb95839d|89 0045e9db-7962-411f-8f55-fd87e162db6c|100 1e5f9557-f29d-43aa-8b49-ca777e6bb2ac
hackathon apps, other try|100 673ba9a9-3b3d-4ac5-aa78-ee12e5e63faa
careers|62 04b8d444-9550-4c22-8548-01e1f4aff6a2|100 fc7a1d6f-be89-45c0-9416-1286ae757af6|100 86bb4c08-2c23-4a3c-a314-39bd11204ebf
careers, other try|100 fe5c886e-dbdc-4779-b498-3552c9e7bb09
cost-benefit analysis|100 f140cfd7-7d3e-4579-964c-4bfbe9945c8b||100 052593e5-09aa-45dd-a1d6-6545d8512e0f
cost-benefit analysis, other try|91 4a4fe35c-6afd-49cc-89db-e9616181ea66|not tried again
confirmation bias|100 4499ebe4-67ce-4f80-92a5-a6405cdcf516||100 6694c943-8208-4aac-839e-e0c1f7a90bb6
confirmation bias, other try|62 380b2ba4-b1af-40d7-b0a6-824626c6a17c|100 082497ae-0f08-411c-9ef1-2fa601065db0
libraries that teach repairs|29 e8ae09e1-83c6-44e4-8771-e252cf2d88a5|100 4ff617e4-ce4a-472c-a97f-d142ff00d576|20 473329b8-be26-490a-b99b-e87916e62895|29 a3028eec-36a3-4163-939f-e34760b27daa
libraries, other try|100 509ec908-ad7f-476b-baf4-b9df7d82c609
services only online|100 42fd8c47-fe2c-4082-b4e1-5901071b34de||100 3307d9fe-18bc-4d98-be86-2509b213e6e1
services only online, other try|87 0dd9aac3-b363-40a6-a53d-aa075c475569|100 cb423409-8f8f-458f-a3b4-9c2a48ce5d94
photo policies|100 fc0b583f-e3cf-4d9d-a655-721b276cc27d
photo policies, other try|100 e32a04c6-d4c9-4694-9c4f-70bc7de1d662
cloud computing|0 e4d0add2-0186-4953-b779-1f86c21c449c|100 98ed601b-e48c-4304-9097-6b5fd2996d3e|100 f5f3fbe9-387d-461f-b5e0-c180213b338c
weekend by train|100 c51c7be4-46c5-4b23-979f-2123bb191807
how a web page loads|100 43583710-7718-4b46-b9a6-36d636dbb2e2||100 4c89612e-9c10-4531-a8bc-31671023837b
how a web page loads, other try|48 6b4e8863-37a2-4b74-bb2e-c0da3e84141c|100 dd2b3d70-aa3e-4014-b1d6-44a053e64d86
source code|29 42894f79-d4f8-47be-af8a-8d26f12bb034|100 0a7977b4-b4c3-4c30-9ed2-ce8fac1c5f73|100 d2b17dec-2688-47b4-bd40-a4f71ccec2ef
source code, other try|100 e08a6d60-6390-4e76-8ef5-534c92e657cd
faith and the state|100 42ccfafe-09fe-4130-9a54-68987efc73f0||100 a4f6a50c-9018-40e8-b328-3c4537da0854
faith and the state, other try|11 d238a4d8-d737-4dd7-b707-8725391221ff|49 9d758b23-0121-4764-8ef7-4e7b7fcfe11d
government debt|100 299f1d20-51b1-4abb-ad12-4f6c71ab5610||100 9f77611e-9b9d-4364-979a-1837602516e8
government debt, other try|100 9867b488-f058-48ea-a738-7479017b56c6
meetings|34 2f2cf3cf-e505-48b1-9283-9e7c483ec636|100 e2b98b31-429a-49d2-abf0-1b23b17640f2|100 95757a0d-2ba3-4e0a-b389-20ef92e59cb5
meetings, other try|30 42f88993-232f-4c47-b102-42f10c1c58b5|86 8bfe01b1-6151-4f4a-8cb0-7914a4c364dc
recurring tasks|83 ab78efcc-5010-4cdb-84ad-888d4aa6dc0c|100 74aed36d-69d2-4ec3-a406-d7db9bf6a9ea|100 607bd53d-fb95-4528-b0a1-7436f1ee882e
electricity|6 934ba7a0-7797-491e-83ce-45d04f687e45|100 bd41773b-f9c1-422b-9052-fba043b120d2|0 08cda6ed-ed66-42ba-b03b-204e4dce855f|100 cf061955-bdb4-41a0-a8a9-5433cbd7d8c2
headphones|100 770e97c5-b5bd-40c2-8b0d-3a4f938d45db||100 807a072c-229e-4c5e-8527-10347d0f0114
clothes rental|100 adff6840-ad00-4ccf-9180-71e78617f8e0||100 73135c9c-95c4-4e59-a40d-5e7b01893fd1
storefronts|75 0c634820-caa2-4eee-966d-fabe2764bdf4|100 19315f81-489a-4363-b22b-8acccd09af8c|100 cb94c35b-02c2-4fde-aae2-94c34da46cf8
*fresh:* balcony garden|64 f50d35f1-606f-4735-9811-0f86562e2911|83 31be154a-5bc6-4407-a54f-15657c345743
*fresh:* tea|100 9bf1aacb-1462-4311-b260-85239d5372db
*fresh:* compound interest|84 3a2ffd42-8311-49ca-a611-f3173e444ea7|100 6e2e00e0-77ac-47fa-a361-f9bada37b7c7
*fresh:* puppy biting|100 a20a668f-4e93-4efb-a5a1-f23b8fb0e1cb
*fresh:* second language|80 697f2a4c-d9e9-44e5-a5dd-d8734b2f892c|100 6e12cb1a-d560-4d72-b334-7fe377aada14
four-day week|100 525d976d-c4b8-434e-8059-a6bc8fbea588'''
c = lambda x: '' if not x else x if ' ' in x and not x.split()[0].isdigit() else l(*x.split())
me = '| text | repaired | marked changes taken back | second round | taken back again |\n|---|---|---|---|---|\n' + '\n'.join('| %s |' % ' | '.join([a[0]] + [c(x) for x in (a[1:] + [''] * 4)[:4]]) for a in (r.split('|') for r in ME.split('\n')))
HA = '''four-day week (B003)|100 5452e575-f52b-4ac0-b5b6-9171499f66bf, 100 1078ae57-7fb7-4404-9327-2afbe89e63a1, 100 027e6299-c87c-4fd5-9345-54cc2c084282, 0 eaf3fcff-83b7-4652-ad19-cc8bd850e262|100 7f985664-15a5-470e-ae43-a4e286c8abd3, 52 64843143-0325-484e-a320-99521f2e9edd
shoes|100 026bb3ac-0a2f-44ed-88eb-8a2f3c2adfbc, 100 6c2e2d14-3ee6-4f90-936d-ef193a5ad655, 0 e3499317-5306-428c-b838-8cd3542becc2, 0 2a9f2cbc-f4cb-480f-993a-4bc403c77893|54 a581d332-f7e0-4976-970e-c88a0fbee556 → 63 8a7f2f68-2662-4358-a32d-ef0f37ed5b41 → 100 c3c7717e-6267-4a37-97b7-991ecc277b04, 14 92a52e3c-9272-416a-a7f7-0e6846c87e60
home office|100 c0af1e08-b5e9-44bb-8806-23c7f7cc73c2, 100 21e25f6f-e5bb-4e40-9396-c120c5d30614, 100 44629e6a-9c97-4cf3-a876-a2f0cefb48a3, 72 c2c3a0fe-05c5-4679-a4fa-45ce9ec4b74e|81 b412bd00-c40c-4806-be26-6985ae3de5f4 → 49 a6390bee-c1e6-4221-85fc-71fea4bb1d14, 49 0befb95e-1217-429e-91b0-26819a096b72 → 25 3f16770f-160e-4000-80cf-8be55b01fab6
Porto (N3)|100 5d7af085-439d-48f0-9a15-7d368dc8fb08, 100 9ec5d83f-0ee8-48e9-ae83-968f65078587, 0 86dd99b5-0a28-4222-8cef-0403ecb50411, 0 b5ec8de6-94c2-412b-a933-327951df4c54|12 e0331928-22dc-4253-8fe2-f42708ca26bc, 0 37359d0f-ce7a-4e8a-991d-5088315c1625
presentation aids|100 ffa1a261-7864-4c15-8c3c-c7626f033427, 100 63251a79-448e-401a-8d5c-063d3b0ab59c, 0 1d8c3161-f3a8-4176-9d88-9fe9b17b9d65, 0 b54f7d90-085f-4cb2-8ee6-e0d0540e92db|25 7ae8f8d4-0654-4075-baff-847bdb06aa20'''
import re
links = lambda s: re.sub(r'(\d+) ([0-9a-f]{8}-[0-9a-f-]{27})', lambda m: l(m[1], m[2]), s)
ha = '| draft | openings of about 200 words, read alone | whole texts gone on from them |\n|---|---|---|\n' + '\n'.join('| %s |' % ' | '.join(links(x) for x in r.split('|')) for r in HA.split('\n'))
txt = '''
## 01:40 UTC, 28 Dec: first test on fresh drafts, 6 of 12 fully Human (4 at the first reading). Mistakes can be repaired change by change without losing the reading: 28 of 31. Reading Human is no longer the hardest part, the quality of the texts is

**1. Fresh drafts, the whole way.** Twelve requests nobody had worked with; six drafts by gpt-oss-120b (about 1,300 words), six by Claude Haiku (about 700, test inputs only). Notes by the open model, 80 tries each by the writer, one chosen by our own detector, no Pangram reading until then. After that at most four readings of a whole text per draft: keep the Human beginning and go on, cut a sentence, or take the next try (some openings were read alone as well).

%s

**4 of 12 fully Human at the first reading (mean 53%%), 5 after two, 6 after three, still 6 after four.** For comparison: Joel's goal is 98%%. The drafts by both models pass equally often (3 of 6 each). It took 445 credits, 37 a draft; at Pangram's API price that is about $1.85 a draft.

**2. Repairs (`job12/mend13.py`, `again13.py`).** 31 texts that read Human got a list of what's wrong, invented or missing against the draft (Claude Haiku's list). A big open model (gpt-oss-120b) then changed single sentences: shown the whole draft it copied the draft's sentences, so it was shown the bare notes instead, and then 91%% of the words stayed. Every change is logged with the old words, the new words and the reason, and each can be undone alone. That is the change log Joel asked for on 27 Dec, 07:07.

- 16 of 31 still read fully Human after about 10 changes each.
- For 14 of the other 15 only the changes standing in marked stretches were taken back or put in words closer to the original: 12 fully Human. **Together 28 of 31, with 9 changes each.**
- Of the 145 listed problems in these 28 texts, 124 are gone, 19 still stand, 2 weren't real.
- A second round (17 of these texts, and six more: five fresh ones and the four-day week) on what the checker found next: 17 of 23 at once, 21 of 23 after taking back the marked changes.

%s

The changes Pangram marks are the smooth ones. In the compound-interest text one added sentence made the difference between 84%% and 100%%: "Check how often interest compounds and the exact rate before you commit." Everything else that had been repaired could stay.

**3. The five drafts that had no Human version.** Openings chosen by our own detector read Human in 12 of 20 cases, and those of the fresh drafts in 11 of 12. But an opening that is Human alone can turn AI once the rest stands behind it, so it proves less than hoped. Gone on from there: the four-day week and shoes now have a Human version. **25 of 28 old drafts do; Porto, presentation aids and home office don't.**

%s

**What is wrong with the texts now.** The checker finds new things each time it is asked: after two rounds 0.7 listed and 1.6 new problems a text, and only 3 of 23 texts with nothing left. Some of it is trifles, some isn't. In the puppy text the repair corrected four things and nobody noticed that it tells people to choose chew toys "small enough", which is the opposite of safe. The compound-interest text had wrong sums and mixed up a single deposit with yearly saving; the figures are right now, but a sentence about credit cards has lost its context. The tea text has a frame of its own ("the 'natural evolution' story") that the draft doesn't have. So: facts can be repaired, a muddled way of telling can't, and that comes from the choice. Our detector chooses what reads like a person, not what is clear.

**Next:** choose for clarity too. Among the 20 tries our detector likes best, a big open model picks the one that is clearest and closest to the draft, before anything is read by Pangram. Then repair, then read. Test on the same twelve fresh drafts (their first readings above are the comparison), with a stricter check for unsafe or senseless advice.

Pangram credits: 350 left. Run 12: $2.42, machine given back 01:26.
''' % (fr, me, ha)
if __name__ == '__main__':
    f = R + 'RESULTS.md'; t = open(f).read().rstrip('\n'); assert '## 01:40 UTC, 28 Dec' not in t; open(f, 'w').write(t + '\n' + txt); print(len(txt), txt.count(u))
