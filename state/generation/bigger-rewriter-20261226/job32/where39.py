# do Pangram's AI stretches lie on the draft's points or on the person's?   python3 where39.py
import json, re, math, collections
C = json.load(open('checks89.json')); M = json.load(open('mix36.json'))
A = {'b2|cc-1893': [(3487, 9999)], 'b2|cc-2048': [(3039, 9999)], 'b2|cc-b684': [(3679, 9999)], 'b2|cc-6385': [(2580, 3182), (3966, 4241)], 'b2|cc-b757': [(1201, 1628)], 'b2|cc-7e10': [(1972, 2547)], 'b2|fresh|F11': [(5039, 9999)],
     'b0|cc-b684': [(3708, 9999)], 'b0|cc-6939': [(2809, 9999)], 'b0|cc-6385': [(1989, 9999)], 'b0|cc-9f7e': [(1296, 1645), (2946, 3392)], 'b0|cc-2048': [(4376, 9999)], 'b0|cc-cb2d': [(2692, 9999)], 'b0|cc-1893': [(0, 516), (1295, 9999)], 'b0|fresh|F08': [(1057, 2211)], 'b0|fresh|F07': [(0, 1096)], 'b0|fresh|F10': [(1152, 9999)]}
W = lambda s: [x[:6] for x in re.findall(r'[a-z0-9]{3,}', s.lower())]; T = collections.Counter()
for k, x in C.items():
    q = k.replace('gen36:random:', '').split('#')[0]; z = next((v for a, v in A.items() if q.startswith(a)), None); i = q.split('|', 1)[1]
    if z is None: continue
    N = M[i]['notes']; S = M[i]['src']; df = collections.Counter(w for n in N for w in set(W(n))); idf = lambda w: math.log(1 + len(N) / df[w]) if w in df else 0; t = x['text']; row = collections.Counter(); seq = ''
    for m in re.finditer(r'[^.!?\n]+[.!?]*', t):
        s = m.group(0); L = set(W(s))
        if len(s.split()) < 4: continue
        sc = [(sum(idf(w) for w in set(W(n)) & L) / (1 + sum(idf(w) for w in set(W(n)))), j) for j, n in enumerate(N)]; b, j = max(sc); lab = S[j][0] if b > .3 else 'o'; ai = any(a <= m.start() < e for a, e in z); row[lab, ai] += len(s.split()); T[q[:2], lab, ai] += len(s.split()); seq += lab.lower() if ai else lab.upper()
    print(q, seq)
for a in ('b2', 'b0'):
    for l in 'EDo': h, b = T[a, l, False], T[a, l, True]; print(a, dict(E='person\'s points', D='draft\'s points', o='own words')[l], 'words', h + b, 'in AI stretches %.0f%%' % (100 * b / max(1, h + b)))
