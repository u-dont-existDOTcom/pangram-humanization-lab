# per draft: the plan as it was, the two plans our notes detector takes most for a person's, and one at random; the writer gets them with nothing left to its own invention.   python sel17.py
import json, random, collections, statistics as st
from build13 import head
T = json.load(open('test13.json')); O = json.load(open('out/texts/plans17.json')); W = json.load(open('out/texts/w8n-plans17.json')); g = random.Random(17); C = collections.defaultdict(list); Q = {}; way = collections.defaultdict(list)
for k, x in O.items():
    v, r = k.split('|', 1); d = r.rsplit('~', 1)[0]; n = len(T[d]['notes']); kept = len({a for s in x['src'] for a in s}) / n; new = sum(not s for s in x['src']) / len(x['src']); x.update(kept=kept, new=new); way[v].append((W[k][0], kept, new, len(x['notes']) / n))
    if kept >= .45 and new <= .5: C[d].append((W[k][0], k))
for v, L in way.items(): print('%-9s %3d plans, notes detector %.1f, points kept %.0f%%, new lines %.0f%%, lines x%.2f' % (v, len(L), st.median(x[0] for x in L), 100 * st.mean(x[1] for x in L), 100 * st.mean(x[2] for x in L), st.mean(x[3] for x in L)))
b = [W['asis|%s~0' % d][0] for d in T]; print('as they were: median %.1f; best plan of each draft: median %.1f' % (st.median(b), st.median(max(c)[0] for c in C.values())))
for d, c in C.items():
    c.sort(reverse=True); pick = [('best', c[0][1])] + ([('second', next((k for _, k in c[1:] if k.split('|')[0] != c[0][1].split('|')[0]), c[1][1]))] if len(c) > 1 else []) + [('any', g.choice(c)[1])]; L = T[d]['notes']; Q['asis|' + d] = head(T[d]['request'], L, 'none', 'none', 'none', T[d]['words'])
    for t, k in pick: N = O[k]['notes']; Q['%s|%s' % (t, d)] = head(T[d]['request'], N, 'none', 'none', 'none', max(300, min(1.25, len(N) / len(L)) * T[d]['words'])); O[k]['used'] = t
json.dump(Q, open('gen17.json', 'w'), ensure_ascii=False); json.dump(Q, open('out/texts/gen17.json', 'w'), ensure_ascii=False); json.dump(O, open('out/texts/plans17.json', 'w'), ensure_ascii=False); print('PROMPTS', len(Q), flush=True)
