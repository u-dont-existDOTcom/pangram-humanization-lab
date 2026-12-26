# which of our detectors sees in whole texts what Pangram 4.2 sees? Human share by Pangram for the 58 whole texts read so far; only a look, nothing is trained on it
import json, itertools
R = '/mnt/hdd/home/joel/claude-train/run2/out/many/'; D = ['det0', 'e41', 'e42', 'e43', 'e44', 'e45', 'e46']; Z = {d: json.load(open(R + 'past-%s.json' % d)) for d in D}
H = {'m21|N1#0': .44, 'm21|N2#1': .85, 'm21|B031#0': .22, 'm41|N2#0': .69, 'm41|B031#0': .12, 'm43|N1#2': .82, 'm43|N2#0': .18, 'm43|B014#0': .06, 'm43|B031#1': .08, 'm46|N2#0': .77, 'm46|B042#1': .47}
K = [q for q in Z['det0'] if q != 'm43|B003#0']; y = {q: H.get(q, 0) for q in K}
def auc(f, S, t):
    p = [f(q) for q in S if y[q] > t]; n = [f(q) for q in S if y[q] <= t]; return round(sum((a > b) + .5 * (a == b) for a in p for b in n) / (len(p) * len(n)), 2)
new = [q for q in K if q.split('|')[0] in ('m21', 'm41', 'm43', 'm46')]
for part, i in (('whole', 0), ('lowest', 1)):
    for d in D: print(part, d, 'all', auc(lambda q: Z[d][q][i], K, .05), '| newest versions only: any Human', auc(lambda q: Z[d][q][i], new, .05), 'over 40%', auc(lambda q: Z[d][q][i], new, .4))
m = lambda ds, i: (lambda q: sum(max(-4, min(4.5, Z[d][q][i])) for d in ds) / len(ds))
for ds in (['e41', 'e42', 'e43'], ['e43', 'e44', 'e45', 'e46'], ['e42', 'e43', 'e44', 'e45', 'e46'], D): print('+'.join(ds), [(p, auc(m(ds, i), new, .05), auc(m(ds, i), new, .4)) for p, i in (('whole', 0), ('lowest', 1))])
for q in sorted(new, key=lambda q: -y[q])[:14]: print(q, y[q], [Z[d][q][0] for d in D])
