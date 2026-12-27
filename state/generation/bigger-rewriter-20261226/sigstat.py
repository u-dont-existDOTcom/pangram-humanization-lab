# does any score go with Pangram's readings? Within the same text (the 14B's eight tries of six texts), among the halves, and among the passages of each rewriter (passage by passage between texts, and between rewriters on the same passage)
import json, os, collections
T = '/mnt/hdd/home/joel/claude-train/run4/out/texts/'; L = json.load(open('job4/labels.json')); S = {k: {} for k in L}
for f in ('det0', 'g1', 'g2'):
    if os.path.exists(T + 'sig-%s.json' % f):
        for k, v in json.load(open(T + 'sig-%s.json' % f)).items(): S[k][f + ' whole'] = v[0]; S[k][f + ' lowest stretch'] = v[1]
if os.path.exists(T + 'sig-lm.json'):
    for k, v in json.load(open(T + 'sig-lm.json')).items(): S[k].update(v)
def conc(P, f):   # share of pairs in which the more Human text has the higher score
    n = c = 0
    for a, b in P: n += 1; c += (S[a][f] > S[b][f]) + .5 * (S[a][f] == S[b][f])
    return c / n if n else float('nan'), n
K = list(L); same = lambda g: [(a, b) for a in K for b in K if L[a]['group'] == L[b]['group'] == g and L[a]['share'] >= L[b]['share'] + 15]
W = [(a, b) for a, b in same('whole 14B') if L[a]['within'] == L[b]['within']]; H = same('halves 14B'); cols = [('same text, 14B', W), ('halves', H)] + [('pass. ' + m, same('passages ' + m)) for m in ('m20', 'm47', 'm14', 'm50')]
G = [m for m in ('m20', 'm47', 'm14', 'm50')]; cols.append(('same passage, other rewriter', [(a, b) for a in K for b in K if L[a]['group'].split()[-1] in G and L[b]['group'].split()[-1] in G and L[a]['within'] == L[b]['within'] and L[a]['share'] >= L[b]['share'] + 15]))
F = sorted({f for v in S.values() for f in v}); print(' ' * 24 + ' | '.join('%s (%d)' % (c, len(P)) for c, P in cols)); out = []
for f in F: r = [conc(P, f)[0] for c, P in cols]; out.append((f, r))
for f, r in sorted(out, key=lambda x: -abs(sum(x[1]) / len(x[1]) - .5)): print('%-24s' % f + ' | '.join('%.2f' % x for x in r))
