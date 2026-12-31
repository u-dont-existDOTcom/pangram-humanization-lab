# the rounds of PLAN-SAME-INPUTS.md: as pt150.py, but every round starts from the best version read so far, and the editor gets the rest of the article (patchrest.py).
#   python3 pt190.py units                                            first writing -> units190.json
#   python3 pt190.py mark CHECKS.json WIN.json UNITS_OUT.json STEP     notes the readings in best280.json; for marked sections of the best version the writer's other tries
#   python3 pt190.py put UNITS.json CHECKS_OUT.json                    the looped sections (field e3) into the texts
#   python3 pt190.py best CHECKS.json WIN.json STEP                    only notes the readings
#   python3 pt190.py export CHECKS_OUT.json WIN_OUT.json               the best versions that don't pass yet
import hashlib, json, os, re, sys
J = lambda f: json.load(open(f)); w = lambda t: len(t.split()); h = lambda t: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()); F, B = 'pt280-state.json', 'best280.json'; GEN = '/mnt/hdd/home/joel/claude-train/run190/out/texts/gen190.json'
def twice(t): L = [x.strip().lower() for x in re.split(r'(?<=[.!?])\s+', t) if len(x.split()) > 7]; return len(L) != len(set(L))
def body(t):
    t = t.strip(); z = t.split('\n'); return '\n'.join(z[1:]).strip() if w(z[0]) < 9 and not z[0].rstrip().endswith('.') and len(z) > 2 else t
def near(s, O, G, used=()):
    v = O[s]; ask = int(re.search(r'words: about (\d+)', G[s])[1]); L = [i for i, x in enumerate(v) if x['ended'] and i not in used]
    return [i for i in L if not twice(v[i]['t']) and .8 * ask < w(body(v[i]['t'])) < 1.25 * ask] or sorted(L, key=lambda i: abs(w(body(v[i]['t'])) - ask))[:2]
def pc(win):
    p = q = 0
    for z in win.split(): m = re.match(r'(\d+)([HA])', z); e = int(m[1]); q += (e - p) * (m[2] == 'H'); p = e
    return 100 * q / p
def marks(t, win):   # marked stretches in positions of the text itself (Pangram counts runs of white space as one)
    mp = []; prev = ''; b = 0; L = []
    for i, ch in enumerate(t):
        if ch.isspace() and prev.isspace(): continue
        mp.append(i); prev = ch
    mp.append(len(t))
    for x in win.split(): m = re.match(r'(\d+)([HA])', x); e = int(m[1]); L.append((mp[min(b, len(mp) - 1)], mp[min(e, len(mp) - 1)], m[2])); b = e
    return L
def key(C, d): return next(x for x in C if x.split('#')[0].split('|')[-1] == d)
def note(C, W, step):   # best version of every text; a tie goes to the newer one
    A = J(B) if os.path.exists(B) else {}; better = {}
    for d, win in W.items():
        p = pc(win); t = C[key(C, d)]['text']; better[d] = d not in A or p >= A[d]['pct']; old = A.get(d, {}).get('pct')
        A.setdefault(d, dict(pct=-1, log=[]))['log'].append([step, round(p, 1)])
        if better[d]: A[d].update(pct=p, win=win, text=t, step=step)
        print(d, step, '%.0f%%' % p, '' if old is None else '(best before %.0f%%)' % old, 'PASSES' if p == 100 else '')
    json.dump(A, open(B, 'w'), ensure_ascii=False, indent=0); print('fully Human %d of %d, mean of the best %.1f%%' % (sum(a['pct'] == 100 for a in A.values()), len(A), sum(a['pct'] for a in A.values()) / len(A))); return A, better
if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'units':
        O, G = J(GEN), J('job144/gen190.json'); U = {s: [dict(i=i, raw=body(O[s][i]['t'])) for i in near(s, O, G)] for s in O}; json.dump(U, open('units190.json', 'w'), ensure_ascii=False); print(len(U), 'sections', sum(map(len, U.values())), 'tries')
    elif what == 'best': note(J(sys.argv[2]), J(sys.argv[3]), sys.argv[4])
    elif what == 'export':
        A = {d: a for d, a in J(B).items() if a['pct'] < 100}; json.dump({'hb|fresh|%s#b' % d: h(a['text']) for d, a in A.items()}, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0); json.dump({d: a['win'] for d, a in A.items()}, open(sys.argv[3], 'w'), indent=0); print({d: round(a['pct']) for d, a in A.items()})
    elif what == 'mark':
        M, O, G = J('mix67.json'), J(GEN), J('job144/gen190.json'); C, W = J(sys.argv[2]), J(sys.argv[3]); U = {}
        S = J(F) if os.path.exists(F) else {s: dict(used=[v[0]['i']], now=v[0]['e3']) for s, v in J('units190.json').items()}
        whole = lambda q: [(z['heading'] + '\n\n' if n > 1 else '') + S['%s|%d' % (q, n)]['now'] for n, z in enumerate(M[q]['sections'], 1)]
        A, better = note(C, W, sys.argv[5])
        for d in W:
            q = 'hb|fresh|' + d; N = range(1, len(M[q]['sections']) + 1)
            if better[d]:
                for n in N: S['%s|%d' % (q, n)]['best'] = S['%s|%d' % (q, n)]['now']
            else:
                for n in N: S['%s|%d' % (q, n)]['now'] = S['%s|%d' % (q, n)]['best']
            if A[d]['pct'] == 100: continue
            P = whole(q); t = '\n\n'.join(P); assert t == A[d]['text'], d; mk = [(a, e) for a, e, l in marks(t, A[d]['win']) if l == 'A']; bads = []; pos = 0; act = []
            for p in P: a, e = pos, pos + len(p); pos = e + 2; bads.append(sum(max(0, min(e, y) - max(a, x)) for x, y in mk) / len(p))
            lim = .25 if max(bads) > .25 else max(bads) - 1e-9
            for n, bad in enumerate(bads, 1):
                s = '%s|%d' % (q, n)
                if bad <= lim: act.append('%d stays (%.0f%%)' % (n, 100 * bad)); continue
                L = near(s, O, G, S[s]['used']); U[s] = [dict(i=i, raw=body(O[s][i]['t']), rest={str(m): S['%s|%d' % (q, m)]['now'] for m in N if m != n}) for i in L]; act.append('%d anew (%.0f%%), %d tries' % (n, 100 * bad, len(L)))
            print('  ', d, w(t), 'words |', '; '.join(act))
        json.dump(U, open(sys.argv[4], 'w'), ensure_ascii=False); json.dump(S, open(F, 'w'), ensure_ascii=False); print(len(U), 'sections')
    elif what == 'put':
        M, U, S = J('mix67.json'), J(sys.argv[2]), J(F); R = {}
        for s, v in U.items(): S[s]['now'] = v[0]['e3']; S[s]['used'].append(v[0]['i'])
        for q in sorted({s.rsplit('|', 1)[0] for s in U}): R['%s#t%s' % (q, ''.join(str(len(S['%s|%d' % (q, n)]['used'])) for n in range(1, len(M[q]['sections']) + 1)))] = h('\n\n'.join((z['heading'] + '\n\n' if n > 1 else '') + S['%s|%d' % (q, n)]['now'] for n, z in enumerate(M[q]['sections'], 1)))
        json.dump(R, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); json.dump(S, open(F, 'w'), ensure_ascii=False); print(len(R), 'texts', sum(w(x['text']) for x in R.values()), 'words')
