# PLAN-KINDS.md: what do the four arms make up, change or leave out? The same judge as always (Claude Sonnet).   python3 facts200.py read OUT.json (the texts that were read) | tries OUT.json (all eight tries of n24)
import collections, concurrent.futures as cf, json, re, statistics as st, sys
import ccheck as cc
from source76 import J, cutof, src
from pt190 import body
N8 = ['N15', 'N16', 'N24', 'N32', 'N38', 'N40', 'N47', 'N49']; w = lambda t: len(t.split()); L = lambda f: json.load(open(f)); T = {}
if sys.argv[1] == 'read':
    A = L('checks200.json'); B = L('checks195.json')
    for d in N8:
        T['raw|' + d] = (d, B['raw|' + d]['text'])
        for arm in ('people', 'example', 'clean', 'n24'):
            if '%s|%s' % (arm, d) in A: T['%s|%s' % (arm, d)] = ('P' + d[1:] if arm == 'people' else d, A['%s|%s' % (arm, d)]['text'])
else:
    X = L('/mnt/hdd/home/joel/claude-train/run200/out/texts/gen201.json')
    for d in N8:
        ks = sorted(k for k in X if k.split('|')[3] == d)
        for i in range(8):
            if all(X[k][i]['ended'] for k in ks): T['try%d|%s' % (i, d)] = (d, '\n\n'.join(body(X[k][i]['t']) for k in ks))
def one(k):
    d, t = T[k]; q = 'hb|fresh|' + d
    for _ in range(4):
        try: x = json.loads(re.search(r'\{.*\}', cc.ask('claude-sonnet-5-6', J % (src(q), cutof(q), t)), re.S)[0], strict=False); return k, {z: x.get(z) or [] for z in ('new', 'changed', 'missing')}
        except Exception: pass
    return k, None
with cf.ThreadPoolExecutor(8) as ex: R = {k: v for k, v in ex.map(one, T) if v}
json.dump(R, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0); G = collections.defaultdict(list)
for k, v in R.items(): G[k.split('|')[0] if sys.argv[1] == 'read' else k.split('|')[1]].append((k, [len(v[z]) for z in ('new', 'changed', 'missing')], w(T[k][1])))
for g, V in G.items():
    print(g, len(V), 'made up %.1f, different %.1f, missing %.1f, words %.0f' % (*(st.mean(v[1][i] for v in V) for i in range(3)), st.mean(v[2] for v in V)), sorted((sum(v[1]), v[0].split('|')[0 if sys.argv[1] != 'read' else 1], v[1]) for v in V)[:8])
