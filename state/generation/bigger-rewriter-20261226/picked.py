# edited drafts, worded by our model: eight tries each; Claude Haiku picks the one with the fewest claims different plus places broken, against the edited draft
import hashlib, json, sys
import ccheck as c
name, src, out, pre = sys.argv[1:5]; S = json.load(open(src)); O = json.load(open(name + '.json')); P = {}
for k, L in O.items():
    if pre and not k.startswith(pre): continue
    for i, x in enumerate(L):
        if x['ended'] and .5 < len(x['t'].split()) / len(S[k].split()) < 1.7: P['%s|%s#%d' % (name, k, i)] = (S[k], x['t'])
R = c.many('claude-haiku-5-5', P, 4, 24); B = {}
for q, r in R.items():
    k = q.rsplit('#', 1)[0]
    if k not in B or sum(r) < sum(B[k][1]): B[k] = (q, r)
json.dump({q: r for q, r in R.items()}, open(name + (pre or '') .replace('|', '') + '-scores.json', 'w'))
json.dump({q: dict(text=P[q][1], sha256=hashlib.sha256(P[q][1].encode()).hexdigest()) for k, (q, r) in B.items()}, open(out, 'w'), ensure_ascii=False, indent=1)
print(name, pre, 'tries', len(R), 'claims %.1f broken %.1f' % (sum(r[0] for r in R.values()) / len(R), sum(r[1] for r in R.values()) / len(R)), '| picked: claims %.1f broken %.1f' % (sum(r[0] for q, r in B.values()) / len(B), sum(r[1] for q, r in B.values()) / len(B)))
for k, (q, r) in B.items(): print(q, r, 'words', len(P[q][0].split()), '->', len(P[q][1].split()))
