# what do the ways of writing cost in clearness and truth? The very texts Pangram read, four ways side by side in one call (Claude Haiku on the plan).   python3 rate31.py OUT.json
import json, re, sys, random, statistics as st, concurrent.futures as cf
Y = json.load(open('mix24.json')); D = json.load(open('job18/drafts18.json')); X = json.load(open('mix26.json')); w = lambda t: len(t.split()); A = {'own': ('checks80.json', 'gen24:own|'), 'all': ('checks80.json', 'gen24:all|'), 'bare': ('checks82.json', 'gen26:bare|')}; T = {}
for a, (f, p) in A.items():
    for k, x in json.load(open(f)).items():
        if k.startswith(p): T[(a, k[len(p):].rsplit('#', 1)[0])] = x['text']
src = open('clear.py').read(); P = re.search(r'P = """(.*?)"""', src, re.S)[1].replace('\nDRAFT\n{d}\n', '\nALSO ALLOWED is a list of further points that some of the writers were given; they count neither as wrong nor as invented.\n\nDRAFT\n{d}\n\nALSO ALLOWED\n{e}\n'); f = ('clear', 'senseless', 'unsafe', 'wrong', 'invented', 'own', 'missing'); g = random.Random(31)
def one(j):
    import ccheck as c
    i, B = j; q = P.format(n=len(B), d=D[i if '|' in i else 'model|' + i], e='\n'.join('- ' + str(p[0]) for p in X[i]['use'] + Y[i]['more'])) + ''.join('\n=== ARTICLE %d ===\n%s\n' % (n + 1, T[(a, i)]) for n, a in enumerate(B))
    for _ in range(3):
        try: Z = json.loads(re.search(r'\{.*\}', c.ask('claude-haiku-5-5', q), re.S).group(0)); return {'%s|%s' % (B[int(n) - 1], i): dict(v, words=w(T[(B[int(n) - 1], i)])) for n, v in Z.items()}
        except Exception as e: err = e
    print('lost', i, repr(err)[:100]); return {}
if __name__ == '__main__':
    Q = []
    for i in Y: B = [a for a in A if (a, i) in T]; g.shuffle(B); Q.append((i, B))
    R = {}
    with cf.ThreadPoolExecutor(9) as ex: [R.update(r) for r in ex.map(one, Q)]
    json.dump(R, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0)
    for a in A: L = [z for k, z in R.items() if k.startswith(a + '|')]; print('%-6s %2d' % (a, len(L)), ' '.join('%s %.1f' % (q, st.mean(z[q] for z in L)) for q in f + ('words',)))
    for k, z in R.items():
        if k.startswith('both'): print(k, z['clear'], z['senseless'], z['wrong'], z['invented'], '|', z['worst'][:110])
