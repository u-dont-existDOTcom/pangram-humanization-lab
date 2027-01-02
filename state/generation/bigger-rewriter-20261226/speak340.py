# PLAN-TASTE.md, part 9: C the edited text told stiffly, never in an everyday word (as gpt-oss did it in training), 200 tries; A the notes of part 8, 300 tries. Of those that lean least the two truest, in paragraphs and without leftovers of the notes, are read.   python3 speak340.py prompts | pick
import concurrent.futures as cf, hashlib, json, re, statistics as st, sys
sys.path[:0] = ['job100', 'job320']; import ccheck as cc
from build13 import head
from build320 import told
from pairs320 import kept, con, tidy
J = lambda f: json.load(open(f)); w = lambda t: len(t.split()); SON = 'claude-sonnet-5-6'; RUN = '/mnt/hdd/home/joel/claude-train/run340/out/texts/'
O = J('plain297.json'); E = {'N25a': O['ta5|N25'], 'N25g': O['tg3|N25'], 'N50g': O['tg3|N50'], 'N50a': O['ta4|N50'], 'N19g': O['tg0|N19'], 'N13j': J('gc.json')['joel']}; R = J('notes310.json')
JU = re.search(r'JU = """(.*?)"""', open('speak301.py').read(), re.S)[1]; f = lambda v: [len(v[z]) for z in ('new', 'changed', 'missing')]
STIFF = """Tell completely and exactly what this text says, in full sentences, in the order and the paragraphs of the text: every point, reason, example, condition and aside, nothing left out, nothing added, no remark about the text. But write it the way a clerk would who knows the language from a dictionary of synonyms: correct and exact, never the everyday word, never a phrase anybody would say aloud ("commence employment" for "start work", "monetary difficulties" for "money problems", "the vehicle in question" for "it"). No idiom, no lively turn, no short sentence for effect; where the text has an image, a joke or a turn of phrase, say what it means. A question stays a question. Never more than two words in a row as they stand in the text; only names, figures, quotations and technical terms without another word stay. The meaning stays exactly: who does it, to what, under which condition, what follows from it, and whether it is so, often so, might be so, or is only an example. Who speaks stays too (I, we, you). About as long as the text. Reply with the retelling only.

TEXT
%s"""
def js(q):
    for _ in range(4):
        try:
            x = json.loads(re.search(r'\{.*\}', cc.ask(SON, q), re.S)[0], strict=False); assert all(z in x for z in ('new', 'changed', 'missing')); return x
        except Exception: pass
    return None
def twice(t): z = t.split(); g = [' '.join(z[i:i + 12]) for i in range(len(z) - 11)]; return len(g) - len(set(g)) > 12
paras = lambda t: [p for p in t.split('\n') if w(p) > 12]
def shape(t, e): return len(paras(t)) >= max(3, .5 * len(paras(e))) and max(map(w, paras(t))) < 320 and not re.search(r'^\W*(question|example|so|but|because|note|aside)\s*:', t, re.I | re.M) and not re.search(r'\b(Question|Example): ', t)
if sys.argv[1] == 'prompts':
    def one(j):
        k, i = j; s = tidy('B', cc.ask(SON, STIFF % E[k])); v = js(JU % (E[k], s)); return j, s, sum(f(v)) if v else 99, kept(E[k], s), con(E[k], s)
    with cf.ThreadPoolExecutor(8) as e: L = list(e.map(one, [(k, i) for k in E for i in range(3)]))
    K = {'A|' + k: J('told330.json')['A|' + k] for k in E}; Q = {}
    for k in E:
        V = sorted((z for z in L if z[0][0] == k), key=lambda z: z[2] + 20 * z[4]); z = V[0]; K['C|' + k] = z[1]; Q['C|' + k] = told(R[k]['request'], z[1], 'none', w(E[k])); print('C', k, 'differ', [x[2] for x in V], 'the text\'s content words kept', ['%.2f' % x[4] for x in V], 'three in a row', ['%.2f' % x[3] for x in V], 'words', w(z[1]), 'of', w(E[k]), flush=True)
    json.dump(K, open('told340.json', 'w'), ensure_ascii=False, indent=0); json.dump(dict(Q, _n=200), open('job210/gen340c.json', 'w'), ensure_ascii=False); G = J('job210/gen330.json'); json.dump(dict({k: v for k, v in G.items() if k[0] == 'A'}, _n=300), open('job210/gen340a.json', 'w'), ensure_ascii=False)
else:
    K = J('told340.json'); T = {}; Z = {}; X = {**J(RUN + 'gen340c.json'), **J(RUN + 'gen340a.json')}
    for k, v in X.items():
        L = []; n = 50 if k[0] == 'C' else 60; c0 = [0, 0]
        for i, c in enumerate(v):
            t = re.sub(r'\n{3,}', '\n\n', c['t']).strip()
            if not (c['ended'] and .75 * w(E[k[2:]]) <= w(t) <= 1.4 * w(E[k[2:]]) and not twice(t) and kept(t, K[k]) <= .2): c0[0] += 1; continue
            if not shape(t, E[k[2:]]): c0[1] += 1; continue
            L.append((con(t, K[k]) + kept(t, K[k]), i, t))
        L.sort(); print(k, len(v), 'tries, out for length or copying', c0[0], 'for their shape', c0[1], '| content words from what lay in front: middle %.2f, the %d least %.2f' % (st.median(con(t, K[k]) for _, _, t in L), n, st.mean(con(t, K[k]) for _, _, t in L[:n])), flush=True)
        for _, i, t in L[:n]: T[k, i] = t; Z[k, i] = (con(t, K[k]), kept(t, K[k]))
    with cf.ThreadPoolExecutor(12) as e: V = dict(zip(T, e.map(lambda q: js(JU % (E[q[0][2:]], T[q])), T)))
    json.dump({'%s#%d' % q: v for q, v in V.items()}, open('facts340.json', 'w'), ensure_ascii=False, indent=0); C = {}
    for k in X:
        L = sorted((sum(f(v)), i) for (e_, i), v in V.items() if e_ == k and v)
        for r, (n, i) in enumerate(L[:2], 1): C['%s%d|%s' % (k[0], r, k[2:])] = T[k, i]; print(k, 'number', r, 'try', i, 'faults', n, f(V[k, i]), 'words', w(T[k, i]), 'of', w(E[k[2:]]), 'content words %.2f, three in a row %.2f' % Z[k, i], '| all', [a for a, _ in L][:8], 'middle', st.median(a for a, _ in L), flush=True)
    json.dump({k: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()) for k, t in C.items()}, open('checks340.json', 'w'), ensure_ascii=False, indent=0); print('READY 340')
