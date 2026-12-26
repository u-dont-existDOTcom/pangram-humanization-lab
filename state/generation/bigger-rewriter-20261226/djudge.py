# which way makes faithful AI versions? Claude Haiku (command line) lists the differences of 60 test texts a model and way.   VAST_KEY_FILE=... python3 djudge.py mistral qwen14 ...
import collections, re, sys
names = sys.argv[1:]; sys.argv = ['x', 'run3b']; s = open('/home/joel/claude-work/hip-test/run3/pairsjudge.py').read(); exec(s[:s.index('# file by file')]); TH = 24
n = lambda x: sum(len(v) for v in x.values()); g = lambda t: (lambda z: [' '.join(z[i:i + 6]) for i in range(len(z) - 5)])(re.findall(r"[a-z0-9']+", t.lower())); wd = lambda t: len(t.split()); DD = R + '/out/direct/'; os.makedirs(DD, exist_ok=True)
for m in names:
    if not w.copy('@@:/root/job/out/direct/%s.jsonl' % m, DD, 300): print(m, 'not there'); continue
    L = JL(DD + m + '.jsonl')
    for way in sorted({x['way'] for x in L}):
        X = [x for x in L if x['way'] == way]; D = judge({x['id']: (x['human'], x['ai']) for x in X}, DD + 'j-%s-%s.json' % (m, way)); cp = []
        for x in X: G = set(g(x['human'])); q = g(x['ai']); cp.append(sum(z in G for z in q) / max(1, len(q)))
        Y = [n(D[x['id']]) for x in X if x['id'] in D]; print('%-9s %s n %d differ mean %.1f, median %d, none %d, at most one %d, at most two %d | %s | words ratio %.2f, copied %.0f%%, under 8%% copied %d' % (m, way, len(Y), sum(Y) / len(Y), sorted(Y)[len(Y) // 2], sum(z == 0 for z in Y), sum(z <= 1 for z in Y), sum(z <= 2 for z in Y), {z: round(sum(len(D[k][z]) for k in D) / len(D), 1) for z in ('missing', 'added', 'changed')}, sum(wd(x['ai']) for x in X) / sum(wd(x['human']) for x in X), 100 * sum(cp) / len(cp), sum(z < .08 for z in cp)), flush=True)
