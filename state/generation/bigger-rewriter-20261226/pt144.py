# pass and be true at the same time (PLAN-PASS-AND-TRUE.md)
#   python3 pt144.py mark CHECKS.json WINDOWS.json UNITS_OUT.json      cuts a marked end; for marked sections the writer's other tries as a unit file for loop90 askall/choose
#   python3 pt144.py put UNITS.json CHECKS_OUT.json                    the looped sections (field e3) into the texts of this round
import hashlib, json, os, random, re, sys
M = json.load(open('mix67.json')); O = json.load(open('/mnt/hdd/home/joel/claude-train/run100/out/texts/gen101.json')); G = json.load(open('job100/gen101.json')); w = lambda t: len(t.split()); F = 'pt144-state.json'
def twice(t): L = [x.strip().lower() for x in re.split(r'(?<=[.!?])\s+', t) if len(x.split()) > 7]; return len(L) != len(set(L))
def body(t):
    t = t.strip(); z = t.split('\n'); return '\n'.join(z[1:]).strip() if w(z[0]) < 9 and not z[0].rstrip().endswith('.') and len(z) > 2 else t
if os.path.exists(F): S = json.load(open(F))
else: U = json.load(open('units101.json')); S = {s: dict(used=[v[0]['i']], now=v[0]['e3'], cut=[]) for s, v in U.items()}
def whole(q): Z = M[q]['sections']; return [(z['heading'] + '\n\n' if n > 1 else '') + S['%s|%d' % (q, n)]['now'] for n, z in enumerate(Z, 1)]
if sys.argv[1] == 'mark':
    C = json.load(open(sys.argv[2])); W = json.load(open(sys.argv[3])); U = {}
    for d, win in W.items():
        Q = []; b = 0
        for x in win.split(): m = re.match(r'(\d+)([HA])', x); Q.append((b, int(m[1]), m[2])); b = int(m[1])
        if all(l == 'H' for _, _, l in Q): print(d, 'passes'); continue
        q = 'hb|fresh|' + d; k = next(x for x in C if x.split('#')[0] == q); t = C[k]['text']; P = whole(q); assert '\n\n'.join(P) == t, d
        mp = []; prev = ''
        for i, ch in enumerate(t):
            if ch.isspace() and prev.isspace(): continue
            mp.append(i); prev = ch
        mp.append(len(t)); last = Q[-1][1]; Q = [(mp[min(a, len(mp) - 1)], mp[min(e, len(mp) - 1)], l, e) for a, e, l in Q]; mk = [(a, e) for a, e, l, _ in Q if l == 'A']; s = '%s|%d' % (q, len(P))
        if len(mk) == 1 and Q[-1][2] == 'A' and mk[0][1] - mk[0][0] <= .1 * len(t):
            a = mk[0][0]; at = max([m.end() for m in re.finditer(r'[.!?]["”’)]*\s+|\n\n', t) if m.end() <= a + 40] or [a]); off = len(t) - len(S[s]['now'])
            if at > off + 200: S[s]['cut'].append(t[at:]); S[s]['now'] = t[off:at].rstrip(); S[s]['new'] = True; print(d, 'end cut:', t[at:][:160].replace('\n', ' ')); continue
        bads = []; pos = 0
        for p in P: a, e = pos, pos + len(p); pos = e + 2; bads.append(sum(max(0, min(e, y) - max(a, x)) for x, y in mk) / len(p))
        lim = .25 if max(bads) > .25 else max(bads) - 1e-9; act = []
        for n, bad in enumerate(bads, 1):
            s = '%s|%d' % (q, n)
            if bad <= lim: act.append('%d stays (%.0f%%)' % (n, 100 * bad)); continue
            ask = int(re.search(r'words: about (\d+)', G[s])[1]); L = [i for i, x in enumerate(O[s]) if x['ended'] and i not in S[s]['used']]; near = [i for i in L if not twice(O[s][i]['t']) and .8 * ask < w(body(O[s][i]['t'])) < 1.25 * ask] or sorted(L, key=lambda i: abs(w(body(O[s][i]['t'])) - ask))[:2]
            U[s] = [dict(i=i, raw=body(O[s][i]['t'])) for i in near]; act.append('%d anew (%.0f%%), %d tries to choose from' % (n, 100 * bad, len(near)))
        print(d, w(t), 'words |', '; '.join(act))
    json.dump(U, open(sys.argv[4], 'w'), ensure_ascii=False); json.dump(S, open(F, 'w'), ensure_ascii=False); print(len(U), 'sections', sum(map(len, U.values())), 'tries')
else:
    U = json.load(open(sys.argv[2])); R = {}; D = set()
    for s, v in U.items(): S[s]['now'] = v[0]['e3']; S[s]['used'].append(v[0]['i']); S[s]['cut'] = []; D.add(s.rsplit('|', 1)[0])
    D |= {s.rsplit('|', 1)[0] for s, x in S.items() if x.pop('new', None)}
    for q in sorted(D): t = '\n\n'.join(whole(q)); R['%s#t' % q + ''.join(str(len(S['%s|%d' % (q, n)]['used'])) for n in range(1, len(M[q]['sections']) + 1))] = dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest())
    json.dump(R, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); json.dump(S, open(F, 'w'), ensure_ascii=False); print(len(R), 'texts', sum(w(x['text']) for x in R.values()), 'words')
