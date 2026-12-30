# the first writing of the twelve: all tries that ended, repeat nothing and have about the length asked for, as in the later rounds (pt144.py)
import json, re
O = json.load(open('/mnt/hdd/home/joel/claude-train/run150/out/texts/gen150.json')); G = json.load(open('job144/gen150.json')); w = lambda t: len(t.split()); U = {}
def twice(t): L = [x.strip().lower() for x in re.split(r'(?<=[.!?])\s+', t) if len(x.split()) > 7]; return len(L) != len(set(L))
def body(t):
    t = t.strip(); z = t.split('\n'); return '\n'.join(z[1:]).strip() if w(z[0]) < 9 and not z[0].rstrip().endswith('.') and len(z) > 2 else t
for s, v in O.items():
    ask = int(re.search(r'words: about (\d+)', G[s])[1]); L = [i for i, x in enumerate(v) if x['ended']]; near = [i for i in L if not twice(v[i]['t']) and .8 * ask < w(body(v[i]['t'])) < 1.25 * ask] or sorted(L, key=lambda i: abs(w(body(v[i]['t'])) - ask))[:2]
    U[s] = [dict(i=i, raw=body(v[i]['t'])) for i in near]
json.dump(U, open('units150.json', 'w'), ensure_ascii=False); print(len(U), 'sections', sum(map(len, U.values())), 'tries', {k.split('|', 2)[2]: len(v) for k, v in U.items()})
