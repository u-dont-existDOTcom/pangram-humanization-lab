R = '../repo/state/generation/bigger-rewriter-20261226/'; u = 'https://www.pangram.com/history/'; l = lambda p, i: '[%s%%](%s%s)' % (p, u, i)
txt = '''
## 04:15 UTC, 28 Dec: cleaned pairs make the writer a little clearer and more correct, but it invents as much as before. Next the points themselves are worked over before anything is written

**The pairs (`fill13.py`).** An open model put 15,308 notes in (24.8 to 27.3 an article), took captions, bylines and biographies out of 23%% of the articles and dropped 372 unclear ones; 5,636 pairs. Counted again on the same 32 articles, the notes now leave out 1.8 facts, 0.8 own experiences and 2.2 other points (before 3.5, 1.1, 2.9): better, not complete.

**The writer (n15, the same 14B).** Claude Haiku's ratings of tries taken at random, twelve fresh drafts:

| | clear (of 10) | senseless | unsafe | wrong | invented | own experiences | missing | liked by our detector |
|---|---|---|---|---|---|---|---|---|
| before, notes as they come | 6.0 | 2.5 | 0.2 | 1.9 | 2.4 | 1.9 | 2.1 | 22%% |
| before, reshaped notes | 5.1 | 3.1 | 0.5 | 1.7 | 2.8 | 1.6 | 4.3 | 41%% |
| **now**, nothing to be added | 6.3 | 2.0 | 0.2 | 1.4 | 3.0 | 1.1 | 2.7 | 9%% |
| **now**, some reasons and asides | 6.5 | 1.6 | 0.2 | 0.9 | 3.0 | 1.6 | 2.2 | 10%% |
| **now**, reshaped notes | 4.8 | 3.2 | 0.2 | 2.1 | 3.6 | 1.2 | 5.2 | 13%% |

So: about half as many wrong statements, fewer senseless sentences, no fewer inventions. The settings "nothing to be added" and "no voice" are followed only in part. Our detector likes the new texts much less, which was to be expected: it judges whose points a text makes, and a writer that keeps closer to the notes shows an assistant's points more openly.

**Pangram likes them better than our detector does.** Four of them (31 credits): puppy biting %s, compound interest %s, tea %s, second language %s. The same four drafts with the clear choice of 02:05: 100, 100, 50, 56%%. The puppy text got through although our detector was against it.

**What follows.** Three times now a text got more faithful and passed less often: the points of an assistant's draft give it away, and a good writer can't hide them. Joel's own edits get through without inventing anything, because he changes the points: he cuts what everybody knows, says why a thing matters, puts first what counts. That belongs before the writing, and it is a job for a big model with judgment, not for the writer.

**Next, on the same machine (`job17/`):** gpt-oss-120b works the notes of 24 drafts over in five ways (strict editor, somebody from the practice, one thought through the whole text, a sceptical reader's questions, few changes), eight tries each. No new facts, names or experiences; every line says which old points it comes from or that it is new, and what was left out is listed with the reason, so the change log comes with it. Our notes detector, which reads bare points, chooses. Then both writers write from the old and the new points, and we see whether they pass more often without getting worse.

The bigger writer (Mistral 24B) is still training. Pangram credits: 162.
''' % (l(100, '67d39534-2545-44d3-a612-908712472278'), l(100, '0cd3e049-f425-4018-85d9-f9377f689b58'), l(45, '031f08fc-0a54-46b5-bf66-420236a371e6'), l(36, 'baa8165e-cf59-4d50-8b24-6acc9bb75d94'))
if __name__ == '__main__':
    f = R + 'RESULTS.md'; t = open(f).read().rstrip('\n'); assert '## 04:15 UTC, 28 Dec' not in t; open(f, 'w').write(t + '\n' + txt)
