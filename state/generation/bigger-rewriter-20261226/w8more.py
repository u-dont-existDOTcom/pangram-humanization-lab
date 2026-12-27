# where does the new detector agree with Pangram? same content in other words, and the tries of the writer from notes.   python3 w8more.py DIR
import json, re, sys, collections, statistics as st
T = sys.argv[1]; F = '../repo/state/generation/bigger-rewriter-20261226/'; J = lambda f: json.load(open(f)); L = J(F + 'labels.json'); G = J(F + 'flags.json')['readings']; S = {k: v[0] for k, v in J(T + '/w8-lab.json').items()}; R = {k: v[0] for k, v in J(T + '/w8-tries.json').items()}
def pairs(X, gap=0):   # X: (group, human %, score); share of pairs in one group in which the higher score has the higher Human share
    B = collections.defaultdict(list); [B[g].append((h, s)) for g, h, s in X]; n = a = 0
    for q in B.values():
        for i in range(len(q)):
            for j in range(i):
                d = q[i][0] - q[j][0]
                if abs(d) > gap: n += 1; a += ((q[i][1] - q[j][1]) * d > 0)
    return '%.2f of %d' % (a / n, n) if n else '-'
def rk(x): s = sorted(x); return [st.mean([i for i, z in enumerate(s) if z == v]) for v in x]
P = [(v['within'], float(v['share']), S[k]) for k, v in L.items() if v['group'].startswith('passages m')]; print('one passage, four rewriters:', pairs(P), '| gap over 50:', pairs(P, 50))
for a, b in (('m20', 'm47'), ('m14', 'm50'), ('m47', 'm14')): print('   ', a, b, pairs([(v['within'], float(v['share']), S[k]) for k, v in L.items() if v['group'] in ('passages ' + a, 'passages ' + b)]))
W = [(re.sub(r'[-#|.].*', '', str(v['within'])), float(v['share']), S[k]) for k, v in L.items() if v['group'].startswith('whole')]; print('whole drafts, one draft, several rewriters or tries:', pairs(W), '| gap over 50:', pairs(W, 50))
N = []
for k, v in G.items():
    p = k.split('|', 1)
    if p[0] in ('c39', 'c40', 'c41') and p[1] in R: q = p[1].split('|'); N.append((q[0], q[1], re.sub('#.*', '', q[2]), v[0], R[p[1]]))
print('writer from notes:', len(N), 'texts; over all, rank correlation %.2f' % st.correlation(rk([x[3] for x in N]), rk([x[4] for x in N])))
print('   by subject and setting', pairs([(x[0] + x[1] + x[2], x[3], x[4]) for x in N]), '| by subject and origin', pairs([(x[1] + x[2], x[3], x[4]) for x in N]), '| by subject', pairs([(x[2], x[3], x[4]) for x in N]))
for g in sorted({(x[0], x[1]) for x in N}): q = [x for x in N if (x[0], x[1]) == g]; print('   ', g, len(q), 'mean Human %.0f' % st.mean(x[3] for x in q), 'middle score %.2f' % st.median(x[4] for x in q))
M = [x for x in N if x[1] == 'model']; print('   a model\'s points only: rank correlation %.2f' % st.correlation(rk([x[3] for x in M]), rk([x[4] for x in M]))); print(sorted((round(x[4], 1), x[3], x[0], x[2][3:7]) for x in M))
C = [(k.split('|')[-1].split('#')[0], v[0], S[k]) for k, v in G.items() if k.startswith(('c35', 'c36', 'c38')) and k in S]; print('rewriter, one subject, other points or settings:', pairs(C), '| gap over 50:', pairs(C, 50))
if len(sys.argv) > 2:
    Q = J(T + '/w8-marks.json'); B = collections.defaultdict(list); [B[k.rsplit('|', 2)[0]].append((k.rsplit('|', 1)[1], v[0])) for k, v in Q.items()]; n = a = 0
    for q in B.values():
        for x in q:
            for y in q:
                if x[0] == 'H' and y[0] != 'H': n += 1; a += x[1] > y[1]
    print('within one text, Human stretch over marked stretch: %d of %d' % (a, n)); [print('   ', k, [(l, round(s, 1)) for l, s in q]) for k, q in B.items()]
