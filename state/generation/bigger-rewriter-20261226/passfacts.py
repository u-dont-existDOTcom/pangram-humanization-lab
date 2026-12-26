# the strict claim check on the passages that go to Pangram.   python3 passfacts.py CHECKS.json OUT.json
import concurrent.futures as cf, json, os, sys
inp, out = map(os.path.abspath, sys.argv[1:3]); sys.path.insert(0, '/home/joel/claude-work/hip-test/run2'); import drive as d
S = json.load(open('/home/joel/claude-work/hip-test/run2/job/tests-pass.json')); C = json.load(open(inp)); src = lambda q: S[q.split('|')[1].split('#')[0]]
def one(q):
    for _ in range(3):
        try: return q, json.loads(d.ai.ask('gpt-6-luna', d.CHECK.format(a=src(q), b=C[q]['text']), 'low', 5000, True)[0])
        except Exception: pass
    return q, None
with cf.ThreadPoolExecutor(30) as ex: R = dict(ex.map(one, C))
json.dump(R, open(out, 'w'), ensure_ascii=False, indent=1); A = {}
for q, r in R.items():
    if r: A.setdefault(q.split('|')[0], []).append([len(r.get(k) or []) for k in ('missing', 'added', 'changed', 'broken')])
for a, L in A.items(): print(a, len(L), 'missing %.1f added %.1f changed %.1f' % tuple(sum(x[i] for x in L) / len(L) for i in range(3)), '= %.1f' % (sum(sum(x[:3]) for x in L) / len(L)), 'broken %.1f' % (sum(x[3] for x in L) / len(L)), 'with none or one: %d' % sum(sum(x[:3]) <= 1 for x in L))
