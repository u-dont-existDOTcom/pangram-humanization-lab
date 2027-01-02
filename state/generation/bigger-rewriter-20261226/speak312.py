# PLAN-TASTE.md, part 6: the edited text's notes in the very form n23 learned from (notes7.py: telegram, one thing a note, about 18 words of text each), with and without leave to add reasons and colour; one go.   python3 speak312.py prompts | pick
import concurrent.futures as cf, hashlib, json, re, statistics as st, sys
sys.path.insert(0, 'job100'); import ccheck as cc
from prep24 import head
J = lambda f: json.load(open(f)); w = lambda t: len(t.split()); SON = 'claude-sonnet-5-6'; RUN = '/mnt/hdd/home/joel/claude-train/run312/out/texts/gen312.json'
O = J('plain297.json'); E = {'N25a': O['ta5|N25'], 'N25g': O['tg3|N25'], 'N50g': O['tg3|N50'], 'N50a': O['ta4|N50'], 'N19g': O['tg0|N19'], 'N13j': J('gc.json')['joel']}
P7 = re.search(r'P = """(.*?)"""', open('job100/notes7.py').read(), re.S)[1].replace('Every point, step,', 'One thing a note, 5 to 12 words, about %d notes for this text. What belongs together stays together by its words: what follows from what, who does it, under which condition; somebody who reads only the notes must not get a point wrong. Every point, step,')
JU = re.search(r'JU = """(.*?)"""', open('speak301.py').read(), re.S)[1]
def parse(t):
    q = ''; N = []
    for l in t.split('\n'):
        m = re.match(r'[\s\-*•\d.]*(request|point|step|fact|reason|example|aside)\W{0,3}:\s*(.+)', l.strip(), re.I)
        if not m: continue
        if m[1].lower() == 'request': q = q or m[2].strip()
        else: N.append([m[1].lower(), m[2].strip()])
    return q, N
def js(m, q, need):
    for _ in range(4):
        try:
            x = json.loads(re.search(r'\{.*\}', cc.ask(m, q), re.S)[0], strict=False); assert all(z in x for z in need); return x
        except Exception: pass
    return None
g3 = lambda t: [tuple(x[i:i + 3]) for x in [re.findall(r"[a-z']+", t.lower().replace('’', "'"))] for i in range(len(x) - 2)]
def share(t, src): G = g3(t); n = set(g3(src)); return sum(x in n for x in G) / max(1, len(G))
def twice(t): z = t.split(); g = [' '.join(z[i:i + 12]) for i in range(len(z) - 11)]; return len(g) - len(set(g)) > 12
what = sys.argv[1]
if what == 'prompts':
    def one(k):
        for _ in range(4):
            q, N = parse(cc.ask(SON, P7 % (round(w(E[k]) / 18), E[k])))
            if q and len(N) > w(E[k]) / 32: return dict(request=q, notes=N)
    with cf.ThreadPoolExecutor(6) as e: N = dict(zip(E, e.map(one, E)))
    assert all(N.values()); json.dump(N, open('notes312.json', 'w'), ensure_ascii=False, indent=0); Q = {}
    for k in E:
        n = [s for _, s in N[k]['notes']]; print(k, 'words', w(E[k]), 'notes', len(n), 'words a note %.1f' % st.mean(map(w, n)), 'taken from the text %.2f' % share(' . '.join(n), E[k]), '|', N[k]['request'][:120])
        for a, s in (('some', 'some'), ('none', 'none')): Q['%s|%s' % (a, k)] = head(N[k]['request'], n, s, s, 'none', w(E[k]))
    json.dump(dict(Q, _n=24), open('job210/gen312.json', 'w'), ensure_ascii=False)
else:
    X = J(RUN); N = J('notes312.json'); nt = {k: ' . '.join(s for _, s in N[k]['notes']) for k in N}; T = {(k, i): re.sub(r'\n{3,}', '\n\n', c['t']).strip() for k, v in X.items() for i, c in enumerate(v) if c['ended'] and w(c['t']) >= .7 * w(E[k.split('|')[1]]) and not twice(c['t'])}
    Z = {q: (share(t, nt[q[0].split('|')[1]]), share(t, E[q[0].split('|')[1]])) for q, t in T.items()}; print(len(T), 'tries; copied from the notes %.3f, shared with the edited text %.3f' % (st.mean(z[0] for z in Z.values()), st.mean(z[1] for z in Z.values()))); T = {q: t for q, t in T.items() if Z[q][0] <= .25}; print(len(T), 'not copied', flush=True)
    with cf.ThreadPoolExecutor(8) as e: R = dict(zip(T, e.map(lambda q: js(SON, JU % (E[q[0].split('|')[1]], T[q]), ('new', 'changed', 'missing')), T)))
    json.dump({'%s#%d' % q: v for q, v in R.items()}, open('facts312.json', 'w'), ensure_ascii=False, indent=0); C = {}; f = lambda v: [len(v[z]) for z in ('new', 'changed', 'missing')]
    for k in X:
        L = sorted((sum(f(v)), i) for (e_, i), v in R.items() if e_ == k and v)
        for r, (n, i) in enumerate(L[:2], 1): C['%s%d|%s' % (k.split('|')[0], r, k.split('|')[1])] = T[k, i]; print(k, 'number', r, 'try', i, 'faults', n, f(R[k, i]), 'words', w(T[k, i]), 'of', w(E[k.split('|')[1]]), 'copied %.2f, shared %.2f' % Z[k, i], '| all', [a for a, _ in L][:8], 'middle', st.median(a for a, _ in L), flush=True)
    json.dump({k: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()) for k, t in C.items()}, open('checks312.json', 'w'), ensure_ascii=False, indent=0); print('READY 312')
