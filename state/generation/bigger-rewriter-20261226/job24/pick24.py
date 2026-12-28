# one finished try at random for every prompt, no choosing.   python3 pick24.py NAME CHECKS.json arm arm ...
import json, random, sys, hashlib
O = json.load(open('/mnt/hdd/home/joel/claude-train/run24/out/texts/%s.json' % sys.argv[1])); g = random.Random(24); w = lambda t: len(t.split()); N = {}
P = {k: g.choice([i for i, x in enumerate(v) if x['ended']] or [0]) for k, v in sorted(O.items())}
for a in sys.argv[3:]:
    for k in O:
        if k.startswith(a + '|'): t = O[k][P[k]]; N['%s:%s#%d' % (sys.argv[1], k, P[k])] = dict(text=t['t'], sha256=hashlib.sha256(t['t'].encode()).hexdigest()); print(k, P[k], w(t['t']), '' if t['ended'] else 'NOT FINISHED')
json.dump(N, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0); print(len(N), sum(w(x['text']) for x in N.values()), 'words')
