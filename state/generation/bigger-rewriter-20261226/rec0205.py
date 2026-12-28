R = '../repo/state/generation/bigger-rewriter-20261226/'; u = 'https://www.pangram.com/history/'; l = lambda p, i: '[%s%%](%s%s)' % (p, u, i)
X = '''balcony vegetable garden|100 90f18723-6a59-4432-85de-8d1a20b585e8|0 cfad7fb6-95a2-433c-8baa-8f7efd549816|5 → 8
sleep for students|20 8c2b204a-fe56-49b5-8b0d-1f0022d8b326|23 953dab08-f962-4aa5-a555-590f5d194556|5 → 8
onboarding remote employees|9 1303744b-4028-4732-a5c2-5e878106a1f7|12 80e9dbc0-b97f-4fe7-8895-11faf03703df|7 → 7
electric car for a family|37 9c3e13eb-822a-4d31-aa9a-fdca7f46e1b1|0 75ddcf89-26ea-464d-82b6-259413664b9e|7 → 5
job interview|64 62386e67-dda0-4b96-a701-1ba70029c3e5|63 f4292047-6660-419a-a52a-267d45a371ce|4 → 6
how tea became British|100 fc74af59-c8af-42d6-bbd1-499e7885eb37|50 a629d078-d8be-4030-95d7-a05fa43336f6|4 → 6
compound interest|100 d80acaed-a14b-46ab-9253-be214c32c727|100 5cbd99b1-b76e-4c28-bf48-3382547a34a2|5 → 8
puppy biting|100 ab658938-ed38-4bf8-90c5-5251e9e8ac7f|100 26d7f625-72dd-400b-b033-76c286c63ba0|5 → 7
second language as an adult|47 840da907-977d-45d9-8b8a-91e8aaede8c8|56 2baef350-8c3a-4087-96e0-53d66ae163f5|7 → 7
three days in Istanbul|18 29db5675-399d-4373-86ec-c06cb4f23558|0 58a1fd11-8a26-4eff-a0b3-a4bd06d48173|4 → 5
food waste in small restaurants|46 c29750e4-e76e-41c1-b816-c1a38978eba5|0 d8c1099c-b223-49fd-847b-a2336d351d3c|6 → 6
AI tools and teachers|0 c7a94fbc-415c-4096-af2f-67da540cfeb2|72 f0975504-71ca-4b6c-aa45-bd2708571ca2|2 → 7'''
rows = [r.split('|') for r in X.split('\n')]; a = [int(r[1].split()[0]) for r in rows]; b = [int(r[2].split()[0]) for r in rows]; print(sum(a) / 12, sum(b) / 12, sum(x >= 95 for x in a), sum(x >= 95 for x in b))
tab = '| draft | first choice (detector only) | chosen for clarity too | clear, of 10 |\n|---|---|---|---|\n' + '\n'.join('| %s | %s | %s | %s |' % (r[0], l(*r[1].split()), l(*r[2].split()), r[3]) for r in rows)
txt = '''
## 02:05 UTC, 28 Dec: choosing for clarity makes better texts but fewer pass (2 of 12 instead of 4). Muddle and invention come from the writer itself, so it is trained again on cleaned pairs

**The test (`clear.py`).** For each of the twelve fresh drafts, the 20 tries our detector liked best were rated against the draft by Claude Haiku: how clear, how many senseless sentences, unsafe advice, wrong statements, inventions, own experiences, missing points. The best one went to Pangram (one reading each).

| | clear (of 10) | senseless sentences | unsafe advice | wrong | invented | own experiences | missing | fully Human | mean |
|---|---|---|---|---|---|---|---|---|---|
| first choice, by our detector alone | 5.1 | 2.7 | 0.8 | 2.4 | 3.9 | 3.0 | 3.8 | 4 of 12 | %.0f%% |
| chosen for clarity too | 6.7 | 1.6 | 0.1 | 1.1 | 2.6 | 0.2 | 3.2 | 2 of 12 | %.0f%% |

%s

**What it says.** Among the liked tries the clearer ones are liked a little less by our detector (order -0.27 over all 233), so choosing for one costs the other. And even the best of 20 is only 6.7 of 10. Choosing can't make good what the writer doesn't write.

**Where the muddle and the inventions come from (`pairlook.py`).** 32 of the persons' articles the writer learned from and 32 of its own texts, mixed and read alone: persons 7.2 of 10 with 0.4 senseless sentences, the writer 6.5 with 2.1. So it didn't learn the muddle from them; it can't yet say longer things without losing the thread. The inventions it did learn: the notes it was trained on leave out 3.5 facts, 1.1 own experiences and 2.9 other points of each article. It was shown thousands of times that a good text contains names, figures and memories that aren't in the notes.

**What is done about it, running now (`job13/`, $1.47 an hour, about 3 hours):**
1. An open model puts what is missing into the notes of all 6,045 articles, throws out bylines, author's biographies, links and captions, and says how clear each article is; only those with 7 or more stay.
2. Names, figures and own experiences are never left out of the notes any more. A new setting says how much the writer's own voice appears (none, light, own), so that an invented "I" can be switched off.
3. Two writers are trained on these pairs: the same 14B as before, and a bigger one, Mistral Small 24B (Apache licence, the version before any chat training), because a bigger model should keep the thread better.
4. Measure: clarity, inventions, our detector's liking, on 24 drafts with three settings; then Pangram on the twelve fresh ones.

Pangram credits: 195 left, enough for one such comparison.
''' % (sum(a) / 12, sum(b) / 12, tab)
if __name__ == '__main__':
    f = R + 'RESULTS.md'; t = open(f).read().rstrip('\n'); assert '## 02:05 UTC, 28 Dec' not in t; open(f, 'w').write(t + '\n' + txt)
