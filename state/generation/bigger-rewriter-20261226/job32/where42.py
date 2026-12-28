# on whose points do the AI stretches lie, over all arms with a person's backbone (texts that are partly AI only)?   python3 where42.py
import json, re, math, collections, statistics as st
IV = open('iv88.txt').read().strip().split('\n'); C = {}; T = collections.Counter(); X = []
for n in (89, 90, 92, 93): C.update(json.load(open('checks%d.json' % n)))
MI = dict(b0='mix36.json', b2='mix36.json', s2='mix37.json', g2='mix40.json', c2='mix41.json'); MI = {a: json.load(open(f)) for a, f in MI.items()}
W = lambda s: [x[:6] for x in re.findall(r'[a-z0-9]{3,}', s.lower())]; AI = {l.split(' ')[0]: [tuple(map(int, z.split('-'))) for z in l.split(' ')[1:]] for l in IV}
for k, x in C.items():
    q = re.sub(r'^gen\d+:random:', '', k); a, i = q.split('#')[0].split('|', 1); t = x['text']; Z = AI.get(q, []); M = MI[a][i]; N, S = M['notes'], M['src']; full = sum(e - b for b, e in Z) / len(t); D = [W(n) for n in N]; df = collections.Counter(w for n in D for w in set(n)); idf = lambda w: math.log(1 + len(N) / df[w]) if w in df else 0; lab = []
    for m in re.finditer(r'[^.!?\n]+[.!?]*', t):
        s = m.group(0); L = set(W(s))
        if len(s.split()) < 4: continue
        b, j = max((sum(idf(w) for w in set(n) & L) / (1 + sum(idf(w) for w in set(n))), j) for j, n in enumerate(D)); c = S[j][0] if b > .3 else 'o'; ai = any(p <= m.start() < e for p, e in Z); lab.append((c, ai, len(s.split())))
    tot = sum(l[2] for l in lab); sh = {c: sum(l[2] for l in lab if l[0] == c) / tot for c in 'EFDo'}; X.append((a, i, full, sh, tot, tot / len(N)))
    if .02 < full < .95:
        for c, ai, n in lab: T[a, c, ai] += n; T['all', c, ai] += n
for a in ('b0', 'b2', 's2', 'g2', 'c2', 'all'): print(a, ' | '.join('%s %d words, %.0f%% AI' % (dict(E='person', F='second person', D='draft', o='own')[c], T[a, c, False] + T[a, c, True], 100 * T[a, c, True] / max(1, T[a, c, False] + T[a, c, True])) for c in 'EFDo'))
for name, f in (('words', lambda x: x[4]), ('words a note', lambda x: x[5]), ('share person', lambda x: x[3]['E'] + x[3]['F']), ('share draft', lambda x: x[3]['D']), ('share own', lambda x: x[3]['o'])):
    lo = [f(x) for x in X if x[2] < .02]; hi = [f(x) for x in X if x[2] > .3]; print(name, 'all human (%d) %.2f | a third or more AI (%d) %.2f' % (len(lo), st.mean(lo), len(hi), st.mean(hi)))
