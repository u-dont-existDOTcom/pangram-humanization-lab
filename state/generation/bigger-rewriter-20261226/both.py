# the detector on texts (w8) and the one on bare notes (w8n) against Pangram's readings of the writer's texts, and which tries they like.   python3 both.py DIR [--picks OUT.json]
import json, re, sys, collections, statistics as st
T = sys.argv[1]; F = '../repo/state/generation/bigger-rewriter-20261226/'; J = lambda f: json.load(open(f)); G = J(F + 'flags.json')['readings']
G.update({'c43|' + k: [v, None] for k, v in {'ms|nb|N3#12': 10, 'ms|nb|B036#14': 0, 'ms|nb|B027#11': 100, 'ms|nb|B019#9': 100, 'ms|nb|B041#4': 0}.items()})
old = {k: v[0] for k, v in J(T + '/w8-tries.json').items()}; big = {k: v[0] for k, v in J(T + '/w8-big.json').items()}; sec = {k: v[0] for k, v in J(T + '/w8-sections.json').items()}; N = {k: v[0] for k, v in J(T + '/w8n-alltries.json').items()}
# big8 and the first tries share keys ("ms|..#i"): notes9 put big8, sections, tries8l into one dictionary, so the later file wins where a key is in both
O1 = J('n14-gen7.json'); clash = {'%s#%d' % (k, i) for k, v in O1.items() for i in range(len(v))}
def rk(x): s = sorted(x); return [st.mean([i for i, z in enumerate(s) if z == v]) for v in x]
rho = lambda a, b: st.correlation(rk(a), rk(b)) if len(a) > 3 else 0
X = []
for k, v in G.items():
    c, q = k.split('|', 1)
    if c in ('c39', 'c40', 'c41') and q in old and q in N: X.append((q, v[0], old[q], N[q]))
print('writer texts with both scores', len(X)); M = [x for x in X if '|person|' not in x[0]]
for name, Y in (('all', X), ("a model's points", M), ('  subjects only', [x for x in M if '|model|' in x[0]])): print(name, len(Y), 'text %.2f' % rho([x[2] for x in Y], [x[1] for x in Y]), 'notes %.2f' % rho([x[3] for x in Y], [x[1] for x in Y]), 'both %.2f' % rho([x[2] + x[3] for x in Y], [x[1] for x in Y]))
for x in sorted(M, key=lambda x: -(x[2] + x[3])): print('  %5.1f %5.1f  %3d  %s' % (x[2], x[3], x[1], x[0]))
free = [k for k in big if k not in clash and k in N]; print('new tries with both', len(free)); C = collections.defaultdict(list)
for k in free: C[k.split('|', 1)[1].split('#')[0]].append((big[k] + N[k], big[k], N[k], k))
for k in sec:
    if k in N: C[k.split('|', 1)[1].split('#')[0]].append((sec[k] + N[k], sec[k], N[k], k))
for r, q in sorted(C.items()): q.sort(reverse=True); print(r[:20], ' '.join('%s(%.1f %.1f)' % (z[3].split('|')[0] + z[3].split('#')[1], z[1], z[2]) for z in q[:4]), '| notes over 0: %d of %d' % (sum(z[2] > 0 for z in q), len(q)))
