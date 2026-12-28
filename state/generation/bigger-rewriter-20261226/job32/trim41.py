# every draft point kept, but at most two of the persons' points in a row (three at the beginning), so that the text stays near the draft's length.   python3 trim41.py
import json, re
import prep24 as p
K = json.load(open('mix40.json')); G = json.load(open('job32/gen36.json')); D = json.load(open('job18/drafts18.json')); R = {}; O = {}
for i, x in K.items():
    N = []; S = []; run = 0
    for j, (n, s) in enumerate(zip(x['notes'], x['src'])):
        run = 0 if s[0] == 'D' else run + 1
        if run <= (3 if 'D' not in ''.join(z[0] for z in S) else 2): N.append(n); S.append(s)
    R[i] = dict(notes=N, src=S); q = G['b2|' + i]; req = re.search(r'<request>\n(.*?)\n</request>', q, re.S)[1]; d = len(D[i if '|' in i else 'model|' + i].split()); n = max(400, min(1100, len(N) * 18)); O['c2|' + i] = p.head(req, N, 'many', 'many', 'none', n); t = ''.join(z[0] for z in S); print(i, len(x['notes']), '->', len(N), 'persons %.0f%%' % (100 * sum(c != 'D' for c in t) / len(t)), 'draft words', d, 'asked', n, t)
json.dump(R, open('mix41.json', 'w'), ensure_ascii=False, indent=1); json.dump(dict(O, _n=8), open('job32/gen41.json', 'w'), ensure_ascii=False)
