# made up, different, missing in two states of the nine texts, same judge.   python3 judge160.py OUT.json FILE:ids ...      (FILE a checks file, ids comma list)
import concurrent.futures as cf, json, re, sys
import ccheck as cc
from source76 import J, cutof, src
d = lambda k: k.split('|')[2].split('#')[0]; Q = []
for a in sys.argv[2:]:
    f, ids = a.split(':'); C = json.load(open(f)); Q += [(f, k, C[k]['text']) for k in C if d(k) in ids.split(',')]
def one(q):
    f, k, t = q; s = k.split('#')[0]
    for _ in range(3):
        try: x = json.loads(re.search(r'\{.*\}', cc.ask('claude-sonnet-5-6', J % (src(s), cutof(s), t)), re.S)[0], strict=False); return f, d(k), {z: x.get(z) or [] for z in ('new', 'changed', 'missing')}
        except Exception: pass
    return f, d(k), None
with cf.ThreadPoolExecutor(5) as ex: R = list(ex.map(one, Q))
json.dump(R, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for f, k, r in R: print(f, k, {z: len(r[z]) for z in r} if r else None)
