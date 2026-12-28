# several versions of the same texts side by side: facts against the notes (Claude Sonnet) and how they read (Claude Haiku, three times, versions mixed).   python3 measure49.py GEN MIX.json CHECKS.json CHECKS.json ...
import json, re, sys, random, collections, statistics as st, concurrent.futures as cf
GEN, MIX = sys.argv[1:3]; F = sys.argv[3:]; sys.argv = ['x', 'rate', GEN, 'none.json']
import rate33 as r, ccheck as c
from true46q import Q, js
M = json.load(open(MIX)); C = [json.load(open(f)) for f in F]; idx = lambda k: k.split(':')[-1].split('#')[0]
def note(q): return (M[q] if q in M else M[q.split('|', 1)[1]])['notes']
def facts(j):
    n, k, t = j; q = Q % ('\n'.join('- ' + z for z in note(idx(k))), t)
    for _ in range(3):
        try: x = js(c.ask('claude-sonnet-5-6', q)); return n, k, x
        except Exception: pass
    return n, k, None
V = collections.defaultdict(list); [V[idx(k)].append((str(n) + '|' + k, x['text'])) for n, D in enumerate(C) for k, x in D.items()]; g = random.Random(9); R = collections.defaultdict(list)
with cf.ThreadPoolExecutor(9) as ex:
    A = list(ex.map(facts, [(n, k, x['text']) for n, D in enumerate(C) for k, x in D.items()]))
    for z in ex.map(r.one, [(q.split('|', 1)[1], g.sample(v, len(v))[j:j + 4]) for q, v in V.items() for _ in range(3) for j in range(0, len(v), 4)]): [R[k].append(x) for k, x in z.items()]
json.dump(dict(facts=[[n, k, x] for n, k, x in A], read=R), open('m49-%s.json' % re.sub(r'\W', '', ''.join(F))[-40:], 'w'), ensure_ascii=False)
for n, f in enumerate(F):
    X = [x for m, _, x in A if m == n and x]; Z = [x for k, v in R.items() if k.startswith('%d|' % n) for x in v]
    print(f, 'texts', len(X), '| new facts %.1f changed %.1f |' % (st.mean(len(x['new']) for x in X), st.mean(len(x['changed']) for x in X)), ' '.join('%s %.1f' % (q, st.mean(x[q] for x in Z)) for q in r.f + ('words',)))
