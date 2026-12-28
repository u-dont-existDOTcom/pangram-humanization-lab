# the new detector's exam, and what 64 tries and the open editor give.   python3 see18.py
import json, re, collections, statistics as st
import read76 as r
T = '/mnt/hdd/home/joel/claude-train/run18/out/texts/'; J = lambda f: json.load(open(T + f)); w = lambda t: max(1, len(t.split())); rk = lambda x: [st.mean([i for i, z in enumerate(sorted(x)) if z == v]) for v in x]; rho = lambda a, b: st.correlation(rk(a), rk(b)); three = re.compile(r"[\w’'()-]+(?: [\w’'()-]+){0,6}, [\w’'()-]+(?: [\w’'()-]+){0,6},? (?:and|or) [\w’'-]+"); lists = lambda t: len(three.findall(t)) / w(t) * 100
E = J('w16-exam40.json'); X = json.load(open('job18/exam40.json')); W8 = {s: json.load(open(r.H + 'w8-%s.json' % s)) for s in ('n15', 'n16')}; old = {k: W8[k.split(':')[0]][k.split(':', 1)[1]][0] for k in E}
def ap(s, K): a = [s[k] for k in K if r.X[k] >= 95]; b = [s[k] for k in K if r.X[k] < 95]; return st.mean((p > n) + .5 * (p == n) for p in a for n in b)
for n, K in (('all 40', list(E)), ('n16 only', [k for k in E if k.startswith('n16')]), ('n16 fresh', [k for k in E if k.startswith('n16') and 'fresh' in k])):
    z = lambda s: {k: (s[k] - st.mean(s[q] for q in K)) / st.pstdev([s[q] for q in K]) for k in K}; new = {k: E[k][0] for k in K}; o = {k: old[k] for k in K}; li = {k: -lists(X[k]) for k in K}; both = {k: z(new)[k] + z(o)[k] for k in K}; three_ = {k: z(new)[k] + z(o)[k] + z(li)[k] for k in K}
    print(n, ' '.join('%s order %.2f apart %.2f |' % (a, rho([s[k] for k in K], [r.X[k] for k in K]), ap(s, K)) for a, s in (('new', new), ('old', o), ('few lists', li), ('new+old', both), ('new+old+lists', three_))))
O = J('n16x.json'); W = J('w16-n16x.json'); A = J('judged18.json'); F = J('fixed18.json'); G = J('w16-fixed18.json'); D = json.load(open('job18/drafts18.json')); C = collections.defaultdict(list)
for k, v in W.items(): C[k.split('|', 1)[1].rsplit('#', 1)[0]].append((v[0], k))
print('liked (above -0.5):', {s: '%.0f%%' % (100 * st.mean(v[0] > -.5 for k, v in W.items() if k.startswith(s))) for s in ('s0', 's1')})
for d in sorted(C, key=lambda d: -st.mean(x[0] > -.5 for x in C[d])):
    c = sorted(C[d], reverse=True); j = [A[k] for _, k in c if k in A]; n = lambda q: st.mean(len(z.get(q, [])) for z in j)
    print('%-24s liked %3.0f%% best %s | open editor on the ten: clear %.1f senseless %.1f unsafe %.1f wrong %.1f invented %.1f' % (d, 100 * st.mean(x[0] > -.5 for x in c), ' '.join('%.1f' % x[0] for x in c[:4]), st.mean(z['clear'] for z in j), *(n(q) for q in ('senseless', 'unsafe', 'wrong', 'invented'))))
print('repaired', len(F), 'changes %.1f' % st.mean(len(x['log']) for x in F.values()), 'marks before %.1f after %.1f' % (st.mean(W[k[6:].rsplit('~', 1)[0]][0] for k in F), st.mean(G[k][0] for k in F)))
