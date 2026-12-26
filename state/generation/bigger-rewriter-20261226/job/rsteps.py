# steps of rounds3.sh.   python rsteps.py sources K | pairs K | choose K | evalpairs NAME | evalsum NAME
import json, os, random, sys
J = lambda f: json.load(open(f)); JL = lambda f: [json.loads(l) for l in open(f)]; w = lambda s: len(s.split()); D = os.environ.get('LEADERS', 'g1 g2').split(); CAP = float(os.environ.get('CAP', '3.5')); a = sys.argv[1]; k = sys.argv[2]
def passages(t):   # two or three paragraphs together, 100 to 260 words
    c = []; out = []
    for p in [p for p in t.split('\n\n') if p.strip()]:
        c.append(p); n = sum(map(w, c))
        if n >= 100 and (len(c) >= 2 or n >= 150): out += ['\n\n'.join(c)] if n <= 260 else []; c = []
    return out
def score(q, Z): return sum(max(-4, min(CAP, (z[q][0] + z[q][1]) / 2)) for z in Z) / len(Z)
if a == 'sources':   # other texts every round: a third whole, two thirds passages; by six makers' models
    T = JL('rsources.jsonl'); random.Random(77).shuffle(T); n = int(os.environ.get('NSRC', '700')); i = int(k) * n; T = (T + T)[i % len(T):][:n]; g = random.Random(int(k)); S = {}
    for j, x in enumerate(T):
        P = passages(x['t']); S['r%s-%d' % (k, j)] = g.choice(P) if P and j % 3 else x['t']
    json.dump(S, open('rsrc-%s.json' % k, 'w'), ensure_ascii=False); print('sources', len(S), sum(map(w, S.values())) / len(S), flush=True)
elif a == 'pairs':
    S = J('rsrc-%s.json' % k); C = J('/tmp/rc%s.json' % k); P = {'%s#%d' % (q, i): [S[q], c['t']] for q, L in C.items() for i, c in enumerate(L) if c['ended'] and .8 <= w(c['t']) / w(S[q]) <= 1.25}; json.dump(P, open('/tmp/rp%s.json' % k, 'w'), ensure_ascii=False); json.dump({q: v[1] for q, v in P.items()}, open('/tmp/rt%s.json' % k, 'w'), ensure_ascii=False)
elif a == 'pool':   # the sources of all rounds: texts from nothing by five open models and by ChatGPT, 180 to 850 words
    T = []
    for f in sys.argv[3:]: T += [dict(id=x['id'], t=x.get('t') or x.get('ai')) for x in JL(f)]
    T = [x for x in T if 180 <= w(x['t']) <= 850]; open('rsources.jsonl', 'w').write(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in T)); print('texts for the rounds', len(T))
elif a == 'ask':   # to the claim check go the three the detectors like best and two of the others: more isn't needed and costs
    C = J('/tmp/rp%s.json' % k); Z = [J('/tmp/rz%s-%s.json' % (k, d)) for d in D]; Q = {}; g = random.Random(int(k)); [Q.setdefault(q.split('#')[0], []).append(q) for q in C]; out = {}
    for L in Q.values(): L.sort(key=lambda q: -score(q, Z)); [out.__setitem__(q, C[q]) for q in L[:3] + g.sample(L[3:], min(2, len(L[3:])))]
    json.dump(out, open('ask/r%s.tmp' % k, 'w'), ensure_ascii=False); os.rename('ask/r%s.tmp' % k, 'ask/r%s.json' % k); print('TO CHECK', len(out), 'of', len(C), flush=True)
elif a == 'choose':   # better = more like a person for detectors that never saw this rewriter, AND fewer claims different AND no more broken places
    S = J('rsrc-%s.json' % k); C = J('/tmp/rc%s.json' % k); E = J('answer/r%s.json' % k); Z = [J('/tmp/rz%s-%s.json' % (k, d)) for d in D]; out = []; st = []; al = []
    s = {q: score(q, Z) for q in E}; m = sum(s.values()) / len(s); sd = (sum((v - m) ** 2 for v in s.values()) / len(s)) ** .5
    for q, L in C.items():
        X = [(s[u], *E[u], i) for i in range(len(L)) for u in ['%s#%d' % (q, i)] if E.get(u)]; al += X; B = []
        for A in X:
            for R in X:
                if A[0] - R[0] >= .45 * sd and A[1] < R[1] + (1 if A[0] - R[0] > 1.5 * sd and A[1] <= 2 else 0) and A[2] <= R[2] + (0 if A[2] > 1 else 1): B.append(((A[0] - R[0]) / sd + .1 * min(R[1] - A[1], 12) + .15 * min(R[2] - A[2], 5), A[3], R[3], A, R))
        used = set()
        for u, i, j, A, R in sorted(B, reverse=True):
            if i in used or j in used or len(used) >= 4: continue
            used |= {i, j}; out.append(dict(source=S[q], chosen=L[i]['t'], rejected=L[j]['t'])); st.append((A, R))
    open('rsel-%s.jsonl' % k, 'w').write(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in out)); v = lambda z, i: sum(x[z][i] for x in st) / max(1, len(st)); p = lambda i: sum(x[i] for x in al) / len(al)
    print('CHOSEN', k, len(out), 'pairs of', len(C), '| score better %.2f worse %.2f all %.2f spread %.2f | claims better %.1f worse %.1f all %.1f | broken better %.1f worse %.1f all %.1f' % (v(0, 0), v(1, 0), p(0), sd, v(0, 1), v(1, 1), p(1), v(0, 2), v(1, 2), p(2)), flush=True)
elif a == 'evalpairs':
    S = J('tests-pass.json'); C = J('out/texts/pass-%s.json' % k); json.dump({'%s#%d' % (q, i): [S[q], c['t']] for q, L in C.items() for i, c in enumerate(L[:1])}, open('ask/e-%s.tmp' % k, 'w'), ensure_ascii=False); os.rename('ask/e-%s.tmp' % k, 'ask/e-%s.json' % k)
elif a == 'evalsum':
    E = [v for v in J('answer/e-%s.json' % k).values() if v]; Z = {d: J('/tmp/ez-%s.json' % d) for d in D}; print('EVAL', k, 'claims %.2f broken %.2f' % (sum(v[0] for v in E) / len(E), sum(v[1] for v in E) / len(E)), {d: '%.2f, over 0: %.2f' % (sum(x[0] for x in z.values()) / len(z), sum(x[0] > 0 for x in z.values()) / len(z)) for d, z in Z.items()}, flush=True)
