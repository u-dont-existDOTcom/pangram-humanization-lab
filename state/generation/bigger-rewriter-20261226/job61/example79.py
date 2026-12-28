# one finished article to read: text, questions to the author (from his own draft), changes, points left out.   python3 example79.py H04 OUT.md LINK
import json, sys
d, out, link = sys.argv[1:4]; M = json.load(open('mix67.json')); U = json.load(open('units68-hb.json')); F = json.load(open('fresh60.json')); Q = json.load(open('draft-questions73.json'))['new|' + d]['questions']; q = 'hb|fresh|' + d; X = [U['%s|%d' % (q, s)][0] for s in range(1, len(M[q]['sections']) + 1)]
o = ['# Example: one draft all the way through (28 December 2026)', '', '%s, %d words by %s. Pangram: 0%% Human before, [100%% Human after](%s).' % (F[d]['request'], len(F[d]['text'].split()), F[d]['by'].replace('codex:', ''), link), '', '## 1. Questions for the author', '', 'The article works without an answer. Each suggestion can be put in as it stands.', '']
for n, e in enumerate(Q, 1): o += ['**%d. %s** (%s)' % (n, e['question'], e['kind']), ''] + ['> ' + x + '\n>' for x in e['place']] + [''] + ['- ' + g for g in e['suggestions']] + ['']
o += ['## 2. The article', '', '\n\n'.join(('### ' + z['heading'] + '\n\n' if s else '') + x['loop'] for s, (z, x) in enumerate(zip(M[q]['sections'], X))), '', '## 3. What the editor sent back and the writer wrote anew', '']
for x in X:
    for e in x.get('looplog', []): o += ['- **%s**' % e['why'], '  - before: ' + e['old'].replace('\n', ' '), '  - after: ' + (e['new'].replace('\n', ' ') or '(taken out)')]
o += ['', '## 4. Points of the draft that were left out', ''] + ['- ' + c for c in json.load(open('mix63.json'))['h|fresh|' + d]['cut']] + ['', '## 5. The draft', '', F[d]['text'].replace('\n#', '\n###')]; open(out, 'w').write('\n'.join(o) + '\n'); print(len(Q), 'questions', len(' '.join(o).split()), 'words')
