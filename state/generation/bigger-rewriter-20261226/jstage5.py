import json, sys; import ccheck as c
f, s = sys.argv[1:3]; O = json.load(open(f + '.json')); S = json.load(open(s)); P = {'%s|%s#%d' % (f, k, i): (S[k], x['t']) for k, v in O.items() for i, x in enumerate(v) if x['t'].strip()}
R = c.many('claude-haiku-5-5', P, 8, 8); json.dump(R, open(f + '-scores.json', 'w')); print(f, len(R), 'of', len(P), flush=True)
