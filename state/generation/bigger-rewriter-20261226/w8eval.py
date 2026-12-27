# do our detectors' scores go with Pangram's readings?   python3 w8eval.py SCORES.json     (scores: higher = more like a person's points)
import json, sys, re, collections, statistics as st
F = '../repo/state/generation/bigger-rewriter-20261226/'; L = json.load(open(F + 'labels.json')); G = json.load(open(F + 'flags.json'))['readings']; S = json.load(open(sys.argv[1]))
def auc(p, n):
    if not p or not n: return None
    return sum((a > b) + .5 * (a == b) for a in p for b in n) / (len(p) * len(n))
R = {}   # key -> (human %, marked %, group, subject)
for k in S:
    if k in L: v = L[k]; R[k] = (float(v['share']), None, v['group'], str(v['within']))
    elif k in G: p = k.split('|'); sub = re.sub(r'#\d+$', '', p[-1]); R[k] = (G[k][0], G[k][1], '|'.join(p[:-1]), sub)
print('texts with a reading and a score', len(R))
v = lambda k, i: S[k][i] if isinstance(S[k], list) else S[k]
for i, name in ((0, 'whole text'), (1, 'lowest stretch')):
    print('==', name); K = list(R)
    for t, ok in (('fully Human against the rest', lambda h: h >= 99.5), ('over half Human against under', lambda h: h > 50)):
        a = auc([v(k, i) for k in K if ok(R[k][0])], [v(k, i) for k in K if not ok(R[k][0])]); w = [0, 0]; ws = [0, 0]
        B = collections.defaultdict(list); C = collections.defaultdict(list)
        for k in K: B[R[k][3]].append(k); C[(R[k][2], R[k][3])].append(k)
        for D, o in ((B, w), (C, ws)):
            for q in D.values():
                for x in q:
                    for y in q:
                        if ok(R[x][0]) and not ok(R[y][0]): o[1] += 1; o[0] += (v(x, i) > v(y, i)) + .5 * (v(x, i) == v(y, i))
        print('%-32s all %.2f | within a subject %.2f of %d pairs | within subject and setting %s of %d' % (t, a, w[0] / max(1, w[1]), w[1], '%.2f' % (ws[0] / ws[1]) if ws[1] else '-', ws[1]))
    byg = collections.defaultdict(list)
    for k in K: byg[R[k][2]].append(k)
    for g, q in sorted(byg.items(), key=lambda z: -len(z[1])):
        a = auc([v(k, i) for k in q if R[k][0] >= 99.5], [v(k, i) for k in q if R[k][0] < 99.5])
        if len(q) >= 12: print('   %-38s n %3d Human %3d  middle score %6.2f  tells Human %s' % (g[:38], len(q), sum(R[k][0] >= 99.5 for k in q), st.median(v(k, i) for k in q), '%.2f' % a if a is not None else '-'))
    z = [k for k in K if R[k][1] is not None or (k in G and R[k][0] >= 99.5)]; pl = [v(k, i) for k in z if R[k][0] < 100 and (R[k][1] or 0) < 50]; hz = [v(k, i) for k in z if R[k][0] < 100 and (R[k][1] or 0) >= 50]; hu = [v(k, i) for k in z if R[k][0] >= 99.5]
    print('   marks: plain AI %.2f (%d), humanized %.2f (%d), Human %.2f (%d); humanized over plain %.2f, Human over humanized %.2f' % (st.median(pl), len(pl), st.median(hz), len(hz), st.median(hu), len(hu), auc(hz, pl), auc(hu, hz)))
