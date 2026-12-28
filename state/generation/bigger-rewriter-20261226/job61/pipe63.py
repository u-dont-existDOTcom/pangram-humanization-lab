# the whole way for drafts nothing was tuned on: the draft's notes (open model) -> commonplaces out -> a person's article as the backbone, second articles for the gaps -> at most two borrowed points in a row -> sections when long -> 27 words for a point.
#   python3 pipe63.py NOTES.jsonl
import json, re, sys, concurrent.futures as cf
import prep24 as p, long43 as l, sect45 as s
N = {x['id']: x for x in map(json.loads, open(sys.argv[1]))}; F = json.load(open('fresh60.json')); w = lambda t: len(t.split())
for k, x in N.items(): p.NO['fresh|' + k] = [t for _, t in x['notes']]; p.G['s0|fresh|' + k] = '<request>\n%s\n</request>' % x['request']
def one(k):
    i = 'fresh|' + k; _, art, x, f = l.one(i); A = {}; [A.setdefault(int(q['after']), []).append((q['point'], z['url'])) for z in f if str(z['date'])[:4] <= '2022' for q in z['points']]; L = []
    for j, (n, c) in enumerate(zip(x['notes'], x['src']), 1): L.append((n, c)); L += [(t, 'F ' + u) for t, u in A.get(j, [])]
    L = s.balance(L); r = dict(notes=[n for n, _ in L], src=[c for _, c in L], cut=[N[k]['notes'][n - 1][1] for n in l.b.M[i]['cut']], article=dict(source=art['source'], date=art['date'], author=art.get('author')), gaps=f)
    r['sections'] = s.sections(i, r)[0] if 27 * len(L) > 1050 else [dict(heading='', request=N[k]['request'], notes=list(range(1, len(L) + 1)))]; return k, r
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(6) as ex: R = dict(ex.map(one, N))
    O = {}
    for k, r in R.items():
        for n, z in enumerate(r['sections'], 1): O['h|fresh|%s|%d' % (k, n)] = p.head(z['request'], [r['notes'][q - 1] for q in z['notes']], 'many', 'many', 'none', max(200, 27 * len(z['notes'])))
        t = ''.join(c[0] for c in r['src']); print(k, 'draft', w(F[k]['text']), 'points', len(N[k]['notes']), 'cut', len(r['cut']), 'now', len(r['notes']), 'borrowed %.0f%%' % (100 * sum(c != 'D' for c in t) / len(t)), 'words', 27 * len(r['notes']), 'sections', len(r['sections']), r['article']['source'][:80], r['article']['date'], t)
    json.dump({'h|fresh|' + k: r for k, r in R.items()}, open('mix63.json', 'w'), ensure_ascii=False, indent=1); json.dump(dict(O, _n=8), open('job61/gen63.json', 'w'), ensure_ascii=False); print(len(O), 'prompts')
