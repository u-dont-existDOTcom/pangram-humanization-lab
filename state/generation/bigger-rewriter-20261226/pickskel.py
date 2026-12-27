# four tries each by number 47 on the drafts with every point made once; Claude picks the one with the fewest claims different plus broken places (never Pangram); writes checks19.json
import hashlib, json, sys
import ccheck as c
S = json.load(open('t-skel.json')); O = json.load(open('skel47.json')); P = {}
for k, L in O.items():
    for i, x in enumerate(L):
        if x['ended'] and len(x['t'].split()) > .5 * len(S[k].split()): P['%s#%d' % (k, i)] = (S[k], x['t'])
R = c.many('claude-haiku-5-5', P, 4, 16); B = {}
for q, r in R.items():
    k = q.split('#')[0]
    if k not in B or sum(r) < sum(B[k][1]): B[k] = (q, r)
json.dump({q: dict(scores=r) for q, r in R.items()}, open('skel47-scores.json', 'w'), indent=0)
json.dump({q: dict(text=P[q][1], sha256=hashlib.sha256(P[q][1].encode()).hexdigest()) for k, (q, r) in B.items()}, open('checks19.json', 'w'), ensure_ascii=False, indent=1)
print('all tries: claims %.1f broken %.1f' % (sum(r[0] for r in R.values()) / len(R), sum(r[1] for r in R.values()) / len(R)))
for k, (q, r) in B.items(): print(q, r, 'words', len(S[k].split()), '->', len(P[q][1].split()))
