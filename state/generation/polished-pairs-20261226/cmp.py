import json, sys
T = '/mnt/hdd/home/joel/claude-train/run2/out/texts/'
g = lambda k: 'N1-4' if k[0] == 'N' else 'twelve more' if k[0] == 'B' else "Joel's ten" if k[0] == 'T' else 'five posts'
for r in sys.argv[1:]:
    z = json.load(open(T + r + ('-scores0.json' if r[0] == 'm' else '-scores.json'))); t = json.load(open(T + r + '.json')); d = {}; L = {}
    for q, v in z.items(): d.setdefault(g(q), []).append(v[0]); d.setdefault(q.split('#')[0], []).append(v[0])
    S = json.load(open('/home/joel/claude-work/hip-test/run2/job/tests.json')); ra = [len(c['t'].split()) / len(S[k].split()) for k in t for c in t[k]]
    print(r, {k: round(sum(v) / len(v), 2) for k, v in d.items() if ' ' in k or k == 'N1-4'}, 'over 0:', sum(v[0] > 0 for q, v in z.items() if q[0] in 'NB'), 'of', sum(q[0] in 'NB' for q in z), 'length %.2f' % (sum(ra) / len(ra)), 'ended', sum(c['ended'] for k in t for c in t[k]), 'of', len(ra)); print('   ', {k: [round(x, 1) for x in v] for k, v in d.items() if k[0] in 'NB' and k != 'N1-4'})
