# small steps of loop.sh.  python steps2.py flat IN OUT | sources K | detdata K | cands K
import glob, json, os, random, sys
J = lambda f: json.load(open(f)); JL = lambda f: [json.loads(l) for l in open(f)]
w = sys.argv[1]; k = int(sys.argv[2]) if w != 'flat' else 0
if w == 'flat': json.dump({'%s#%d' % (q, i): c['t'] or '.' for q, L in J(sys.argv[2]).items() for i, c in enumerate(L)}, open(sys.argv[3], 'w'), ensure_ascii=False)
elif w == 'sources':   # 400 other texts every round: seven of eight ChatGPT's own, one of eight a person's post in ChatGPT's words
    A = {}; [A.update(J('sources-%d.json' % i)) for i in (1, 2, 3)]; n = sorted(q for q in A if q[0] == 'n'); o = sorted(q for q in A if q[0] == 'o'); random.Random(9).shuffle(n); random.Random(9).shuffle(o); t = lambda L, m: [L[(k * m + i) % len(L)] for i in range(m)]
    json.dump({q: A[q] for q in t(n, 350) + t(o, 50)}, open('msrc-%d.json' % k, 'w'), ensure_ascii=False)
elif w == 'detdata':   # the newest rewriter's texts, some of every earlier one's, ChatGPT's own, and as many people's
    g = random.Random(k + 40); H = JL('human.jsonl'); O = JL('old.jsonl'); N = [r for r in JL('nothing.jsonl') if r['part'] == 'det']; R = []
    add = lambda t, y, q, i: R.append(dict(t=t, y=y, g=q, id=i)) if t and len(t.split()) >= 40 else None
    F = J('/tmp/e%d.json' % k); [add(L[0]['t'], 0, 'newest', q[2:]) for q, L in F.items()]
    old = [('out/first.json', 200)] + [(f, 250) for f in ['/tmp/r1.json'] + ['/tmp/e%d.json' % i for i in range(2, k)] if os.path.exists(f)]
    for f, m in old[:1] + old[1:][-3:]: F0 = J(f); [add(F0[q][0]['t'], 0, 'earlier', q[2:]) for q in g.sample(sorted(F0), min(m, len(F0)))]
    [add(r['ai'], 0, 'ChatGPT from nothing', r['id']) for r in g.sample(N, 200)]; [add(r['ai'], 0, 'reworded by ChatGPT', r['id']) for r in g.sample(O, 200)]
    ids = {q[2:] for q in F}; P = [(r['id'], r['human']) for r in O] + [(r['id'], r['t']) for r in H]; same = [p for p in P if p[0] in ids]; rest = [p for p in P if p[0] not in ids]; n = len(R)
    [add(t, 1, 'person', i) for i, t in same + g.sample(rest, max(0, n - len(same)))]
    open('edet-%d.jsonl' % k, 'w').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in R)); print('detector texts', len(R), 'people', sum(r['y'] for r in R), flush=True)
elif w == 'cands':   # all of the eight that have the right length: the laptop checks each for claims and for broken sentences
    # one detector alone gives nearly everything its highest or lowest score by now. Three together still tell better from worse: the first one (nothing earned above 3.2), the one before the newest, and the newest
    import subprocess; from pathlib import Path; S = J('msrc-%d.json' % k); C = J('/tmp/mc%d.json' % k); Zs = [J('/tmp/ms%d.json' % k)]
    for nm in ['det0'] + (['e%d' % (k - 2)] if Path('out/e%d/heldout.json' % (k - 2)).exists() else []): subprocess.run([sys.executable, 'det.py', 'score', 'out/' + nm, '/tmp/f.json', '/tmp/m-%s-%d.json' % (nm, k)], check=True); y = J('/tmp/m-%s-%d.json' % (nm, k)); Zs.append({q: [min(v, 3.2) for v in y[q]] for q in y})
    Z = {q: [round(sum(z[q][i] for z in Zs) / len(Zs), 3) for i in (0, 1)] for q in Zs[0]}; out = {}; al = []; bad = 0
    for q, L in C.items():
        n = len(S[q].split()); X = []
        for i, c in enumerate(L):
            a, b = Z['%s#%d' % (q, i)]; r = len(c['t'].split()) / n; ok = bool(c['ended'] and .82 <= r <= 1.2); bad += not ok; al.append((a + b) / 2)
            X.append(dict(t=c['t'], z=round((a + b) / 2, 3), whole=a, low=b, r=round(r, 2), ok=ok))   # one of the wrong length stays in as a bad example
        X.sort(key=lambda x: -x['z'])
        if sum(x['ok'] for x in X) >= 2: out[q] = dict(source=S[q], c=X)
    m = sum(al) / len(al); sd = (sum((x - m) ** 2 for x in al) / len(al)) ** .5
    json.dump(dict(mean=m, sd=sd, items=out), open('out/mcands-%d.json' % k, 'w'), ensure_ascii=False); print('sources', len(S), 'usable', len(out), 'left out for length or no ending', bad, 'of', len(al), 'middle score %.2f' % sorted(al)[len(al) // 2], 'spread %.2f' % sd, flush=True)
