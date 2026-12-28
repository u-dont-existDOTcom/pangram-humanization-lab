# the careful reader (Claude Haiku, plan) on the best candidates of every draft, then one per draft for Pangram.   python3 rate21.py rate DRAFTFILTER N | python3 rate21.py pick CHECKS.json DRAFTFILTER...
import json, re, sys, os, random, collections, hashlib, statistics as st, concurrent.futures as cf
import pick21 as p
D = json.load(open('job18/drafts18.json')); dk = lambda d: next(D[k] for k in (d, d.split('|')[-1], 'fresh|' + d) if k in D); text = lambda x: x if isinstance(x, str) else x.get('text') or x.get('t')
src = open('clear.py').read(); P = re.search(r'P = """(.*?)"""', src, re.S)[1]; f = ('clear', 'senseless', 'unsafe', 'wrong', 'invented', 'own', 'missing'); sha = lambda t: hashlib.sha256(t.encode()).hexdigest(); base = lambda k: k[6:].rsplit('~', 1)[0] if k.startswith('fixed|') else k
score = lambda z: z['clear'] - z['senseless'] * .7 - 2 * z['unsafe'] - .7 * z['wrong'] - .7 * z['invented'] - .7 * z['own'] - .15 * z['missing']
def twice(t): L = [x.strip().lower() for x in re.split(r'(?<=[.!?])\s+', t) if len(x.split()) > 7]; return len(L) - len(set(L)) > 0   # the same sentence twice
def cand(flt, n):
    C = collections.defaultdict(list)
    for k in p.X:
        if k in p.N and k in p.O and re.search(flt, p.draft(k)): C[p.draft(k)].append((p.score(k), k))
    R = {}
    for d, c in C.items():
        l = p.w(text(dk(d))); seen = collections.Counter(); R[d] = []
        for s, k in sorted(c, reverse=True):
            if .55 <= p.w(p.X[k]) / l <= 1.7 and seen[base(k)] < 1 and p.X[k].rstrip()[-1:] in '.!?”")’:': seen[base(k)] += 1; R[d].append((s, k))
        R[d] = R[d][:n]
    return R
def one(j):
    import ccheck as c
    d, B = j; q = P.format(n=len(B), d=text(dk(d))) + ''.join('\n=== ARTICLE %d ===\n%s\n' % (i + 1, p.X[k]) for i, k in enumerate(B))
    for _ in range(3):
        try: Z = json.loads(re.search(r'\{.*\}', c.ask('claude-haiku-5-5', q), re.S).group(0)); return {B[int(i) - 1]: v for i, v in Z.items()}
        except Exception as e: err = e
    print('lost', repr(err)[:100]); return {}
if __name__ == '__main__':
    F = 'rate21.json'; A = json.load(open(F)) if os.path.exists(F) else {}
    if sys.argv[1] == 'rate':
        g = random.Random(21); Q = []
        for d, c in cand(sys.argv[2], int(sys.argv[3])).items(): c = [k for _, k in c if k not in A]; g.shuffle(c); Q += [(d, c[i:i + 4]) for i in range(0, len(c), 4)]
        with cf.ThreadPoolExecutor(8) as ex: [A.update(r) for r in ex.map(one, Q)]
        json.dump(A, open(F, 'w'), ensure_ascii=False, indent=0); print('rated', len(A), ' '.join('%s %.1f' % (a, st.mean(z[a] for z in A.values())) for a in f))
    if sys.argv[1] == 'pick':
        N = {}; new = []
        for d, c in sorted(cand(sys.argv[3], 40).items()):
            c = [(s, k) for s, k in c if k in A and not twice(p.X[k])]
            if not c: continue
            s, k = max(c, key=lambda x: .8 * score(A[x[1]]) + 1.2 * min(x[0], 5)); z = A[k]; new.append(z); N['w18|' + k] = dict(text=p.X[k], sha256=sha(p.X[k])); print(d[-8:], 'of', len(c), k, 'own %.1f' % s, 'words', p.w(p.X[k]), ' '.join('%s %s' % (a, z[a]) for a in f), '|', z['worst'][:90])
        print('chosen', ' '.join('%s %.1f' % (a, st.mean(z[a] for z in new)) for a in f)); json.dump(N, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0); print(len(N), 'texts', sum(p.w(x['text']) for x in N.values()), 'words')
