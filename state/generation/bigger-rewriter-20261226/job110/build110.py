# the training file: people's texts from the notes of a machine's draft of them, some from their own notes as before, and passages to revise.   python build110.py
import json, random, collections, statistics as st
from build13 import head, VO, mix
from build100 import article, passages
JL = lambda f: [json.loads(l) for l in open(f)]; w = lambda t: len(t.split()); A = []
for x in JL('out/texts/pairs110.jsonl'):
    g = random.Random(x['id'] + '110'); L = list(x['notes']); W = w(x['text'])
    if len(L) < 4: continue
    if g.random() < .3: L = mix(L, g)
    A.append(dict(prompt=head(x['request'], L, g.choice(['many', 'many', 'some', 'none']), g.choice(['many', 'many', 'some', 'none']), VO[x['self'] or 0], W), human=x['text']))
own = JL('notes100.jsonl') + JL('notes80.jsonl'); random.Random(3).shuffle(own); own = [a for a in (article(x, 'o110') for x in own[:1400]) if a][:1200]
V = passages(JL('rev100.jsonl'), 'new', 1300) + passages(JL('rev80.jsonl'), 'old', 1100); T = A + own + V; random.Random(110).shuffle(T)
open('train110.jsonl', 'w').write(''.join(json.dumps(o, ensure_ascii=False) + '\n' for o in T)); print('PAIRS', len(T), 'by way of a draft', len(A), 'from own notes', len(own), 'passages', len(V), 'words %.0f' % st.mean(w(x['human']) for x in A), flush=True); [print('EXAMPLE', x['prompt'], '=>', x['human'][:600], '\n') for x in A[:2]]
