# PLAN-TASTE.md, part 8: the edited text goes to n25 in the form he learned from (pairs320.py: notes or a retelling in OTHER words, the truest of three), a hundred tries each; of the thirty that lean least on what lay in front the two truest are read.   python3 speak330.py prompts | pick
import concurrent.futures as cf, hashlib, json, re, statistics as st, sys
sys.path[:0] = ['job100', 'job320']; import ccheck as cc
from build13 import head
from build320 import told
from pairs320 import kept, con, PA, PB, tidy
J = lambda f: json.load(open(f)); w = lambda t: len(t.split()); SON = 'claude-sonnet-5-6'; RUN = '/mnt/hdd/home/joel/claude-train/run330/out/texts/gen330.json'
O = J('plain297.json'); E = {'N25a': O['ta5|N25'], 'N25g': O['tg3|N25'], 'N50g': O['tg3|N50'], 'N50a': O['ta4|N50'], 'N19g': O['tg0|N19'], 'N13j': J('gc.json')['joel']}
JU = re.search(r'JU = """(.*?)"""', open('speak301.py').read(), re.S)[1]; f = lambda v: [len(v[z]) for z in ('new', 'changed', 'missing')]
def js(q):
    for _ in range(4):
        try:
            x = json.loads(re.search(r'\{.*\}', cc.ask(SON, q), re.S)[0], strict=False); assert all(z in x for z in ('new', 'changed', 'missing')); return x
        except Exception: pass
    return None
def twice(t): z = t.split(); g = [' '.join(z[i:i + 12]) for i in range(len(z) - 11)]; return len(g) - len(set(g)) > 12
if sys.argv[1] == 'prompts':
    R = J('notes310.json'); jobs = [(a, k, i) for a in 'AB' for k in E for i in range(3)]
    def one(j):
        a, k, i = j; s = tidy(a, cc.ask(SON, (PA if a == 'A' else PB) % E[k])); v = js(JU % (E[k], s)); return j, s, sum(f(v)) if v else 99, kept(E[k], s), con(E[k], s)
    with cf.ThreadPoolExecutor(8) as e: L = list(e.map(one, jobs))
    Q = {}; K = {}
    for a in 'AB':
        for k in E:
            V = sorted((z for z in L if z[0][:2] == (a, k)), key=lambda z: z[2] + 20 * z[4]); z = V[0]; K[a + '|' + k] = z[1]; n = [l[2:].strip() for l in z[1].split('\n') if l.startswith('- ')]
            Q[a + '|' + k] = head(R[k]['request'], n, 'none', 'none', 'none', w(E[k])) if a == 'A' else told(R[k]['request'], z[1], 'none', w(E[k])); print(a, k, 'differ', [x[2] for x in V], 'the text\'s content words kept', ['%.2f' % x[4] for x in V], 'words', w(z[1]), 'of', w(E[k]), flush=True)
    json.dump(K, open('told330.json', 'w'), ensure_ascii=False, indent=0); json.dump(dict(Q, _n=100), open('job210/gen330.json', 'w'), ensure_ascii=False)
else:
    X = J(RUN); K = J('told330.json'); T = {}; Z = {}
    for k, v in X.items():
        L = []
        for i, c in enumerate(v):
            t = re.sub(r'\n{3,}', '\n\n', c['t']).strip()
            if c['ended'] and .75 * w(E[k[2:]]) <= w(t) <= 1.4 * w(E[k[2:]]) and not twice(t) and kept(t, K[k]) <= .2: L.append((con(t, K[k]), kept(t, K[k]), i, t))
        L.sort(); print(k, len(v), 'tries,', len(L), 'usable; content words from what lay in front %.2f to %.2f, middle %.2f; the thirty least to %.2f' % (L[0][0], L[-1][0], L[len(L) // 2][0], L[:30][-1][0]), flush=True)
        for c, r, i, t in L[:30]: T[k, i] = t; Z[k, i] = (c, r)
    with cf.ThreadPoolExecutor(10) as e: R = dict(zip(T, e.map(lambda q: js(JU % (E[q[0][2:]], T[q])), T)))
    json.dump({'%s#%d' % q: v for q, v in R.items()}, open('facts330.json', 'w'), ensure_ascii=False, indent=0); C = {}
    for k in X:
        L = sorted((sum(f(v)), i) for (e_, i), v in R.items() if e_ == k and v)
        for r, (n, i) in enumerate(L[:2], 1): C['%s%d|%s' % (k[0], r, k[2:])] = T[k, i]; print(k, 'number', r, 'try', i, 'faults', n, f(R[k, i]), 'words', w(T[k, i]), 'of', w(E[k[2:]]), 'content words %.2f, three in a row %.2f' % Z[k, i], '| all', [a for a, _ in L][:8], 'middle', st.median(a for a, _ in L), flush=True)
    json.dump({k: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()) for k, t in C.items()}, open('checks330.json', 'w'), ensure_ascii=False, indent=0); print('READY 330')
