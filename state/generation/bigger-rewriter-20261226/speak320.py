# PLAN-TASTE.md, part 7: n25 says the edited texts, A from the fuller notes of part 5, B straight from GPT's edited text; the two truest of each that don't copy.   python3 speak320.py prompts | pick
import concurrent.futures as cf, hashlib, json, re, statistics as st, sys
sys.path[:0] = ['job100', 'job320']; import ccheck as cc
from build13 import head
from build320 import told
from pairs320 import kept, con
J = lambda f: json.load(open(f)); w = lambda t: len(t.split()); SON = 'claude-sonnet-5-6'; RUN = '/mnt/hdd/home/joel/claude-train/run320/out/texts/gen320.json'
O = J('plain297.json'); E = {'N25a': O['ta5|N25'], 'N25g': O['tg3|N25'], 'N50g': O['tg3|N50'], 'N50a': O['ta4|N50'], 'N19g': O['tg0|N19'], 'N13j': J('gc.json')['joel']}; N = J('notes310.json')
JU = re.search(r'JU = """(.*?)"""', open('speak301.py').read(), re.S)[1]; front = lambda q: ' . '.join(map(str, N[q.split('|')[1]]['notes'])) if q[0] == 'A' else E[q.split('|')[1]]
def js(m, q, need):
    for _ in range(4):
        try:
            x = json.loads(re.search(r'\{.*\}', cc.ask(m, q), re.S)[0], strict=False); assert all(z in x for z in need); return x
        except Exception: pass
    return None
def twice(t): z = t.split(); g = [' '.join(z[i:i + 12]) for i in range(len(z) - 11)]; return len(g) - len(set(g)) > 12
if sys.argv[1] == 'prompts':
    Q = {}
    for k in E: Q['A|' + k] = head(N[k]['request'], [str(x) for x in N[k]['notes']], 'none', 'none', 'none', w(E[k])); Q['B|' + k] = told(N[k]['request'], E[k], 'none', w(E[k]))
    json.dump(dict(Q, _n=24), open('job320/gen320.json', 'w'), ensure_ascii=False); print(len(Q), 'prompts', {k: w(v) for k, v in Q.items()})
else:
    X = J(RUN); T = {(k, i): re.sub(r'\n{3,}', '\n\n', c['t']).strip() for k, v in X.items() for i, c in enumerate(v) if c['ended'] and w(c['t']) >= .7 * w(E[k.split('|')[1]]) and not twice(c['t'])}; Z = {q: (kept(t, front(q[0])), con(t, front(q[0]))) for q, t in T.items()}
    for a in 'AB': L = [Z[q] for q in Z if q[0][0] == a]; print(a, len(L), 'tries; three in a row from what lay in front %.3f, content words %.2f' % (st.mean(z[0] for z in L), st.mean(z[1] for z in L)))
    T = {q: t for q, t in T.items() if Z[q][0] <= .25}; print(len(T), 'not copied', flush=True)
    with cf.ThreadPoolExecutor(10) as e: R = dict(zip(T, e.map(lambda q: js(SON, JU % (E[q[0].split('|')[1]], T[q]), ('new', 'changed', 'missing')), T)))
    json.dump({'%s#%d' % q: v for q, v in R.items()}, open('facts320.json', 'w'), ensure_ascii=False, indent=0); C = {}; f = lambda v: [len(v[z]) for z in ('new', 'changed', 'missing')]
    for k in X:
        L = sorted((sum(f(v)), i) for (e_, i), v in R.items() if e_ == k and v)
        for r, (n, i) in enumerate(L[:2], 1): C['%s%d|%s' % (k[0], r, k.split('|')[1])] = T[k, i]; print(k, 'number', r, 'try', i, 'faults', n, f(R[k, i]), 'words', w(T[k, i]), 'of', w(E[k.split('|')[1]]), 'from the front %.2f, content words %.2f' % Z[k, i], '| all', [a for a, _ in L][:8], 'middle', st.median(a for a, _ in L), flush=True)
    json.dump({k: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()) for k, t in C.items()}, open('checks320.json', 'w'), ensure_ascii=False, indent=0); print('READY 320')
