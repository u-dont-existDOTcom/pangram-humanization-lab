# the exam: do the new detectors go with Pangram's readings, also on texts that were chosen by the first one?   python3 council.py
import json, re, collections, statistics as st, itertools
H = '/mnt/hdd/home/joel/claude-train/'; J = lambda f: json.load(open(f)); E = J('exam.json'); D = {}
for n in ('da', 'dc', 'dd'):
    x = {k: v[0] for k, v in J(H + 'run11/out/texts/%s-exam11.json' % n).items()}; p = J(H + 'run11/out/texts/%s-pool11.json' % n)
    for k in E:
        if k.startswith('half|'):
            r, i = k[5:].split('#'); q = 'half10|h1|%s#%s' % (r, i)
            if q in p: x[k] = p[q][0]
    D[n] = x
# the first detector's scores on the same texts
W = {}; a = J(H + 'run8b/out/texts/w8-tries.json'); b = J(H + 'run8b/out/texts/w8-big.json'); m = J(H + 'run10/out/texts/w8-many10.json'); h = J(H + 'run10/out/texts/w8-half10.json'); p2 = J(H + 'run9/out/texts/w8-p2.json'); N = {}; na = J(H + 'run8b/out/texts/w8n-alltries.json'); nm = J(H + 'run10/out/texts/w8n-many10.json'); nh = J(H + 'run10/out/texts/w8n-half10.json'); n2 = J(H + 'run9/out/texts/w8n-p2.json')
O1 = J('n14-gen7.json'); first = lambda q: q.split('#')[0] in O1 and int(q.split('#')[1]) < len(O1[q.split('#')[0]])
for k in E:
    g, q = k.split('|', 1); r = q.split('|', 1)
    if g == 'n14many': W[k] = m[q][0]; N[k] = nm.get(q.replace('#', '~') + '#0', [None])[0]
    elif g == 'half': z = 'h1|' + q; W[k] = h[z][0]; N[k] = nh.get(z.replace('#', '~') + '#0', [None])[0]
    elif g == 'p2': W[k] = p2[q][0]; N[k] = n2.get(q, [None])[0]
    elif g == 'n14':
        t = E[k][0]; new = b.get(q); W[k] = (a.get(q) or new or [None])[0]; N[k] = na.get(q, [None])[0]
        if new and a.get(q): W[k] = None if not first(q) else W[k]
D['w8'] = {k: v for k, v in W.items() if v is not None}; D['w8n'] = {k: v for k, v in N.items() if v is not None}
def rk(x): s = sorted(x); return [st.mean([i for i, z in enumerate(s) if z == v]) for v in x]
rho = lambda x, y: st.correlation(rk(x), rk(y)) if len(set(x)) > 2 and len(set(y)) > 1 else float('nan')
auc = lambda p, n: sum((x > y) + .5 * (x == y) for x in p for y in n) / (len(p) * len(n)) if p and n else float('nan')
three = ('da', 'dc', 'dd'); C = {'lowest of 3': lambda k: min(D[n][k] for n in three), 'mean of 3': lambda k: st.mean(D[n][k] for n in three), 'lowest of 3 and notes': lambda k: min([D[n][k] for n in three] + [D['w8n'][k]]), 'mean of 3 + notes/2': lambda k: st.mean(D[n][k] for n in three) + .5 * D['w8n'][k]}
G = {'all but p2': lambda k: not k.startswith(('p2', 'sect')), 'not chosen (n14, no picks)': lambda k: k.startswith('n14|') and '|person|' not in k, 'chosen (n14many + half)': lambda k: k.startswith(('n14many', 'half')), 'round 2 (p2)': lambda k: k.startswith('p2')}
if __name__ == '__main__':
    for g, f in G.items():
        K = [k for k in E if f(k) and all(k in D[n] for n in D)]; y = [E[k][1] for k in K]; print('==', g, len(K), 'fully Human', sum(v >= 99.5 for v in y))
        for n, s in [(n, D[n].get) for n in D] + list(C.items()): x = [s(k) for k in K]; print('   %-24s order %.2f  fully Human against rest %.2f' % (n, rho(x, y), auc([a for a, b in zip(x, y) if b >= 99.5], [a for a, b in zip(x, y) if b < 99.5])))
    K = [k for k in E if k.startswith(('n14many', 'half')) and all(k in D[n] for n in D)]
    for k in sorted(K, key=lambda k: -C['mean of 3'](k)): print('%4d  %s  w8 %.1f notes %.1f  %s' % (E[k][1], ' '.join('%5.1f' % D[n][k] for n in three), D['w8'][k], D['w8n'][k], k))
