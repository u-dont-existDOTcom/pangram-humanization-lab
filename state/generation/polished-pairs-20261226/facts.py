# claims and broken places in the test texts, the same strict check for every version: N1 to N4 and the twelve others, three tries each.   python3 facts.py VERSION ...
import concurrent.futures as cf, json, os, sys
A = sys.argv[1:]; sys.path.insert(0, '/home/joel/claude-work/hip-test/run2'); import drive as d
T = '/mnt/hdd/home/joel/claude-train/run2/out/texts/'; S = json.load(open('/home/joel/claude-work/hip-test/run2/job/tests.json'))
for v in A:
    D = json.load(open(T + v + '.json')); J = [(k, i) for k in D if k[0] in 'NB' for i in range(3)]; f = T + v + '-facts.json'
    if os.path.exists(f): R = json.load(open(f))
    else:
        def one(a):
            try: t, _, _ = d.ai.ask('gpt-6-luna', d.CHECK.format(a=S[a[0]], b=D[a[0]][a[1]]['t']), 'low', 5000, True); return '%s#%d' % a, json.loads(t)
            except Exception: return '%s#%d' % a, None
        with cf.ThreadPoolExecutor(24) as ex: R = dict(ex.map(one, J))
        json.dump(R, open(f, 'w'), ensure_ascii=False, indent=1)
    ok = [r for r in R.values() if r]; n = len(ok); c = lambda k: sum(len(r.get(k) or []) for r in ok) / n
    print('%-4s per text: missing %.1f added %.1f changed %.1f = %.1f | broken %.1f' % (v, c('missing'), c('added'), c('changed'), c('missing') + c('added') + c('changed'), c('broken')), '| N1-4', {q: sum(len(r.get(k) or []) for k in ('missing', 'added', 'changed')) for q, r in R.items() if r and q[0] == 'N'}, flush=True)
