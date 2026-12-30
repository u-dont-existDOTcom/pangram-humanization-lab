# Pangram in the loop: the nine of n23's 24 texts that weren't fully Human (checks119, win119). Only what is marked is changed: a marked end of at most a tenth of the text is cut; a section marked by more than a quarter gets the next of the writer's other tries (already written, gen101; near the length asked for, no sentence twice); the rest stays word for word. Up to three rounds, one reading of the whole text a round.
#   python3 swap137.py CHECKS_IN.json WINDOWS_IN.json CHECKS_OUT.json
import hashlib, json, os, random, re, sys
M = json.load(open('mix67.json')); U = json.load(open('units101.json')); O = json.load(open('/mnt/hdd/home/joel/claude-train/run100/out/texts/gen101.json')); G = json.load(open('job100/gen101.json')); w = lambda t: len(t.split()); C = json.load(open(sys.argv[1])); W = json.load(open(sys.argv[2])); F = 'swap137-state.json'
S = json.load(open(F)) if os.path.exists(F) else {}   # section -> tries used, text now
def twice(t): L = [x.strip().lower() for x in re.split(r'(?<=[.!?])\s+', t) if len(x.split()) > 7]; return len(L) != len(set(L))
def body(t):
    t = t.strip(); z = t.split('\n'); return '\n'.join(z[1:]).strip() if w(z[0]) < 9 and not z[0].rstrip().endswith('.') and len(z) > 2 else t
R = {}; LOG = []
for d, win in W.items():
    Q = []; b = 0
    for x in win.split(): m = re.match(r'(\d+)([HA])', x); Q.append((b, int(m[1]), m[2])); b = int(m[1])
    if all(l == 'H' for _, _, l in Q): continue
    k = next(x for x in C if x.split('#')[0].split('|')[2] == d); t = C[k]['text']; q = 'hb|fresh|' + d; Z = M[q]['sections']; P = []
    for n in range(1, len(Z) + 1):
        s = '%s|%d' % (q, n)
        if s not in S: S[s] = dict(used=[U[s][0]['i']], now=U[s][0]['raw'], cut=[])
        P.append((Z[n - 1]['heading'] + '\n\n' if n > 1 else '') + S[s]['now'])
    assert '\n\n'.join(P) == t, d
    mp = []; prev = ''   # Pangram counts in the text with every run of blanks as one
    for i, ch in enumerate(t):
        if ch.isspace() and prev.isspace(): continue
        mp.append(i); prev = ch
    mp.append(len(t)); Q = [(mp[min(a, len(mp) - 1)], mp[min(e, len(mp) - 1)], l) for a, e, l in Q]
    last = Q[-1][1]; marked = [(a, e) for a, e, l in Q if l == 'A']; pos = 0; act = []; bads = []
    if len(marked) == 1 and marked[0][1] == last and marked[0][1] - marked[0][0] <= .1 * len(t):
        a = marked[0][0]; cutat = max([m.end() for m in re.finditer(r'[.!?]["”’)]*\s+|\n\n', t) if m.end() <= a + 40] or [a]); s = '%s|%d' % (q, len(Z)); off = len(t) - len(S[s]['now']); S[s]['cut'].append(t[cutat:]); S[s]['now'] = t[off:cutat].rstrip(); act.append('end cut: ' + t[cutat:][:200])
    else:
        for n, p in enumerate(P, 1): a, e = pos, pos + len(p); pos = e + 2; bads.append(sum(max(0, min(e, y) - max(a, x)) for x, y in marked) / len(p))
        lim = .25 if max(bads) > .25 else max(bads) - 1e-9; pos = 0   # if no section is marked by a quarter, the one marked most
        for n, p in enumerate(P, 1):
            s = '%s|%d' % (q, n); a, e = pos, pos + len(p); pos = e + 2; bad = sum(max(0, min(e, y) - max(a, x)) for x, y in marked) / len(p)
            if bad <= lim: act.append('%d stays (%.0f%%)' % (n, 100 * bad)); continue
            ask = int(re.search(r'words: about (\d+)', G[s])[1]); L = [i for i, x in enumerate(O[s]) if x['ended'] and i not in S[s]['used'] and not twice(x['t'])] or [i for i, x in enumerate(O[s]) if x['ended'] and i not in S[s]['used']]
            near = [i for i in L if .8 * ask < w(body(O[s][i]['t'])) < 1.25 * ask] or sorted(L, key=lambda i: abs(w(body(O[s][i]['t'])) - ask))[:1]
            if not near: act.append('%d no try left' % n); continue
            i = random.Random('%s%d' % (s, len(S[s]['used']))).choice(near); S[s]['used'].append(i); S[s]['now'] = body(O[s][i]['t']); S[s]['cut'] = []; act.append('%d anew (%.0f%%), try %d' % (n, 100 * bad, i))
    x = '\n\n'.join((Z[n - 1]['heading'] + '\n\n' if n > 1 else '') + S['%s|%d' % (q, n)]['now'] for n in range(1, len(Z) + 1)); print(d, w(t), '->', w(x), '|', '; '.join(act))
    if x != t: R['%s#r' % q + ''.join(str(len(S['%s|%d' % (q, n)]['used'])) for n in range(1, len(Z) + 1))] = dict(text=x, sha256=hashlib.sha256(x.encode()).hexdigest())
json.dump(S, open(F, 'w'), ensure_ascii=False); json.dump(R, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); print(len(R), 'texts, credits about', sum(-(-w(x['text']) * 1.04 // 100) for x in R.values()))
