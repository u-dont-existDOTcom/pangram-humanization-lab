# one finished article with its log and the questions to its author, to read.   python3 example74.py ARM DRAFT OUT.md
import json, sys
arm, d, out = sys.argv[1:4]; M = json.load(open('mix67.json')); R = json.load(open('units68-%s.json' % arm)); S = {}
try: S = json.load(open('units68-%s.json.state' % arm))
except Exception: pass
F = json.load(open('fresh60.json')); q = '%s|fresh|%s' % (arm, d); body = []; log = []; Q = []
for s, z in enumerate(M[q]['sections'], 1):
    x = R['%s|%d' % (q, s)][min(S.get('%s|%d' % (q, s), 0), len(R['%s|%d' % (q, s)]) - 1)]; body.append(('## %s\n\n' % z['heading'] if s > 1 else '') + x['screened']); log += [(a, e) for a in ('log1', 'log2', 'log3') for e in x[a]]; Q += x['questions']
o = ['# The article\n', '\n\n'.join(body), '\n\n---\n\n# Questions for you\n', 'The article works without an answer. Each suggestion can be put in as it stands.\n' if Q else 'None.']
for n, e in enumerate(Q, 1): o += ['\n**%d. %s** (%s)\n' % (n, e['question'], e['kind']), '> %s\n' % ' … '.join(e['place'])] + ['- %s' % g for g in e['suggestions']]
o += ['\n\n---\n\n# What was changed after writing\n'] + ['- **%s**\n  - before: %s\n  - after: %s' % (e['why'], e['old'], e['new'] or '(taken out)') for _, e in log]
o += ['\n\n---\n\n# Points of your draft that were left out\n'] + ['- %s' % c for c in json.load(open('mix63.json'))['h|fresh|' + d]['cut']] + ['\n\n---\n\n# Your draft\n', F[d]['text']]; open(out, 'w').write('\n'.join(o)); print(out, len(Q), 'questions', len(log), 'changes')
