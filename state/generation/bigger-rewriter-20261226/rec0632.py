R = '../repo/state/generation/bigger-rewriter-20261226/'; u = 'https://www.pangram.com/history/'; l = lambda p, i: '[%s%%](%s%s)' % (p, u, i)
X = '''balcony vegetable garden|63 5a22a483-adff-4b0c-a82b-1326d7ccebf7|0 be3c8947-59a7-476e-b6cc-b32c9a878549
sleep for students|0 fa2b6442-0dd6-4f6c-9afd-8268be1ddc47|0 e2c1abe5-eb94-4142-9820-0a27aebd569c
onboarding remote employees|0 e595e4ac-1cc7-4bc2-975c-594118b1d4f9|39 e2a02e97-cbef-4308-a64d-cabe2929b5be
electric car for a family|88 836f0089-f881-4660-b9c7-0b923f85aef4|33 e675b003-ee87-454f-8ea1-fd2018417f60
job interview|100 480862e6-f520-45b2-8874-559901dfa82a|49 8772f54c-99e0-44da-84b3-9623edc97d74
how tea became British|100 277393ec-1d81-4997-9cba-8c544cca11cd|100 97821b5c-345e-4f28-a21c-c90af4316397
compound interest|100 1f6b7d67-6e80-4b68-a7fe-83e6e1c68fc0|100 128560da-6971-4624-a1e9-f4018e25ba0f
puppy biting|100 f621aabd-0a80-4b58-a04c-e222246020bd|41 8c2fdb93-0d96-41b9-835b-1e82bb136c97
second language as an adult|100 e3cd1a7f-d2da-4648-8444-a865f049703a|0 51fb48b7-cdd5-4d63-ab1c-57eef3d5b556
three days in Istanbul|34 3059501f-d29a-423b-800d-6343a513fce9|0 17ca6a54-374c-4a09-a8a6-eae14b80a8ba
food waste in small restaurants|36 5da27271-9002-4cf2-a251-a33dc38f32b0|0 9072bab3-6568-4877-aa60-b240168fe667
AI tools and teachers|47 85ed5f42-6ef2-41b7-93fe-be1c63e0d60d|100 b02c516d-d4e0-428b-8987-450e329fee2b'''
OLD = '''presentation aids|0 6ee3c417-2f7f-4c85-a1ee-31fbee1aa3fd
home office|0 336e2816-4ec6-46af-8950-f85ccd75cbf0
shoes|91 6200ee9b-9b0a-46cc-9424-1feb705f6cb5
storefronts|0 696cf11c-5e8d-465a-948a-21bf270326c9
four-day week|0 c0c80d64-7424-4c61-8858-285cec411ef6
clothes rental|0 d26eb8c7-760a-4223-ae92-08b4d2c0b4c7
recurring tasks|0 a972715a-9f29-4ff2-b4fc-dc143674b371
emergency fund|0 ddccd592-cf4d-4d36-8018-05cfea540e47
electricity|24 906c21a9-02f9-4bf7-b1a1-c6073f7ef23e
headphones|19 9fcc2f15-a8b3-47d7-9120-ffae61a19320
Porto|0 3b45b031-f828-4fde-bfa1-5f2dfcf83807
meetings|28 f904da05-a1b6-4d01-a74a-51ed11d93062'''
rows = [r.split('|') for r in X.split('\n')]; m = [[int(r[i].split()[0]) for r in rows] for i in (1, 2)]; print([(sum(c) / 12, sum(x >= 95 for x in c)) for c in m]); o = [int(r.split('|')[1].split()[0]) for r in OLD.split('\n')]; print(sum(o) / 12)
tab = '| fresh draft | first text (detector and clarity) | second text (clarity only) |\n|---|---|---|\n' + '\n'.join('| %s | %s | %s |' % (r[0], l(*r[1].split()), l(*r[2].split())) for r in rows) + '\n| **mean, fully Human** | %.0f%%, %d of 12 | %.0f%%, %d of 12 |' % (sum(m[0]) / 12, sum(x >= 95 for x in m[0]), sum(m[1]) / 12, sum(x >= 95 for x in m[1]))
old = '; '.join('%s %s' % (r.split('|')[0], l(*r.split('|')[1].split())) for r in OLD.split('\n'))
txt = '''
## 06:32 UTC, 28 Dec: with 27 more readings the bigger writer's lead shrinks to 5 of 12 against 4 of 12. It writes better, it doesn't pass more often by itself. Our old detector does understand it

Joel opened an account with 3,000 credits at 06:18. 262 of them went into knowing what the bigger writer can do without help.

%s

And one text each, at random, for twelve of the old drafts that have always been hard: none fully Human, mean %.0f%% (%s).

**What it says**
- Over the twelve fresh drafts the first texts give 5 fully Human, mean %.0f%%; the old writer had 4 and 53%% (01:40). The 5 of 9 of 06:00 looked better than it was.
- Chosen by clarity alone: 3 of 12, mean %.0f%%. At random on hard drafts: 0 of 12. So most of the passing still comes from choosing, not from writing.
- What stays: the texts are clearly better (half the senseless sentences, fewer wrong statements) and pass no less often for it.

**A second correction, of 06:00.** We wrote that our old detector doesn't know the new writer's texts. With 40 readings it does: a text that passes has the better mark in 77%% of the comparisons with one that doesn't (order 0.59; marks above -1: 5 of 8 fully Human, below -3: 3 of 24). It was wrong about three of the 24 it marked lowest, and one of these three was the text we had judged it by.

**Rows of bare items again.** Of all the simple counts, "a, b and c" goes most clearly with failing: order -0.55 over all 40, -0.59 within the fresh ones. Clearer texts by Claude Haiku's rating read Human a little less often (-0.31).

**Next** stays as planned and is running (`job18/`): a detector taught with this writer's own texts, 64 tries a draft instead of 16, the best judged and repaired. The 40 readings are the new detector's exam. The start was held up for a quarter of an hour because the writer's file (740 MB) went up slowly from the laptop.
''' % (tab, sum(o) / 12, old, sum(m[0]) / 12, sum(m[1]) / 12)
if __name__ == '__main__':
    f = R + 'RESULTS.md'; t = open(f).read().rstrip('\n'); assert '## 06:32 UTC, 28 Dec' not in t; open(f, 'w').write(t + '\n' + txt)
