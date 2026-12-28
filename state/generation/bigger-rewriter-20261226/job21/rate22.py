# three writers side by side in one call: before the learning round, after it, after it with a shorter length asked for. Tries at random, nothing chosen.   python3 rate22.py OUT.json
import json, re, sys, os, random, collections, statistics as st, concurrent.futures as cf
T = '/mnt/hdd/home/joel/claude-train/run18/out/texts/'; J = lambda f: json.load(open(T + f)); O = {n: J(f) for n, f in (('before', 'n16x.json'), ('after', 'n21x.json'), ('shorter', 'n21y.json'))}; D = json.load(open('job18/drafts18.json')); w = lambda t: len(t.split())
src = open('clear.py').read(); P = re.search(r'P = """(.*?)"""', src, re.S)[1].replace('"worst": the worst', '"wordy": how many sentences could go without a reader missing anything\n"worst": the worst').replace('"missing":0,', '"missing":0,"wordy":0,'); f = ('clear', 'senseless', 'unsafe', 'wrong', 'invented', 'own', 'missing', 'wordy')
g = random.Random(22); old = [d for d in D if 'fresh' not in d]; g.shuffle(old); S = [d for d in D if 'fresh' in d] + old[:12]; Q = []
for d in S:
    for r in range(2):
        B = []
        for n in O: k = '%s|%s' % (('s0', 's1')[r], d); I = [i for i, x in enumerate(O[n][k][:16]) if x['ended']] or [0]; i = g.choice(I); B.append(('%s:%s#%d' % (n, k, i), O[n][k][i]['t']))
        g.shuffle(B); Q.append((d, B))
def one(j):
    import ccheck as c
    d, B = j; q = P.format(n=len(B), d=D[d]) + ''.join('\n=== ARTICLE %d ===\n%s\n' % (i + 1, t) for i, (_, t) in enumerate(B))
    for _ in range(3):
        try: Z = json.loads(re.search(r'\{.*\}', c.ask('claude-haiku-5-5', q), re.S).group(0)); return {B[int(i) - 1][0]: dict(v, words=w(B[int(i) - 1][1])) for i, v in Z.items()}
        except Exception as e: err = e
    print('lost', repr(err)[:100]); return {}
if __name__ == '__main__':
    A = {}
    with cf.ThreadPoolExecutor(8) as ex: [A.update(r) for r in ex.map(one, Q)]
    json.dump(A, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0)
    for h in ('all', 'fresh', 'old'):
        for n in O: L = [z for k, z in A.items() if k.startswith(n + ':') and (h == 'all' or ('fresh' in k) == (h == 'fresh'))]; print('%-5s %-8s %3d' % (h, n, len(L)), ' '.join('%s %.1f' % (a, st.mean(z.get(a, 0) for z in L)) for a in f + ('words',)))
