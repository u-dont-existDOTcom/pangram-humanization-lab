# is it the room or the borrowed points? The 18 drafts, whole, the draft's kept points only (a1: 27 words a point, a3: 36) and with one borrowed point for every three (a2, 27).   python3 room62.py
import json, re
import prep24 as p
M = json.load(open('mix41.json')); G = json.load(open('job32/gen41.json')); D = json.load(open('job18/drafts18.json')); O = {}; K = {}
for i, x in M.items():
    req = re.search(r'<request>\n(.*?)\n</request>', G['c2|' + i], re.S)[1]; Z = list(zip(x['notes'], x['src'])); own = [n for n, s in Z if s[0] == 'D']; Q = []; since = 3
    for n, s in Z:
        if s[0] == 'D': Q.append((n, s)); since += 1
        elif since >= 3: Q.append((n, s)); since = 0
    for a, L, per in (('a1', own, 27), ('a3', own, 36), ('a2', [n for n, _ in Q], 27)): O['%s|%s' % (a, i)] = p.head(req, L, 'many', 'many', 'none', max(300, per * len(L))); K['%s|%s' % (a, i)] = dict(notes=L, src=[s for _, s in Q] if a == 'a2' else ['D'] * len(L))
    print(i, 'draft', len(D[i if '|' in i else 'model|' + i].split()), 'own', len(own), 'with a quarter', len(Q), 'all', len(Z), '| words', 27 * len(own), 36 * len(own), 27 * len(Q), 27 * len(Z))
json.dump(dict(O, _n=8), open('job61/gen62.json', 'w'), ensure_ascii=False); json.dump(K, open('mix62.json', 'w'), ensure_ascii=False, indent=1); print(len(O))
