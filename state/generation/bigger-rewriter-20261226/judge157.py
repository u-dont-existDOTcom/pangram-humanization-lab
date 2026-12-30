# the four texts after the small changes, held against their drafts by the same judge.   python3 judge157.py
import concurrent.futures as cf, json, re
import ccheck as cc
from source76 import J, cutof, src
C = json.load(open('checks157.json')); O = json.load(open('judge150-r3.json'))
def one(k):
    q = k.split('#')[0]
    for _ in range(3):
        try: x = json.loads(re.search(r'\{.*\}', cc.ask('claude-sonnet-5-6', J % (src(q), cutof(q), C[k]['text'])), re.S)[0], strict=False); return q, {z: x.get(z) or [] for z in ('new', 'changed', 'missing')}
        except Exception: pass
    return q, None
with cf.ThreadPoolExecutor(4) as ex: R = dict(ex.map(one, C))
json.dump(R, open('judge150-s1.json', 'w'), ensure_ascii=False, indent=1)
for q, r in R.items(): print(q, 'before', {z: len(O[q]['judged'][z]) for z in r}, 'after', {z: len(r[z]) for z in r}); print('   NEW', [str(x)[:160] for x in r['new']][:8])
