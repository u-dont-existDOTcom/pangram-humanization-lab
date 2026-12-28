R = '../repo/state/generation/bigger-rewriter-20261226/'; u = 'https://www.pangram.com/history/'; l = lambda p, i: '[%s%%](%s%s)' % (p, u, i)
X = '''job interview|64 62386e67-dda0-4b96-a701-1ba70029c3e5|63 f4292047-6660-419a-a52a-267d45a371ce|100 480862e6-f520-45b2-8874-559901dfa82a
sleep for students|20 8c2b204a-fe56-49b5-8b0d-1f0022d8b326|23 953dab08-f962-4aa5-a555-590f5d194556|0 fa2b6442-0dd6-4f6c-9afd-8268be1ddc47
how tea became British|100 fc74af59-c8af-42d6-bbd1-499e7885eb37|50 a629d078-d8be-4030-95d7-a05fa43336f6|100 277393ec-1d81-4997-9cba-8c544cca11cd
compound interest|100 d80acaed-a14b-46ab-9253-be214c32c727|100 5cbd99b1-b76e-4c28-bf48-3382547a34a2|100 1f6b7d67-6e80-4b68-a7fe-83e6e1c68fc0
puppy biting|100 ab658938-ed38-4bf8-90c5-5251e9e8ac7f|100 26d7f625-72dd-400b-b033-76c286c63ba0|100 f621aabd-0a80-4b58-a04c-e222246020bd
second language as an adult|47 840da907-977d-45d9-8b8a-91e8aaede8c8|56 2baef350-8c3a-4087-96e0-53d66ae163f5|100 e3cd1a7f-d2da-4648-8444-a865f049703a
three days in Istanbul|18 29db5675-399d-4373-86ec-c06cb4f23558|0 58a1fd11-8a26-4eff-a0b3-a4bd06d48173|34 3059501f-d29a-423b-800d-6343a513fce9
food waste in small restaurants|46 c29750e4-e76e-41c1-b816-c1a38978eba5|0 d8c1099c-b223-49fd-847b-a2336d351d3c|36 5da27271-9002-4cf2-a251-a33dc38f32b0
AI tools and teachers|0 c7a94fbc-415c-4096-af2f-67da540cfeb2|72 f0975504-71ca-4b6c-aa45-bd2708571ca2|47 85ed5f42-6ef2-41b7-93fe-be1c63e0d60d'''
rows = [r.split('|') for r in X.split('\n')]; m = [[int(r[i].split()[0]) for r in rows] for i in (1, 2, 3)]; mean = ['%.0f%%, %d of 9' % (sum(c) / 9, sum(x >= 95 for x in c)) for c in m]; print(mean)
tab = '| draft | old writer, first choice | old writer, chosen for clarity | bigger writer |\n|---|---|---|---|\n' + '\n'.join('| %s | %s |' % (r[0], ' | '.join(l(*x.split()) for x in r[1:])) for r in rows) + '\n| **mean, fully Human** | %s | %s | **%s** |' % tuple(mean)
txt = '''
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

%s

It is one reading per draft and nine drafts, so the difference (5 against 3) isn't proven. But for the first time a clearer text doesn't pass less often.

**2. That corrects what we wrote at 04:15.** There it said that faithful texts pass less often because an assistant's points give them away. The evidence for that was partly our own detector, which liked the new texts much less (8 to 10%% against 22 to 41%%). Pangram doesn't agree with it here: the second-language text had the worst mark of all from our detector (-3.5) and is 100%% Human. The detector was taught with the old writer's texts and doesn't know the new ones.

**3. Working the points over first (`job17/`) didn't work with this model.** gpt-oss-120b was to change the notes the way an editor would, in five ways. It mostly squeezed them together ("shoe-mood match claim"), and left out the reasons it was asked for; only 570 of 960 plans were usable at all. Our notes detector took 1%% of them for a person's, and the texts written from them were liked no more often. This says nothing about the idea, only about this model and these instructions. It is put aside while the bigger writer moves things forward.

**Next, running (`job18/`, $1.42 an hour, about 2.5 hours):**
1. A detector taught with the *new* writer's texts: it words persons' and assistants' points on 2,200 subjects, 4,400 texts. With the first detector of this kind, choosing among many tries took the old writer to 13 fully Human texts of 29 (20:25).
2. 64 tries for each of 40 drafts, chosen by it.
3. The ten best per draft are judged by a big open model, the two best repaired by it, change by change, so that the whole chain runs without Claude.
4. Then Pangram. For that the account needs new credits: 56 are left, a reading of the twelve fresh drafts takes about 130.

Run 13: $5.40, machine given back at 05:42.
''' % tab
if __name__ == '__main__':
    f = R + 'RESULTS.md'; t = open(f).read().rstrip('\n'); assert '## 06:00 UTC, 28 Dec' not in t; open(f, 'w').write(t + '\n' + txt)
