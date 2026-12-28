# the open model's plans: the best of four that keeps every point of the draft, as prompts for the writer.   python3 open34.py
import json, re, collections, os
import prep24 as p
T = '/mnt/hdd/home/joel/claude-train/run32/out/texts/plan34-out.json'; R = json.load(open(T)); M = json.load(open('mix33.json')); O = {}; Z = {}
for i, L in R.items():
    d = i if '|' in i else 'model|' + i; A = p.NO[d]; C = set(M[i]['cut']); best = None
    for t in L:
        try: N = json.loads(re.search(r'\{.*\}', t, re.S).group(0), strict=False)['plan']; N = [dict(r, note=re.sub(r'\s*\((?:[DE]\d+(?:,\s*)?)+\)', '', r['note'])) for r in N if r.get('note')]
        except Exception: continue
        f = {str(x) for r in N for x in r.get('from', [])}; miss = [n for n in range(1, len(A) + 1) if n not in C and 'D%d' % n not in f]; e = len({x for x in f if x[:1] == 'E'}); s = -len(miss) * 2 + min(e, 12) * .4 - sum(len(r['note'].split()) > 26 for r in N) * .2 - abs(len(N) - len(M[i]['plan'])) * .05
        if best is None or s > best[0]: best = (s, N, miss, e)
    if not best: print('no plan', i); continue
    s, N, miss, e = best; Z[i] = dict(plan=N, missing=miss, share=sum(any(str(x)[:1] == 'E' for x in r.get('from', [])) for r in N) / len(N)); q = p.G['s0|' + d]; req = re.search(r'<request>\n(.*?)\n</request>', q, re.S)[1]; n = max(350, min(1100, sum(len(r['note'].split()) for r in N) * 1.55)); print(i, 'notes', len(N), 'share %.0f%%' % (100 * Z[i]['share']), 'missing', miss, 'words', round(n)); O['o2|' + i] = p.head(req, [r['note'] for r in N], 'many', 'many', 'none', n)
json.dump(Z, open('mix34.json', 'w'), ensure_ascii=False, indent=1); json.dump(dict(O, _n=8), open('job32/gen34.json', 'w'), ensure_ascii=False); print(len(O)); print('\n'.join(r['note'] for r in Z['fresh|F08']['plan'][:14]))
