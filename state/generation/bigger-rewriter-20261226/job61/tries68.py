# every section of a new draft in several repaired tries BEFORE Pangram sees it, because even a small change turns a finished text.
#   python3 tries68.py prompts ARM N RUN OUT.json        -> repair prompts for N random tries of every unit (units68-ARM.json holds the tries)
#   python3 tries68.py facts ARM ANSWERS.json OUT.json   -> after the first pass: the prompts of the fact pass
#   python3 tries68.py done ARM ANSWERS.json             -> units68-ARM.json with the final wording
#   python3 tries68.py whole ARM CHECKS.json [MARKED.txt] -> whole texts; MARKED: "H07 2 4" = sections 2 and 4 of H07 take their next try
import json, random, re, sys, hashlib, collections
sys.path.insert(0, 'job32'); from mend13 import split, apply
import repair38 as r, facts47 as f
M = json.load(open('mix67.json')); w = lambda t: len(t.split()); T = '/mnt/hdd/home/joel/claude-train/%s/out/texts/'; what, arm = sys.argv[1:3]; U = 'units68-%s.json' % arm; h = lambda t: hashlib.sha256(t.encode()).hexdigest(); ws = lambda s: set(s.lower().split())
def twice(t): L = [x.strip().lower() for x in re.split(r'(?<=[.!?])\s+', t) if len(x.split()) > 7]; return len(L) != len(set(L))
def agree(t, S68, need):
    by = collections.defaultdict(list)
    for s in S68:
        try: E = [e for e in json.loads(re.search(r'\[\s*(\{.*\})?\s*\]', s, re.S).group(0), strict=False) if isinstance(e, dict) and str(e.get('s', '')).isdigit()]
        except Exception: continue
        [by[int(e['s'])].append(e) for e in {int(e['s']): e for e in E}.values()]
    S = split(t); pick = []
    for s, es in sorted(by.items()):
        if len(es) < need or not 0 < s <= len(S): continue
        old = S[s - 1][0].strip(); full = [e for e in es if str(e.get('new', '')).strip()]
        if len(old.split()) < 8 and not re.search(r'[.!?:]["”’)]?$', old): continue
        pick.append(next(e for e in es if not str(e.get('new', '')).strip()) if (len(es) - len(full)) * 2 > len(es) or not full else max(full, key=lambda e: sum(len(ws(e['new']) & ws(g['new'])) / max(1, len(ws(e['new']) | ws(g['new']))) for g in full) + len(ws(e['new']) & ws(old)) / max(1, len(ws(e['new']) | ws(old)))))
    return apply(t, pick)
notes = lambda k: '\n'.join('- ' + M[k.rsplit('|', 1)[0]]['notes'][q - 1] for q in M[k.rsplit('|', 1)[0]]['sections'][int(k.rsplit('|', 1)[1]) - 1]['notes'])
if what == 'prompts':
    n, run, out = int(sys.argv[3]), sys.argv[4], sys.argv[5]; O = {}; [O.update({k: v for k, v in json.load(open(T % run + x + '.json')).items() if k.startswith(arm + '|')}) for x in ('gen63', 'gen67', 'gen70')]; g = random.Random(68); R = {}; F = {}
    for k, v in O.items():
        L = [i for i, x in enumerate(v) if x['ended'] and not twice(x['t']) and w(x['t']) > 60] or [i for i, x in enumerate(v) if x['ended']]; g.shuffle(L); R[k] = []
        for i in L[:n]:
            t = v[i]['t'].strip(); a = t.split('\n')
            if w(a[0]) < 9 and not a[0].rstrip().endswith('.') and len(a) > 2: t = '\n'.join(a[1:]).strip()
            R[k].append(dict(i=i, raw=t)); q, s = k.rsplit('|', 1); F['%s#%d' % (k, i)] = r.P % (M[q]['sections'][int(s) - 1]['request'], notes(k), r.num(t))
    json.dump(R, open(U, 'w'), ensure_ascii=False); json.dump(F, open(out, 'w'), ensure_ascii=False); print(arm, len(R), 'units', len(F), 'tries', sum(w(x['raw']) for v in R.values() for x in v), 'words')
elif what in ('facts', 'done'):
    A = json.load(open(sys.argv[3])); R = json.load(open(U)); F = {}; c = []
    for k, v in R.items():
        for x in v:
            a = A.get('%s#%d' % (k, x['i']), []); t, log = agree(x['raw'] if what == 'facts' else x['mended'], a, 2 if what == 'facts' else 4); x['mended' if what == 'facts' else 'final'] = t; x['log1' if what == 'facts' else 'log2'] = log; c.append(len(log))
            if what == 'facts': F['%s#%d' % (k, x['i'])] = f.P % (notes(k), f.num(t))
    json.dump(R, open(U, 'w'), ensure_ascii=False); print(what, len(c), 'texts, changes a text %.1f' % (sum(c) / len(c)))
    if what == 'facts': json.dump(F, open(sys.argv[4], 'w'), ensure_ascii=False)
else:
    R = json.load(open(U)); S = json.load(open(U + '.state')) if len(sys.argv) > 4 else {}; N = {}
    if len(sys.argv) > 4:
        for l in open(sys.argv[4]):
            z = l.split()
            for s in z[1:]: k = '%s|fresh|%s|%s' % (arm, z[0], s); S[k] = S.get(k, 0) + 1
        todo = {l.split()[0] for l in open(sys.argv[4]) if l.strip()}
    else: todo = {q.split('|')[2] for q in R}
    for d in sorted(todo):
        q = '%s|fresh|%s' % (arm, d); P = []; I = []
        for s, z in enumerate(M[q]['sections'], 1):
            k = '%s|%d' % (q, s); j = S.get(k, 0)
            if j >= len(R[k]): print('no try left', k); j = len(R[k]) - 1
            P.append((z['heading'] + '\n\n' if s > 1 else '') + R[k][j].get('screened', R[k][j]['final'])); I.append(str(j))
        t = '\n\n'.join(P); N['%s#%s' % (q, ''.join(I))] = dict(text=t, sha256=h(t))
    json.dump(S, open(U + '.state', 'w')); json.dump(N, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); print(len(N), 'texts', sum(w(x['text']) for x in N.values()), 'words', {k.split('|', 2)[2]: w(x['text']) for k, x in N.items()})
