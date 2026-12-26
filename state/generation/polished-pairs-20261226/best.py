# the product way: of N tries the 6 our detectors together like best (right length only), then the claim check, then one.   python3 best.py VERSION OUT.json
import concurrent.futures as cf, glob, json, os, subprocess as sp, sys
v, out = sys.argv[1:3]; sys.path.insert(0, '/home/joel/claude-work/hip-test/run2'); import drive as d
R = '/mnt/hdd/home/joel/claude-train/run2/out/many/'; T = json.load(open(R + v + '.json')); S = json.load(open('/home/joel/claude-work/hip-test/run2/job/tests-%s.json' % ('short' if 'short' in v else 'nb'))); N = [os.path.basename(f)[len(v) + 1:-5] for f in glob.glob(R + v + '-*.json') if 'pick' not in f]; Z = {n: json.load(open(R + v + '-%s.json' % n)) for n in N}
c = lambda x: max(-4, min(4.5, x)); m = lambda q: sum(c(Z[n][q][0]) + c(Z[n][q][1]) for n in N) / 2 / len(N); P = {}
for k in T:
    L = [(round(m('%s#%d' % (k, i)), 2), '%s#%d' % (k, i)) for i, x in enumerate(T[k]) if x['ended'] and .82 <= len(x['t'].split()) / len(S[k].split()) <= 1.25]; L.sort(reverse=True); P[k] = L[:6]
def one(q):
    k, i = q.split('#')
    for _ in range(2):
        try: j = json.loads(d.ai.ask('gpt-6-luna', d.CHECK.format(a=S[k], b=T[k][int(i)]['t']), 'low', 5000, True)[0]); return q, j
        except Exception: pass
    return q, None
with cf.ThreadPoolExecutor(24) as ex: E = dict(ex.map(one, [q for k in P for _, q in P[k]]))
n = lambda q: sum(len(E[q].get(x) or []) for x in ('missing', 'added', 'changed')) if E[q] else 20; b = lambda q: len(E[q].get('broken') or []) if E[q] else 5; F = []
for k in P:
    s, q = max(P[k], key=lambda x: x[0] - .12 * n(x[1]) - .08 * b(x[1])); F.append(q); print(k, 'tries', [x[0] for x in P[k]], '->', q, s, 'claims different', n(q), 'broken', b(q))
json.dump(dict(picked=F, checks=E, scores=P), open(R + v + '-picked.json', 'w'), ensure_ascii=False)
json.dump({k: [dict(t=x['t']) for x in T[k]] for k in T}, open('/tmp/mt.json', 'w'), ensure_ascii=False); json.dump({q: [m(q), 0] for q in Z[N[0]]}, open('/tmp/ms.json', 'w'))
print(sp.run(['python3', '/home/joel/claude-work/hip-test/run2/tolist.py', out, '/tmp/mt.json', '/tmp/ms.json', v + ' of %d' % len(T[k])] + F, capture_output=True, text=True).stdout[-130:])
