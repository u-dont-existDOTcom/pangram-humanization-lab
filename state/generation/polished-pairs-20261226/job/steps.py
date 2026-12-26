# the small steps between the big ones.  python steps.py detdata K | flat IN.json OUT.json | cands K
import json, random, sys
J = lambda f: json.load(open(f)); JL = lambda f: [json.loads(l) for l in open(f)]
w = sys.argv[1]
if w == 'flat':   # {key:[{"t"}...]} -> {"key#i":text}
    json.dump({'%s#%d' % (k, i): c['t'] or '.' for k, L in J(sys.argv[2]).items() for i, c in enumerate(L)}, open(sys.argv[3], 'w'), ensure_ascii=False)
elif w == 'detdata':
    k = int(sys.argv[2]); g = random.Random(k + 1); H = JL('human.jsonl'); O = JL('old.jsonl'); N = JL('nothing.jsonl'); R = []
    add = lambda t, y, q, i: R.append(dict(t=t, y=y, g=q, id=i)) if t and len(t.split()) >= 40 else None
    if k == 0:
        F = J('out/first.json')
        for r in H: add(r['t'], 1, 'person', r['id'])
        for r in O: add(r['human'], 1, 'person', r['id']); add(r['ai'], 0, 'reworded by ChatGPT', r['id'])
        for r in N:
            if r['part'] == 'det': add(r['ai'], 0, 'ChatGPT from nothing', r['id'])
        for q, L in F.items(): add(L[0]['t'], 0, 'rewriter on ' + ('reworded' if q.startswith('o:') else 'from nothing'), q[2:])
    else:   # what the newest rewriter writes, with as many people's texts, and some of the older ones so that nothing is forgotten
        F = J('/tmp/r%d.json' % k); F0 = J('out/first.json')
        for q, L in F.items(): add(L[0]['t'], 0, 'round %d on ' % k + ('reworded' if q.startswith('o:') else 'from nothing'), q[2:])
        for q in g.sample(sorted(F0), min(500, len(F0))): add(F0[q][0]['t'], 0, 'first rewriter', q[2:])
        for r in g.sample([r for r in N if r['part'] == 'det'], min(200, sum(r['part'] == 'det' for r in N))): add(r['ai'], 0, 'ChatGPT from nothing', r['id'])
        ids = {q[2:] for q in F}; P = [(r['id'], r['human']) for r in O] + [(r['id'], r['t']) for r in H]; same = [p for p in P if p[0] in ids]; rest = [p for p in P if p[0] not in ids]; n = sum(1 for r in R if not r['y'])
        for i, t in same + g.sample(rest, min(len(rest), max(0, n - len(same)))): add(t, 1, 'person', i)
    open('det-%d.jsonl' % k, 'w').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in R)); print('detector texts', len(R), 'people', sum(r['y'] for r in R), flush=True)
elif w == 'cands':   # the two best and the two worst of six, by our detector, for the claim check on the laptop
    k = int(sys.argv[2]); S = J('sources-%d.json' % k); C = J('/tmp/c%d.json' % k); Z = J('/tmp/s%d.json' % k); out = {}; al = []
    for q, L in C.items():
        n = len(S[q].split()); X = []
        for i, c in enumerate(L):
            a, b = Z['%s#%d' % (q, i)]; r = len(c['t'].split()) / n; X.append(dict(t=c['t'], z=round((a + b) / 2, 3), whole=a, low=b, ok=bool(c['ended'] and .75 <= r <= 1.3), r=round(r, 2)))
        G = sorted((x for x in X if x['ok']), key=lambda x: -x['z']); al += [x['z'] for x in X]
        if len(G) >= 3: out[q] = dict(source=S[q], c=G[:2] + G[-2:] if len(G) > 3 else G)
    m = sum(al) / len(al); sd = (sum((x - m) ** 2 for x in al) / len(al)) ** .5
    json.dump(dict(mean=m, sd=sd, items=out), open('out/cands-%d.json' % k, 'w'), ensure_ascii=False); print('sources', len(S), 'usable', len(out), 'middle score %.2f' % sorted(al)[len(al) // 2], 'spread %.2f' % sd, flush=True)
