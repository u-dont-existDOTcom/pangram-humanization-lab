# does a bigger detector see what Pangram 4.2 sees better than our small ones? Every whole text and short passage read so far; only a look, nothing is trained on it.   python3 judge2.py
import json
R = '/mnt/hdd/home/joel/claude-train/run2/out/many/'; S7 = ['det0', 'e41', 'e42', 'e43', 'e44', 'e45', 'e46']; D = ['big'] + S7; Z = {d: json.load(open(R + 'past2-%s.json' % d)) for d in D}
H = {'m21|N1#0': .44, 'm21|N2#1': .85, 'm21|B031#0': .22, 'm41|N2#0': .69, 'm41|B031#0': .12, 'm43|N1#2': .82, 'm43|N2#0': .18, 'm43|B014#0': .06, 'm43|B031#1': .08, 'm46|N2#0': .77, 'm46|B042#1': .47}
K = [q for q in Z['big'] if not q.startswith('old:')]; own = lambda q: q.split('|')[1].split('#')[0]
S = [q for q in K if q.startswith('short')]; W = [q for q in K if q not in S and q != 'm43|B003#0']; y = {q: H.get(q, 0) for q in W}
for q in W:
    if q.startswith('m47'): y[q] = {'N2': .72, 'B027': .10, 'B007': .08}.get(own(q), 0)
human = {'N1.0', 'N1.2', 'N2.0', 'N2.1', 'N2.2', 'N3.0', 'N4.2', 'N4.3'}; y.update({q: 1 if own(q) in human else .57 if own(q) == 'N4.1' else 0 for q in S})
def auc(f, Q, t):
    p = [f(q) for q in Q if y[q] > t]; n = [f(q) for q in Q if y[q] <= t]; return '%.2f (%d/%d)' % (sum((a > b) + .5 * (a == b) for a in p for b in n) / (len(p) * len(n)), len(p), len(n)) if p and n else '-'
new = [q for q in W if q.split('|')[0][:3] in ('m21', 'm41', 'm43', 'm46', 'm47')]; m = lambda ds, i: (lambda q: sum(max(-4, min(4.5, Z[d][q][i])) for d in ds) / len(ds))
for name, ds in [('big', ['big'])] + [(d, [d]) for d in S7] + [('all seven small', S7), ('big + seven', D)]:
    for part, i in (('whole', 0), ('lowest', 1)):
        f = m(ds, i) if len(ds) > 1 else (lambda q, d=ds[0], i=i: Z[d][q][i]); print('%-16s %-6s' % (name, part), 'whole texts, all', auc(f, W, .05), '| newest: any Human', auc(f, new, .05), 'over 40%', auc(f, new, .4), '| short', auc(f, S, .9))
for q in sorted(new + S, key=lambda q: -y[q]): print('%-22s %.2f' % (q, y[q]), 'big', Z['big'][q], 'small', [Z[d][q][0] for d in S7])
