# one random finished try of every section, put together under the headings.   python3 join45.py OUT_CHECKS.json REPAIR_PROMPTS.json
import json, random, sys, hashlib, re
import repair38 as r
from sect45 import req, A, B
T = '/mnt/hdd/home/joel/claude-train/run45/out/texts/gen45.json'; O = json.load(open(T)); K = json.load(open('mix45.json')); g = random.Random(45); N = {}; w = lambda t: len(t.split())
def twice(t): L = [x.strip().lower() for x in re.split(r'(?<=[.!?])\s+', t) if len(x.split()) > 7]; return len(L) != len(set(L))
def pick(k): L = [i for i, x in enumerate(O[k]) if x['ended'] and not twice(x['t'])] or [i for i, x in enumerate(O[k]) if x['ended']] or [0]; i = g.choice(L); return i, O[k][i]['t'].strip()
for q, x in K.items():
    P = []; I = []
    for n, s in enumerate(x['sections'], 1):
        i, t = pick('%s|%d' % (q, n)); I.append(i); L = t.split('\n')
        if w(L[0]) < 9 and not L[0].rstrip().endswith('.'): t = '\n'.join(L[1:]).strip()   # the writer's own title goes, the section's heading stands there
        P.append((s['heading'] + '\n\n' if n > 1 else '') + t)
    N['gen45:random:%s#%s' % (q, ''.join(map(str, I)))] = '\n\n'.join(P)
for k in O:
    if k.startswith('r2|'): i, t = pick(k); N['gen45:random:%s#%d' % (k, i)] = t
json.dump({k: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()) for k, t in N.items()}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0); F = {}
for k, t in N.items():
    q = k.split(':')[-1].split('#')[0]; a, i = q.split('|', 1); n = (K[q] if q in K else A[i])['notes']; F[k] = r.P % (req(i), '\n'.join('- ' + z for z in n), r.num(t))
json.dump(F, open(sys.argv[2], 'w'), ensure_ascii=False)
for a in ('l2', 'l1', 'e2', 'r2'): L = [w(t) for k, t in N.items() if ':%s|' % a in k]; print(a, len(L), 'words', L)
print(max(len(x) for x in F.values()))
