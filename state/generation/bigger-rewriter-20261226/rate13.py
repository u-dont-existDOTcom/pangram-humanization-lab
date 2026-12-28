# the new writers against the old one on the twelve fresh drafts, same editor's questions as clear.py: two tries at random and the three our detector likes best, for every setting.
#   python3 rate13.py rate OUT.json n15 [n16] [half]   |   python3 rate13.py show OUT.json   |   python3 rate13.py pick OUT.json CHECKS.json n15
import json, re, sys, os, random, hashlib, collections, statistics as st, concurrent.futures as cf
H = '/mnt/hdd/home/joel/claude-train/'; J = lambda f: json.load(open(f)); w = lambda t: max(1, len(t.split())); D = J(H + 'run12/out/texts/drafts-all.json'); SRC = dict(half=(H + 'run12/out/texts/fresh12.json', H + 'run12/out/texts/w8-fresh12.json'), n15=(H + 'run13/out/texts/n15.json', H + 'run13/out/texts/w8-n15.json'), n16=(H + 'run13/out/texts/n16.json', H + 'run13/out/texts/w8-n16.json')); f = ('clear', 'senseless', 'unsafe', 'wrong', 'invented', 'own', 'missing'); sha = lambda t: hashlib.sha256(t.encode()).hexdigest()
src = open('clear.py').read(); P = re.search(r'P = """(.*?)"""', src, re.S)[1]; score = lambda z: z['clear'] - z['senseless'] * .7 - 2 * z['unsafe'] - .7 * z['wrong'] - .7 * z['invented'] - .4 * z['own'] - .15 * z['missing']
def tries(s):
    O, W = J(SRC[s][0]), J(SRC[s][1]); T = {}
    for k, v in O.items():
        if '|fresh|' in k:
            for i, x in enumerate(v): T['%s:%s#%d' % (s, k, i)] = dict(t=x['t'], ok=x['ended'], w8=W['%s#%d' % (k, i)][0], d=k.split('|')[-1], set=k.split('|')[0], r=w(x['t']) / w(D[k.split('|')[-1]]))
    return T
def one(j):
    import ccheck as c
    d, B = j; p = P.format(n=len(B), d=D[d]) + ''.join('\n=== ARTICLE %d ===\n%s\n' % (i + 1, x[1]) for i, x in enumerate(B))
    for _ in range(3):
        try: Z = json.loads(re.search(r'\{.*\}', c.ask('claude-haiku-5-5', p), re.S).group(0)); return {B[int(q) - 1][0]: v for q, v in Z.items()}
        except Exception as e: err = e
    print('lost', repr(err)[:100]); return {}
if __name__ == '__main__':
    if sys.argv[1] == 'rate':
        g = random.Random(5); by = collections.defaultdict(list); why = {}
        for s in sys.argv[3:]:
            T = tries(s); C = collections.defaultdict(list); [C[(x['d'], x['set'])].append(k) for k, x in T.items() if x['ok'] and x['r'] <= 1.8]
            for (d, _), ks in C.items():
                a = g.sample(ks, min(2, len(ks))); b = [k for k in sorted(ks, key=lambda k: -T[k]['w8']) if T[k]['r'] >= .5][:3]
                for k in dict.fromkeys(a + b): by[d].append((k, T[k]['t'])); why[k] = ('random' if k in a else '') + (' top' if k in b else '')
        Q = []
        for d, L in by.items(): g.shuffle(L); Q += [(d, L[i:i + 4]) for i in range(0, len(L), 4)]
        A = {}
        with cf.ThreadPoolExecutor(8) as ex: [A.update(r) for r in ex.map(one, Q)]
        old = J(sys.argv[2]) if os.path.exists(sys.argv[2]) else {}; old.update({k: dict(v, how=why[k]) for k, v in A.items()}); json.dump(old, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0); print('rated', len(A), 'of', sum(map(len, by.values())))
    A = J(sys.argv[2]); T = {}; [T.update(tries(s)) for s in SRC if any(k.startswith(s + ':') for k in A)]
    if sys.argv[1] in ('rate', 'show'):
        for h in ('random', 'top'):
            G = collections.defaultdict(list); [G[(k.split(':')[0], T[k]['set'])].append(z) or G[(k.split(':')[0], 'all')].append(z) for k, z in A.items() if h in z['how']]
            for q in sorted(G): print('%-6s %-5s %-4s %3d ' % (h, *q, len(G[q])), ' '.join('%s %.1f' % (a, st.mean(z[a] for z in G[q])) for a in f))
        for s in {k.split(':')[0] for k in A}:
            for e in sorted({x['set'] for k, x in T.items() if k.startswith(s + ':')}):
                L = [x for k, x in T.items() if k.startswith(s + ':') and x['set'] == e]; print(s, e, 'liked %.0f%%' % (100 * st.mean(x['w8'] > -.5 for x in L)), 'median %.1f' % st.median(x['w8'] for x in L), 'length x%.2f' % st.median(x['r'] for x in L), 'finished %.0f%%' % (100 * st.mean(x['ok'] for x in L)), 'per draft', ' '.join('%s %.0f' % (d, 100 * st.mean(x['w8'] > -.5 for x in L if x['d'] == d)) for d in sorted(D)))
    if sys.argv[1] == 'pick':
        N = {}; new = []
        for d in sorted(D):
            c = [k for k in A if k.startswith(sys.argv[4] + ':') and T[k]['d'] == d and .55 <= T[k]['r'] <= 1.7]; l = [k for k in c if T[k]['w8'] > -.5]; l = l if len(l) >= 2 else sorted(c, key=lambda k: -T[k]['w8'])[:3]; z = max(l, key=lambda k: score(A[k]) + .8 * min(T[k]['w8'], 3)); new.append(A[z]); N[z] = dict(text=T[z]['t'], sha256=sha(T[z]['t'])); print(d, 'among', len(l), z, 'w8 %.1f x%.2f' % (T[z]['w8'], T[z]['r']), ' '.join('%s %s' % (a, A[z][a]) for a in f), '|', A[z]['worst'][:80])
        print('chosen', ' '.join('%s %.1f' % (a, st.mean(z[a] for z in new)) for a in f)); json.dump(N, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); print(len(N), sum(w(x['text']) for x in N.values()))
