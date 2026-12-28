# the twelve new drafts nearer their own length: the same kept points with only one borrowed point for every three (hq), and with none (ha).   python3 lean67.py
import json, re, concurrent.futures as cf
import prep24 as p, sect45 as s
M = json.load(open('mix63.json')); F = json.load(open('fresh60.json')); N = {x['id']: x for x in map(json.loads, open('notes65.jsonl'))}; w = lambda t: len(t.split())
for k, x in N.items(): p.G['s0|fresh|' + k] = '<request>\n%s\n</request>' % x['request']
def one(j):
    a, k = j; x = M['h|fresh|' + k]; Z = list(zip(x['notes'], x['src'])); Q = []; since = 3
    for n, c in Z:
        if c[0] == 'D': Q.append((n, c)); since += 1
        elif a == 'hq' and since >= 3: Q.append((n, c)); since = 0
    r = dict(notes=[n for n, _ in Q], src=[c for _, c in Q]); r['sections'] = s.sections('fresh|' + k, r)[0] if 27 * len(Q) > 1050 else [dict(heading='', request=N[k]['request'], notes=list(range(1, len(Q) + 1)))]; return '%s|fresh|%s' % (a, k), r
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(8) as ex: R = dict(ex.map(one, [(a, k) for a in ('hq', 'ha') for k in N]))
    O = {}
    for q, r in R.items():
        for n, z in enumerate(r['sections'], 1): O['%s|%d' % (q, n)] = p.head(z['request'], [r['notes'][i - 1] for i in z['notes']], 'many', 'many', 'none', max(200, 27 * len(z['notes'])))
        print(q, 'draft', w(F[q[-3:]]['text']), 'points', len(r['notes']), 'words', 27 * len(r['notes']), 'sections', [len(z['notes']) for z in r['sections']])
    M.update(R); json.dump(M, open('mix67.json', 'w'), ensure_ascii=False, indent=1); json.dump(dict(O, _n=8), open('job61/gen67.json', 'w'), ensure_ascii=False); print(len(O))
