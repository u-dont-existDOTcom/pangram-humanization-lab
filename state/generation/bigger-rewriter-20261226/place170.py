# a marked place alone written anew from its notes, the editor sees the rest (the control of PLAN-ORDERS-IN-A-ROW.md, arm ob, with the repeats fixed).
#   python3 place170.py plan N | units N | put N CHECKS_OUT.json
import concurrent.futures as cf, json, re, sys
from pt170 import J, w, h, marks, near
what, N = sys.argv[1:3]; P = 'places170-%s.json' % N; arm = 'p%s' % N
if what == 'plan':
    import ccheck as c, prep24 as p
    F = J('fresh60.json'); GPT = 'codex:gpt-6.2-sol'; O = []
    B = """Make notes of this place in an article, in its order: one note for each step or statement, telegram style, 8 to 25 words, with every figure, name, condition, reason and warning. Nothing new. Reply about the place only, no greeting, no date, no remark about yourself.

Reply with JSON only: {"notes": ["...", "..."]}

%s"""
    for d, a in J('best170.json').items():
        if a['pct'] == 100: continue
        t = a['text']; mk = [(x, y) for x, y, l in marks(t, a['win']) if l == 'A']; X = [(m.start(), m.end()) for m in re.finditer(r'[^\n]+(?:\n(?!\s*\n)[^\n]+)*', t)]; share = [sum(max(0, min(e, y) - max(s, x)) for x, y in mk) / (e - s) for s, e in X]
        lim = .35 if max(share) > .35 else max(share) - 1e-9; runs = []; run = []; n = lambda r: sum(w(t[X[j][0]:X[j][1]]) for j in r)
        for i, z in enumerate(share + [0]):
            if i < len(X) and z > lim and not (run and n(run) + w(t[X[i][0]:X[i][1]]) > 260 and n(run) >= 90): run.append(i); continue
            if run: runs.append(run); run = [i] if i < len(X) and z > lim else []
        if run: runs.append(run)
        for r in runs:
            while n(r) < 70 and r[-1] + 1 < len(X) and not any(r[-1] + 1 in q for q in runs if q is not r): r.append(r[-1] + 1)
            while n(r) < 70 and r[0] > 0 and not any(r[0] - 1 in q for q in runs if q is not r): r.insert(0, r[0] - 1)
            O.append(dict(id=d, start=X[r[0]][0], end=X[r[-1]][1], place=t[X[r[0]][0]:X[r[-1]][1]], first=r[0] == 0, last=r[-1] == len(X) - 1))
    def one(o):
        for _ in range(4):
            try:
                r = [str(x) for x in json.loads(re.search(r'\{.*\}', c.ask(GPT, B % o['place']), re.S)[0], strict=False)['notes'] if not re.search(r'UTC|GitHub|repository|bootstrap', str(x))]; assert len(r) > 1 or w(o["place"]) < 60; return dict(o, notes=r)
            except Exception as e: err = e
        raise err
    with cf.ThreadPoolExecutor(6) as ex: O = list(ex.map(one, O))
    M = J('mix67.json'); G = {}
    for d in dict.fromkeys(o['id'] for o in O):
        L = [o for o in O if o['id'] == d]; A = []; Z = []
        for o in L: Z.append(dict(heading='', request=F[d]['request'].rstrip('.') + '. This is one part of it, ' + ('the beginning.' if o['first'] else 'the end.' if o['last'] else 'in the middle of the text: no introduction and no ending.'), notes=list(range(len(A) + 1, len(A) + 1 + len(o['notes']))))); A += o['notes']
        M['%s|fresh|%s' % (arm, d)] = dict(notes=A, src=['D'] * len(A), extra=[0] * len(A), cut=M['hb|fresh|' + d]['cut'], sections=Z)
        for i, (o, z) in enumerate(zip(L, Z), 1): G['%s|fresh|%s|%d' % (arm, d, i)] = p.head(z['request'], o['notes'], 'many', 'many', 'none', max(80, round(1.1 * w(o['place']))))
    json.dump(M, open('mix67.json', 'w'), ensure_ascii=False, indent=1); json.dump(dict(G, _n=8), open('job144/gen170p%s.json' % N, 'w'), ensure_ascii=False); json.dump(O, open(P, 'w'), ensure_ascii=False, indent=1); print([(o['id'], w(o['place']), len(o['notes'])) for o in O])
else:
    O = J(P); A = J('best170.json'); ids = list(dict.fromkeys(o['id'] for o in O)); K = [('%s|fresh|%s|%d' % (arm, d, i), o) for d in ids for i, o in enumerate([o for o in O if o['id'] == d], 1)]
    def heads(o): L = [z.strip() for z in o['place'].split('\n') if z.strip()]; H = []; [H.append(L.pop(0)) for _ in range(9) if L and w(L[0]) < 9 and L[0][-1] not in '.!?:"”']; return H   # headings at the beginning of the place stay
    if what == 'units':
        T = J('/mnt/hdd/home/joel/claude-train/run170/out/texts/gen170p%s.json' % N); G = J('job144/gen170p%s.json' % N); from pt170 import body; U = {}
        for k, o in K: t = A[o['id']]['text']; assert t[o['start']:o['end']] == o['place']; U[k] = [dict(i=i, raw=body(T[k][i]['t']), rest={'around': t[:o['start']].rstrip() + '\n\n[THE PLACE]\n\n' + t[o['end']:].lstrip()}) for i in near(k, T, G)]
        json.dump(U, open('units170-p%s.json' % N, 'w'), ensure_ascii=False); print(len(U), 'places', sum(map(len, U.values())), 'tries')
    else:
        U = J('units170-p%s.json' % N); R = {}
        for d in ids:
            t = A[d]['text']
            for k, o in reversed([x for x in K if x[1]['id'] == d]): t = t[:o['start']] + '\n\n'.join(heads(o) + [U[k][0]['e3'].strip()]).strip() + t[o['end']:]
            R['hb|fresh|%s#%s' % (d, arm)] = h(re.sub(r'\n{3,}', '\n\n', t))
        json.dump(R, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); print(len(R), 'texts', sum(w(x['text']) for x in R.values()), 'words')
