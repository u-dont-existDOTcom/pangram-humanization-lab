# which of the many tries go on: those the text detector takes for a person's, at most 24 a draft and setting.   python keep10.py TRIES.json SCORES.json OUT.json PROMPTS.json PROMPTSOUT.json [NOTESCORES.json]
import json, sys, collections
O = json.load(open(sys.argv[1])); A = json.load(open(sys.argv[2])); G = json.load(open(sys.argv[4])); C = collections.defaultdict(list); n = collections.Counter()
for k, v in A.items():
    a, i = k.rsplit('#', 1)
    if O[a][int(i)]['ended']:
        n[a] += 1
        if v[0] > -1.5: C[a].append((v[0], int(i)))
R = {}; P = {}
for a in O:
    for s, i in sorted(C[a], reverse=True)[:24]: R['%s~%d' % (a, i)] = [O[a][i]]; P['%s~%d' % (a, i)] = G[a]
json.dump(R, open(sys.argv[3], 'w'), ensure_ascii=False); json.dump(P, open(sys.argv[5], 'w'), ensure_ascii=False); print('KEPT', len(R), 'of', sum(n.values()), 'from', len({k.split('~')[0].split('|', 1)[1] for k in R}), 'drafts', flush=True)
