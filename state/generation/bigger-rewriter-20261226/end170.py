# the end of the way (PLAN-FRESH-M.md, step 5).
#   python3 end170.py dog CHECKS_OUT.json                 every place that is still marked put into the dog text, which reads 100% Human
#   python3 end170.py ask OUT.json ID ...                 three orders for the texts whose places read Human there
#   python3 end170.py build ANSWERS.json                  -> orders170.json
#   python3 end170.py check OUT.json | mend ANSWERS.json OUT.json | put ANSWERS.json | texts CHECKS_OUT.json
import json, re, sys
from pt170 import J, h, marks, w
par = lambda t: [p.strip() for p in re.split(r'\n\s*\n', t) if p.strip()]; js = lambda s: json.loads(s[s.index('{'):s.rindex('}') + 1], strict=False); A = J('best170.json'); num = lambda t: '\n\n'.join('[%d] %s' % (i, p) for i, p in enumerate(par(t), 1)); what = sys.argv[1]; F = 'orders170.json'
s = open('order167.py').read(); grab = lambda n: re.search(n + r" = '''(.*?)'''", s, re.S)[1].replace('\\n', '\n'); ASK, CHECK, MEND = grab('ASK'), grab('CHECK'), grab('MEND')
ASK = ASK.replace('Give TWO different orders, each one', 'Give THREE different orders, each one').replace('The two orders differ in more than one move from the present order and from each other. If the article truly allows only one other order, give one.', 'The orders differ in more than one move from the present order and from each other. If the article truly allows fewer, give fewer.')
if what == 'dog':
    D = par(next(v['text'] for k, v in J('checks164.json').items() if k == 'ob|fresh|L02#o')); R = {}
    def middle(n):
        half = sum(map(w, D)) / 2; q = 0
        for i, p in enumerate(D):
            if q + w(p) > half: break
            q += w(p)
        L = [i]
        while sum(w(D[j]) for j in L) < n * .85 and L[-1] + 1 < len(D) - 2: L.append(L[-1] + 1)
        return D[:i], D[L[-1] + 1:]
    for d, a in A.items():
        if a['pct'] == 100: continue
        t = a['text']; mk = [(x, y) for x, y, l in marks(t, a['win']) if l == 'A']; X = [(m.start(), m.end()) for m in re.finditer(r'[^\n]+(?:\n(?!\s*\n)[^\n]+)*', t)]; share = [sum(max(0, min(e, y) - max(b, x)) for x, y in mk) / (e - b) for b, e in X]; lim = .35 if max(share) > .35 else max(share) - 1e-9; run = []; n = 0
        for i, z in enumerate(share + [0]):
            if z > lim: run.append(i); continue
            if run:
                n += 1; place = t[X[run[0]][0]:X[run[-1]][1]]; b, e = middle(w(place)); R['dog|%s#%d' % (d, n)] = h('\n\n'.join(b + [place.strip()] + e)); print(d, n, w(place), 'words |', place[:90].replace('\n', ' ')); run = []
    json.dump(R, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0); print(len(R), sum(w(v['text']) for v in R.values()))
elif what == 'ask': json.dump({d: ASK % num(A[d]['text']) for d in sys.argv[3:]}, open(sys.argv[2], 'w'), ensure_ascii=False)
elif what == 'build':
    O = {}
    for d, v in J(sys.argv[2]).items():
        n = len(par(A[d]['text']))
        for i, o in enumerate(js(v[0])['orders'][:3], 1):
            L = [int(j) for j in o['order']]
            if sorted(L) == list(range(1, n + 1)): O['ord%d|%s' % (i, d)] = dict(why=o['why'], order=L)
            else: print('not every paragraph once', d, i)
    json.dump(O, open(F, 'w'), ensure_ascii=False, indent=0); print({k: o['why'][:140] for k, o in O.items()})
else:
    O = J(F); text = lambda k: '\n\n'.join(par(A[k.split('|')[1]]['text'])[j - 1] for j in O[k]['order'])
    if what == 'check': json.dump({k: CHECK % text(k) for k in O}, open(sys.argv[2], 'w'), ensure_ascii=False)
    elif what == 'mend':
        Q = {}
        for k, v in J(sys.argv[2]).items():
            p = js(v[0])['problems']
            if p: Q[k] = MEND % (O[k]['why'], O[k]['order'], '\n'.join('- "%s": %s' % (a['quote'], a['what']) for a in p), num(A[k.split('|')[1]]['text']))
        json.dump(Q, open(sys.argv[3], 'w'), ensure_ascii=False); print(len(Q), list(Q))
    elif what == 'put':
        for k, v in J(sys.argv[2]).items():
            m = js(v[0]); L = [int(j) for j in m['order']]
            if sorted(L) == list(range(1, len(L) + 1)) and len(L) == len(O[k]['order']): O[k] = dict(why=m['why'], order=L, before=O[k]['order']); print(k, 'the old order' if L == sorted(L) else '', m['why'][:140])
        json.dump(O, open(F, 'w'), ensure_ascii=False, indent=0)
    elif what == 'texts': R = {k: h(text(k)) for k, o in O.items() if o['order'] != sorted(o['order'])}; json.dump(R, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0); print(len(R), sum(w(v['text']) for v in R.values()))
