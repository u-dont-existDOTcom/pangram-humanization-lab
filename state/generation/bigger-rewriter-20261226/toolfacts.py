# the same strict claim check on the commercial tools' rewrites that pass Pangram 4.2 whole (texts stay on the laptop, they carry no licence), and the passages for the comparison of m20 and m47
import concurrent.futures as cf, json, sys
sys.path.insert(0, '/home/joel/claude-work/hip-test/run2'); import drive as d
H = '/home/joel/claude-work/hip-test/'; X = {}; [X.update(json.load(open(H + 'bench/t%d.json' % i))) for i in range(3)]
json.dump(X, open(H + 'run2/job/tools.json', 'w'), ensure_ascii=False)
N = json.load(open(H + 'run2/job/tests-nb.json')); S = json.load(open(H + 'run2/job/tests-short.json')); P = dict(S)
for k, t in N.items():
    if k[0] != 'B': continue
    c = []; j = 0; Q = [p.strip() for p in t.split('\n\n') if p.strip()]
    for i, p in enumerate(Q):
        c.append(p); w = sum(len(x.split()) for x in c)
        if w >= 110 and (len(c) >= 2 or w >= 150):
            if w <= 260: P['%s.%d' % (k, j)] = '\n\n'.join(c)
            j += 1; c = []
json.dump(P, open(H + 'run2/job/tests-pass.json', 'w'), ensure_ascii=False); W = [len(v.split()) for v in P.values()]; print(len(P), 'passages', min(W), max(W), sum(W) / len(W), 'credits a version', sum(-(-w // 100) for w in W), flush=True)
def one(k):
    for _ in range(2):
        try: return k, json.loads(d.ai.ask('gpt-6-luna', d.CHECK.format(a=X['input|' + k[-3:]], b=X[k]), 'low', 5000, True)[0])
        except Exception: pass
    return k, None
with cf.ThreadPoolExecutor(20) as ex: R = dict(ex.map(one, [k for k in X if not k.startswith('input')]))
json.dump(R, open(H + 'bench/tools-facts.json', 'w'), ensure_ascii=False, indent=1); w = lambda s: len(s.split())
for t in ('writehuman', 'emulate'):
    K = [k for k in R if k.startswith(t) and R[k]]; c = lambda q: sum(len(R[k].get(q) or []) for k in K) / len(K); print(t, len(K), 'missing %.1f added %.1f changed %.1f | broken %.1f' % (c('missing'), c('added'), c('changed'), c('broken')), 'each', [sum(len(R[k].get(q) or []) for q in ('missing', 'added', 'changed')) for k in K], 'words', [(w(X['input|' + k[-3:]]), w(X[k])) for k in K])
