import json, re, collections
R = '../repo/state/generation/bigger-rewriter-20261226/'; u = 'https://www.pangram.com/history/'
A = '''v2 N4 100 49b72f56-883d-403b-a8ff-06f5c24d6e85
v3 N3 0 4516693e-c675-4028-9da3-c1b045ad8f43
v1 N2 0 52050c58-6e62-45c1-a7f4-102e58ae6b93
v1 N1 100 f248c8b0-34e8-4be3-964f-2d744ca4ceb3
v3 B045 0 090f45be-4821-488b-b834-2b6bf91a724c
v2 B041 30 113ed9ad-3937-4d2f-ba8c-f221e4bfb014
v3 B036 100 8a9c27ce-0317-4680-b886-9578f5cf4c61
v3 B031 41 472f5dfd-78f6-4f44-a741-5cd36164a63b
v3 B020 16 201ece15-2088-49b2-886f-6aaba7c4aec2
v3 B014 30 1ac41df3-dfb3-44ba-a068-1986a22b4bc6
v3 B003 0 87e72b16-dce0-4c06-a41f-8fe03647a214
v3 d2d8 79 17c6da15-3b17-44dc-816f-8f5ed59b79ac
v3 cb2d 100 12343172-4aa5-4c10-91d1-ab1d4cb8dc7a
v3 b684 0 97cf6438-1e7a-4cee-a70e-f5a43f43205c
v2 9f7e 0 90bdf382-3c1d-4bc3-b73e-dc63132987e8
v2 6939 0 7689c197-1c51-454f-bf21-91f859e5d6cf
v3 6385 0 65b4505a-92bc-42dd-b6cc-b147a10747bf
v2 1893 0 e4dc7925-9c0e-4913-97fe-db0f969a178f
v1 N3 0 a865e985-ff7f-4fde-92a0-0d2f0a040184
v3 N2 100 544d20a1-2fae-4365-936e-cec3307bf8ce
v3 B045 66 7ec20ebb-396f-4adc-809e-85a47fdafb36
v1 B041 0 8b5eb706-d942-4a45-81be-9be7743a7de9
v3 B031 26 87b3b5dc-e717-405c-a329-f3ccffb91733
v2 B020 41 b3790d11-25f6-48cc-a7ab-59285c0bc744
v3 B014 83 40d9cde3-78f3-4ecc-9222-2412a376f7a1
v3 B003 0 7b113220-dbce-4110-abf7-4ab0f2ecfce0
v1 b684 91 5984c33d-c5df-4404-a0dc-896f41f12a1c
v2 9f7e 0 28ae1444-bd49-4a1a-956b-0c3367c98d36
v3 6939 0 17aa18d5-4539-48ff-9ccf-3101446ff862
v3 6385 100 983789f1-d14e-4c36-821d-5dd1b93f7c99'''
CUT = '''B014 83 40d9cde3-78f3-4ecc-9222-2412a376f7a1 100 f9574b1b-4c6c-4f0a-98ff-5f3b2f28ad15
b684 91 5984c33d-c5df-4404-a0dc-896f41f12a1c 100 cd33cc61-763f-4c66-81b7-17d2333be950'''
ON = '''B020 340 100 7919e9ce-1965-4dd1-b4ae-4e6066baba20
B020 153 61 9a3a313c-8c3f-486d-a88a-2a0444d14736
B031 327 100 31a9f9ff-c3de-4f5f-8867-5556057a9c0a
B045 820 100 e0fa5f8b-099e-4b85-8f5f-cb429ff4eb52
B045 819 49 144c7c05-39be-4c29-a073-fed4a293a074
B041 151 100 b38a6c6d-1565-4d9e-bc6e-b503c24256f6
B041 155 50 cfdbef89-a126-4f2c-aacf-e27384d22205
B014 694 100 276d4ec2-312a-4f76-94d8-588916085788
B014 238 92 0a976bff-c560-4e71-aab8-acac018c767a
b684 563 100 a62925dc-0236-4f32-8e74-99fe4525bf1a
b684 191 0 bbd8513d-87a5-4d07-ab64-6825919eb10c
B003 269 20 b000746f-68db-48b0-9dbd-667fc129f0bd
6939 173 0 cc9b94d5-6f85-4c98-87b1-f0ee0245172a'''
FEW = '''2048 100 7f8a2c59-2d34-4aa0-8d51-8f8902a4d4ef|2048 97 ff13e383-5895-406d-b6bb-d89de74a1854|5f43 84 caef5525-26c2-45d1-8f8e-f83a8770cd76|6385 0 2948635b-3b01-41ab-8fb6-152141375280|6385 21 452e1923-b19a-471e-8212-216b8d386ba1|7e10 33 ec684bfa-3db0-42a6-adb1-c3db6dfe9ff2|7e10 68 f5de36ab-d27f-48c1-9e81-b15b114a5b13|8715 100 e8d54cbd-e7ca-44d9-a6df-60bc58111ec6|8715 100 6232d8ce-840d-41f2-a59f-b8dc12d7b816|b684 0 f421ff82-4499-4a7e-a1a5-b435e2fa978e|b684 0 21b609e1-9a44-4f11-bf8a-871f8fa402bf|b757 100 e895b882-8d41-416b-a055-e79e8b430e47|b757 56 36cd8ddf-f5ef-4fec-a09d-4b42dde223d8|d2d8 100 42fcf7ba-28d9-4ac0-94bf-552a57e9f2c3|d2d8 73 a7d5b041-4bc2-4d41-aa5a-fea95b980eee|B007 42 bcf16bab-ebe2-48dc-9ad2-23596f977d5c|B018 100 bfe121c7-c4fb-42cf-8bc3-abf2d5809ef8|B018 0 5c4087a4-8047-4b70-884f-616e55298d29|B019 100 a1239fd9-54df-48db-b9c3-60503a20e757|B019 0 e7b9af6d-ea7d-4141-ab0e-f06684780068|B020 0 681ad473-1d17-4c13-9237-be88eb4b656f|B027 100 6a48bbb7-495a-43f4-a1d7-8be42b66b7a8|B027 100 c6edfa87-8217-4900-a718-53464cdb0239|B036 20 3880cdf9-41ca-4bee-b155-7b4ea9b4a936|B036 0 72b94392-6858-4bfd-86cd-3a26d86e3f82|B041 18 a8fc2af4-7ffd-42c3-902f-54b24e848ad3|N4 0 ade12b59-34fc-4cf6-8125-a613b84779a0'''
N = dict(N1='lower electricity bills (N1)', N2='noise-cancelling headphones (N2)', N3='Porto (N3)', N4='meetings (N4)', B003='four-day week (B003)', B007='how a web page loads (B007)', B014='clothes rental (B014)', B018='services only online (B018)', B019='libraries that teach repairs (B019)', B020='repairing instead of replacing (B020)', B027='confirmation bias (B027)', B031='a town in a cyclone (B031)', B036='recurring tasks (B036)', B041='emergency fund (B041)', B045='household papers (B045)', d2d8='government debt', cb2d='source code', b684='storefronts', **{'9f7e': 'shoes', '6939': 'home office', '6385': 'faith and the state', '1893': 'presentation aids', '2048': 'hackathon apps', '5f43': 'photo policies', '7e10': 'cloud computing', '8715': 'cost-benefit analysis'}, b757='careers')
l = lambda p, i: '[%s%%](%s%s)' % (p, u, i); T = collections.defaultdict(list); S = dict(v1='without the closing remarks', v2='other order', v3='all three')
for x in A.split('\n'): v, d, p, i = x.split(); T[d].append(l(p, i) + ' ' + S[v])
G = collections.defaultdict(list)
for x in ON.split('\n'): d, w, p, i = x.split(); G[d].append(l(p, i) + ' (kept %s words)' % w)
F = collections.defaultdict(list)
for x in FEW.split('|'): d, p, i = x.split(); F[d].append(l(p, i))
order = [d for d in N if d in T or d in G]
tab = '| draft | notes in another shape | gone on from a Human beginning |\n|---|---|---|\n' + '\n'.join('| %s | %s | %s |' % (N[d], ', '.join(T[d]), ', '.join(G[d])) for d in order)
cut = '; '.join('%s %s → %s' % (N[d], l(a, i), l(b, j)) for d, a, i, b, j in (x.split() for x in CUT.split('\n')))
few = '; '.join('%s %s' % (N[d], ', '.join(v)) for d, v in F.items())
txt = '''
## 23:55 UTC, 27 Dec: keep the beginning that reads Human and let the writer go on from there. 23 of 28 drafts now have a fully Human version. The texts still aren't good enough to hand over

**1. Four more detectors don't help.** They were built on other base models and taught with the tries that had fooled the first one (one of the four failed for want of a program part). On the 45 texts chosen by the first detector they go with Pangram no better than a coin (0.40 to 0.54, the first one 0.63, where 0.5 is a coin). So the choice can't be made much sharper this way.

**2. Rows of bare items are a mark of texts that fail, but choosing against them gains nothing.** Drafts that keep failing have the most of them (Porto 1.6 per 100 words, electricity 1.5, household papers 1.5; careers 0.5, confirmation bias 0.5), and a model's points produce twice as many as a person's (1.67 against 0.82). That fits what Joel said about things named without being explained. But 27 tries chosen for having few of them: 9 fully Human, mean 52%%, no better than before. %s

**3. Notes in another shape help the hard drafts.** For the 18 drafts that kept failing, the notes were given without the general remarks at the end, or in another order, or both with more asides. Chosen tries of these drafts had a mean of 22%% before (3 of 41 fully Human); now 36%% (6 of 30). Four drafts have their first fully Human version: electricity, noise-cancelling headphones, recurring tasks and, without the second training round, source code; faith and the state too.

**4. The end is where it goes wrong, so only the end should be redone.** Two texts were Human down to the last paragraphs. Cutting those paragraphs (one said the same thing a third time) was enough: %s.

Then the general form of it (`contprep.py`, `job11/cont14.py`): keep the part Pangram calls Human, back to the last full paragraph, let the writer go on from there 128 times, choose with our own detector. **6 of 13 fully Human, mean 67%%**, and these are the drafts that nearly always failed. First Human versions of the emergency fund, household papers, the town in a cyclone and repairing instead of replacing.

%s

**Where it stands: 23 of 28 drafts have a fully Human version** (12 at 20:25). Still none: the four-day week, Porto, shoes, presentation aids, home office. This is the count after several tries and several readings per draft, on drafts we have been working with for days. It isn't a pass rate. That needs drafts nobody has touched; twelve are on their way (below).

**What is still wrong with the texts.** Reading Human doesn't make them good. The passing ones have 3 statements that contradict the draft and 3 to 5 invented facts each, and about 10 points missing. The electricity text ends with an invented author's biography, the recurring-tasks one opens with a quotation given to the wrong person, and the cyclone one is partly nonsense and invents an author and wind speeds. None of them could go to a user as it is.

**Not the reason, though it looked like it:** repetition. Passing texts repeat themselves slightly more than failing ones (`repeat.py`), and within one text the marked stretches don't differ much from the others: twice as many "should" and "must", more bare instructions (`within.py`, 46 texts).

**What it would cost.** Pangram asks $0.05 per 100 words through its API ([Pangram](https://www.pangram.com/knowledge-hub/pangram-subscription-tiers)), so one check of an 800-word text is $0.40. A product that checks and goes on three times pays more than $1 a text for the checks. The writing itself costs cents.

**Two things didn't run.** The notes in which every item says what it is for: the small open model only split the rows and left out the reasons, and the writing was stopped to free the machine. The repairs: the big open model (gpt-oss-120b) didn't fit on the disk because the loader fetched a second copy. Both cost about $1.

**Next, running** (`job12/`, $1.50 an hour, about 1.5 hours): twelve fresh drafts go the whole way (six by gpt-oss-120b, six by Claude Haiku, as test inputs only): notes, 80 tries, one reading, then on from the Human beginning, at most four readings each. And 31 passing texts are repaired by the big open model, change by change, each change with its reason and undoable on its own; then we see whether they still read Human.

Pangram credits: 1,612 left. Run 11: $4.95.
''' % (few + '.', cut, tab)
if __name__ == '__main__':
    p = [int(x.split()[2]) for x in A.split('\n')]; print('shapes', len(p), sum(p) / len(p), sum(x >= 95 for x in p)); q = [int(x.split()[2]) for x in ON.split('\n')]; print('on', len(q), sum(q) / len(q), sum(x >= 95 for x in q))
    f = R + 'RESULTS.md'; t = open(f).read().rstrip('\n'); assert '## 23:55 UTC' not in t; open(f, 'w').write(t + '\n' + txt)
