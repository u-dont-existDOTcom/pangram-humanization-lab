# the same writer words a person's notes and a model's notes on the same subjects; a detector then learns whose points they are, since the wording is one and the same.   python build8.py prompts | python build8.py detector
import json, random, sys, collections
from build7 import head
JL = lambda f: [json.loads(l) for l in open(f)]; w = lambda s: len(s.split()); SET = [('none', 'none')] * 4 + [('some', 'none')] * 2 + [('some', 'some')] * 2 + [('many', 'some')] * 2
if sys.argv[1] == 'prompts':
    T = {}; [T.setdefault('p|' + x['id'], x['text']) for f in ('src8p.jsonl',) for x in JL(f)]; [T.setdefault('m|' + x['id'], x['text']) for f in ('ai8.jsonl',) for x in JL(f)]; N = {}
    for f, a in (('notes8p.jsonl', 'p|'), ('notes8m.jsonl', 'm|')):
        for x in JL(f): N[a + x['id']] = x
    ids = sorted({k[2:] for k in N if k[0] == 'p'} & {k[2:] for k in N if k[0] == 'm'}); Q = {}; R = {k[2:]: x['request'] for k, x in N.items() if k[0] == 'p'}
    for i in ids:
        g = random.Random(i + '8'); ex, co = g.choice(SET)
        for a in 'pm': x = N[a + '|' + i]; Q[a + '|' + i] = head(R[i], [s for _, s in x['notes']], ex, co, w(T[a + '|' + i]) * (1 if ex == 'none' else 1.15))
    json.dump(Q, open('gen8.json', 'w'), ensure_ascii=False); print('PROMPTS', len(Q), 'subjects', len(ids), flush=True)
else:
    O = json.load(open('worded8.json')); D = []
    for k, v in O.items():
        t = v[0]['t']
        if v[0]['ended'] and w(t) > 80: D.append(dict(t=t, y=int(k[0] == 'p'), g='person' if k[0] == 'p' else 'model', id=k[2:]))
    both = collections.Counter(d['id'] for d in D); D = [d for d in D if both[d['id']] == 2]; random.Random(8).shuffle(D); open('det8.jsonl', 'w').write(''.join(json.dumps(d, ensure_ascii=False) + '\n' for d in D)); print('DETECTOR TEXTS', len(D), flush=True)
