# PLAN-TASTE.md, part 10: arm A of part 9, unchanged, on ten drafts nobody here has worked with. Notes in other words (the truest of three), n25, 300 tries, of the sixty that lean least the two truest.   python3 speak350.py prompts | pick
import concurrent.futures as cf, hashlib, json, re, statistics as st, sys
what = sys.argv[1]; src = open('speak340.py').read(); sys.argv = ['x', 'none']; exec(src[:src.index("if sys.argv[1] == 'prompts'")].replace("J('notes310.json')", '{}'))
from pairs320 import PA
E = J('plain350.json'); F = J('fresh60.json'); RUN = '/mnt/hdd/home/joel/claude-train/run350/out/texts/gen350.json'
if what == 'prompts':
    def one(j):
        k, i = j; s = tidy('A', cc.ask(SON, PA % E[k])); v = js(JU % (E[k], s)); return j, s, sum(f(v)) if v else 99, con(E[k], s)
    with cf.ThreadPoolExecutor(8) as e: L = list(e.map(one, [(k, i) for k in E for i in range(3)]))
    K = {}; Q = {}
    for k in E:
        V = sorted((z for z in L if z[0][0] == k), key=lambda z: z[2] + 20 * z[3]); z = V[0]; K[k] = z[1]; n = [l[2:].strip() for l in z[1].split('\n') if l.startswith('- ')]; Q[k] = head(re.sub(r' of about \d+ words', '', F[k]['request']), n, 'none', 'none', 'none', w(E[k])); print(k, 'differ', [x[2] for x in V], 'content words kept', ['%.2f' % x[3] for x in V], 'notes', len(n), 'words', w(z[1]), 'of', w(E[k]), flush=True)
    json.dump(K, open('told350.json', 'w'), ensure_ascii=False, indent=0); json.dump(dict(Q, _n=300), open('job210/gen350.json', 'w'), ensure_ascii=False)
else:
    K = J('told350.json'); T = {}; Z = {}; X = J(RUN)
    for k, v in X.items():
        L = []; c0 = [0, 0]
        for i, c in enumerate(v):
            t = re.sub(r'\n{3,}', '\n\n', c['t']).strip()
            if not (c['ended'] and .75 * w(E[k]) <= w(t) <= 1.4 * w(E[k]) and not twice(t) and kept(t, K[k]) <= .2): c0[0] += 1; continue
            if not shape(t, E[k]): c0[1] += 1; continue
            L.append((con(t, K[k]) + kept(t, K[k]), i, t))
        L.sort(); print(k, len(v), 'tries, out for length or copying', c0[0], 'for their shape', c0[1], '| content words from the notes: middle %.2f, the 60 least %.2f' % (st.median(con(t, K[k]) for _, _, t in L), st.mean(con(t, K[k]) for _, _, t in L[:60])), flush=True)
        for _, i, t in L[:60]: T[k, i] = t; Z[k, i] = (con(t, K[k]), kept(t, K[k]))
    with cf.ThreadPoolExecutor(12) as e: V = dict(zip(T, e.map(lambda q: js(JU % (E[q[0]], T[q])), T)))
    json.dump({'%s#%d' % q: v for q, v in V.items()}, open('facts350.json', 'w'), ensure_ascii=False, indent=0); C = {}
    for k in X:
        L = sorted((sum(f(v)), i) for (e_, i), v in V.items() if e_ == k and v)
        for r, (n, i) in enumerate(L[:2], 1): C['%d|%s' % (r, k)] = T[k, i]; print(k, 'number', r, 'try', i, 'faults', n, f(V[k, i]), 'words', w(T[k, i]), 'of', w(E[k]), 'content words %.2f, three in a row %.2f' % Z[k, i], '| all', [a for a, _ in L][:8], 'middle', st.median(a for a, _ in L), flush=True)
    json.dump({k: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()) for k, t in C.items()}, open('checks350.json', 'w'), ensure_ascii=False, indent=0); print('READY 350')
