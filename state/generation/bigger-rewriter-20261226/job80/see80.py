import json, collections, random
from build80 import ok
J = [json.loads(l) for l in open('out/texts/rev80.jsonl')]; c = collections.Counter(); k = collections.Counter(); G = []; B = collections.defaultdict(list)
for j in J:
    r, why = ok(j); c[why] += 1; k[j['kind'], bool(r)] += 1
    if r: G.append((j, r))
    else: B[why].append(j)
print(len(J), dict(c)); print({a: (k[a, True], k[a, False]) for a in {x for x, _ in k}})
g = random.Random(3)
for j, r in g.sample(G, 9): print('\n##', j['kind']); print('HUMAN:', j['passage'][:700]); print('DAMAGED:', r['q'][:700]); print('NOTE:', r['note'])
for w in ('quote not there', 'note gives the wording', 'unreadable', 'too much changed'):
    if B[w]: print('\n--', w, B[w][0]['out'][:600])
