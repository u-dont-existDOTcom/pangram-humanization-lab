# how far an open model's claim check agrees with GPT-6 Luna's on the 183 passages.   python3 calib.py
import glob, json, os
T = '/mnt/hdd/home/joel/claude-train/run3/out/texts/'; F = json.load(open('facts2.json')); F.update(json.load(open('facts3.json')))
L = {q: [sum(len(r.get(k) or []) for k in ('missing', 'added', 'changed')), len(r.get('broken') or [])] for q, r in F.items() if r}
def rank(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2
        i = j + 1
    return r
def cor(a, b):
    a, b = rank(a), rank(b); ma, mb = sum(a) / len(a), sum(b) / len(b); return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (sum((x - ma)**2 for x in a) * sum((y - mb)**2 for y in b))**.5
for f in sorted(glob.glob(T + 'cal-*.json')):
    m = os.path.basename(f)[4:-5]; C = json.load(open(f)); K = [q for q in C if C[q] and q in L]; print(m, 'judged', len(K), 'of', len(C), 'claims: rank agreement %.2f' % cor([C[q][0] for q in K], [L[q][0] for q in K]), 'broken %.2f' % cor([C[q][1] for q in K], [L[q][1] for q in K]))
    P = {}; [P.setdefault(q.split('|')[1].split('#')[0], []).append(q) for q in K]; ok = n = 0
    for v in P.values():   # the same passage by two versions: does it name the same one as more faithful?
        for i in range(len(v)):
            for j in range(i):
                a, b = L[v[i]][0] - L[v[j]][0], C[v[i]][0] - C[v[j]][0]
                if abs(a) >= 2: n += 1; ok += .5 if b == 0 else (a > 0) == (b > 0)
    print('    same passage, two versions, Luna sees 2 or more claims between them: agrees in %.0f%% of %d' % (100 * ok / max(1, n), n))
    for v in ('m20', 'm47', 'm47:big'): k = [q for q in K if q.startswith(v + '|')]; print('   ', v, 'claims %.1f (Luna %.1f)' % (sum(C[q][0] for q in k) / len(k), sum(L[q][0] for q in k) / len(k)), 'broken %.1f (Luna %.1f)' % (sum(C[q][1] for q in k) / len(k), sum(L[q][1] for q in k) / len(k)))
    f = T + 'm14-claims-%s.json' % m
    if os.path.exists(f): D = [v for v in json.load(open(f)).values() if v]; print('    m14, four tries: claims %.1f broken %.1f' % (sum(v[0] for v in D) / len(D), sum(v[1] for v in D) / len(D)))
