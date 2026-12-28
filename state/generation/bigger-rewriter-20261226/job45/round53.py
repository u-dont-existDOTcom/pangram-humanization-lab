# further roomy tries of the sections that still read as AI, and the whole articles put together.   python3 round53.py more READ.json CHECKS.json N | whole READ.json CHECKS.json PROMPTS.json
# READ: {"room:l2|fresh|F03|4#6": 0, ...}
import json, sys, random, hashlib, collections
from room52 import K, O, body, w
import repair38 as r
from sect45 import req
W = json.load(open('/mnt/hdd/home/joel/claude-train/run45/out/texts/gen52.json')); R = json.load(open(sys.argv[2])); h = lambda t: hashlib.sha256(t.encode()).hexdigest(); by = collections.defaultdict(list); C1 = json.load(open('checks101.json')); C0 = json.load(open('checks100.json'))
for k, v in R.items(): a, z = k.split(':'); s, i = z.split('#'); by[s].append((v, a == 'room', a, int(i)))
def text(s, a, i): q, n = s.rsplit('|', 1); n = int(n); return body((W['w' + s] if a == 'room' else O[s])[i]['t'], K[q]['sections'][n - 1]['heading'] if n > 1 else '')
if sys.argv[1] == 'more':
    g = random.Random(53); N = {}
    for s, L in by.items():
        if max(L)[0] >= 97: continue
        X = [i for i, x in enumerate(W['w' + s]) if x['ended'] and i not in [l[3] for l in L if l[1]]]
        for i in g.sample(X, min(len(X), int(sys.argv[4]))): t = text(s, 'room', i); N['room:%s#%d' % (s, i)] = dict(text=t, sha256=h(t))
    json.dump(N, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); print({k: w(x['text']) for k, x in N.items()})
else:
    N = {}; F = {}; last = {}
    for C in (C0, C1):
        for k in C:
            q, tr = k.split(':')[-1].split('#')
            if q[:2] in ('l2', 'e2'): last[q] = [('plain', int(c)) for c in tr]
    for q, T in last.items():
        ch = 0
        for n in range(1, len(T) + 1):
            s = '%s|%d' % (q, n)
            if s in by: v, _, a, i = max(by[s]); T[n - 1] = (a, i); ch += 1
        t = '\n\n'.join(text('%s|%d' % (q, n), a, i) for n, (a, i) in enumerate(T, 1)); k = 'gen45:whole:%s#%s' % (q, ''.join(('r' if a == 'room' else '') + str(i) for a, i in T)); N[k] = dict(text=t, sha256=h(t)); F[k] = r.P % (req(q.split('|', 1)[1]), '\n'.join('- ' + z for z in K[q]['notes']), r.num(t)); print(k, w(t), 'sections of the last round', ch)
    json.dump(N, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); json.dump(F, open(sys.argv[4], 'w'), ensure_ascii=False)
