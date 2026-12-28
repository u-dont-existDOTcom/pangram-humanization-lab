# careful reader on several tries of every plan, then one at random and the clearest one for Pangram.   python3 rate33.py rate GENFILE OUT.json arm:N arm:N | python3 rate33.py pick GENFILE OUT.json CHECKS.json arm:random arm:clear ...
import json, re, sys, os, random, hashlib, collections, statistics as st, concurrent.futures as cf
RUN = os.environ.get('RUN', 'run32'); O = {k: v for k, v in json.load(open('/mnt/hdd/home/joel/claude-train/%s/out/texts/%s.json' % (RUN, sys.argv[2]))).items()}; D = json.load(open('job18/drafts18.json')); M = json.load(open('mix33.json')); W = json.load(open('web33.json')); X24 = json.load(open('mix24.json')); w = lambda t: len(t.split()); sha = lambda t: hashlib.sha256(t.encode()).hexdigest()
src = open('clear.py').read(); P = re.search(r'P = """(.*?)"""', src, re.S)[1].replace('\nDRAFT\n{d}\n', '\nALSO ALLOWED is a list of further points that the writers were given; they count neither as wrong nor as invented.\n\nDRAFT\n{d}\n\nALSO ALLOWED\n{e}\n'); f = ('clear', 'senseless', 'unsafe', 'wrong', 'invented', 'own', 'missing')
extra = lambda i: W[i.split('|')[-1]]['points'] if i.split('|')[-1] in W else [t for t, _ in X24[i]['use']]
if sys.argv[2] in ('gen36', 'gen37', 'gen40', 'gen41'): M36 = json.load(open({'gen36': 'mix36.json', 'gen37': 'mix37.json', 'gen40': 'mix40.json', 'gen41': 'mix41.json'}[sys.argv[2]])); extra = lambda i: [n for n, s in zip(M36[i]['notes'], M36[i]['src']) if s[0] != 'D']
if sys.argv[2] == 'gen43': M43 = json.load(open('mix43.json')); extra = lambda i: [n for n, s in zip(M43['g2|' + i]['notes'], M43['g2|' + i]['src']) if s[0] != 'D']
if sys.argv[2] == 'gen45': M45 = json.load(open('mix45.json')); extra = lambda i: next([n for n, s in zip(M45[a + '|' + i]['notes'], M45[a + '|' + i]['src']) if s[0] != 'D'] for a in ('l2', 'e2') if a + '|' + i in M45)
if sys.argv[2] in ('gen62', 'gen70'): extra = lambda i: ['none']
score = lambda z: z['clear'] - .7 * z['senseless'] - 2 * z['unsafe'] - .7 * z['wrong'] - .7 * z['invented'] - .7 * z['own'] - .1 * z['missing']
def twice(t): L = [x.strip().lower() for x in re.split(r'(?<=[.!?])\s+', t) if len(x.split()) > 7]; return len(L) != len(set(L))
def one(j):
    import ccheck as c
    i, B = j; q = P.format(n=len(B), d=D[i if '|' in i else 'model|' + i], e='\n'.join('- ' + e for e in extra(i))) + ''.join('\n=== ARTICLE %d ===\n%s\n' % (n + 1, t) for n, (_, t) in enumerate(B))
    for _ in range(3):
        try: Z = json.loads(re.search(r'\{.*\}', c.ask('claude-haiku-5-5', q), re.S).group(0)); return {B[int(n) - 1][0]: dict(v, words=w(B[int(n) - 1][1])) for n, v in Z.items()}
        except Exception as e: err = e
    print('lost', i, repr(err)[:100]); return {}
if __name__ == '__main__':
    R = json.load(open(sys.argv[3])) if os.path.exists(sys.argv[3]) else {}
    if sys.argv[1] == 'rate':
        Q = []; g = random.Random(33); by = collections.defaultdict(list)
        for a in sys.argv[4:]:
            a, n = a.split(':')
            for k, v in O.items():
                if k.startswith(a + '|'): I = [i for i, x in enumerate(v) if x['ended'] and not twice(x['t'])][:int(n)]; by[k.split('|', 1)[1]] += [('%s#%d' % (k, i), v[i]['t']) for i in I if '%s#%d' % (k, i) not in R]
        for i, L in by.items(): g.shuffle(L); Q += [(i, L[j:j + 4]) for j in range(0, len(L), 4)]
        with cf.ThreadPoolExecutor(9) as ex: [R.update(r) for r in ex.map(one, Q)]
        json.dump(R, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0)
        for a in sorted({k.split('|')[0] for k in R}): L = [z for k, z in R.items() if k.startswith(a + '|')]; print(a, len(L), ' '.join('%s %.1f' % (q, st.mean(z[q] for z in L)) for q in f + ('words',)))
    else:
        N = {}; g = random.Random(34)
        for a in sys.argv[5:]:
            a, how = a.split(':'); new = []
            for k in O:
                if k.startswith(a + '|'):
                    c = [q for q in R if q.rsplit('#', 1)[0] == k]
                    if not c: continue
                    q = max(c, key=lambda q: score(R[q])) if how == 'clear' else g.choice(c); t = O[k][int(q.rsplit('#', 1)[1])]['t']; key = '%s:%s:%s' % (sys.argv[2], how, q); N[key] = dict(text=t, sha256=sha(t)); new.append(R[q]); print(key, R[q]['words'], ' '.join('%s %s' % (z[:4], R[q][z]) for z in f), '|', R[q]['worst'][:80])
            print(a, how, len(new), ' '.join('%s %.1f' % (q, st.mean(z[q] for z in new)) for q in f + ('words',)))
        u = {}; [u.setdefault(x['sha256'], k) for k, x in N.items()]; print('same text twice:', len(N) - len(u)); json.dump({k: N[k] for k in u.values()}, open(sys.argv[4], 'w'), ensure_ascii=False, indent=0); json.dump({k: u[x['sha256']] for k, x in N.items()}, open(sys.argv[4].replace('.json', '-same.json'), 'w'), indent=0); print(len(u), 'texts', sum(w(N[k]['text']) for k in u.values()), 'words')
