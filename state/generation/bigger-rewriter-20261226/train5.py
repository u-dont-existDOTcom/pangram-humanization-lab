# the pairs for the 14B, 26 Dec evening: articles only (no forum answers), the AI side of the good articles in a model's flow and with a model's repetitions wherever such a version keeps the facts
import json, os, sys
D = '/mnt/hdd/home/joel/claude-train/run3b/out/direct/'; JL = lambda f: [json.loads(l) for l in open(f)]; w = lambda s: len(s.split())
old = {x['id'] for x in JL('../run2/job/old.jsonl')}; kind = {x['id']: x['kind'] for x in JL('../pairs/people-pairs.jsonl')}
base = [x for x in JL('job/train2.jsonl') if kind.get(x['id'], 'old') in ('old', 'opinion', 'advice (web)')]
import pairok
S = json.load(open(D + 'sense.json')) if os.path.exists(D + 'sense.json') else {}
tot = lambda j: sum(len(v) for v in j.values()); out = {}; n = {}
def take(f, name, mx):
    if not os.path.exists(D + 'j-%s.json' % f): return
    J = json.load(open(D + 'j-%s.json' % f)); k = 0
    for x in JL(D + f + '.jsonl'):
        j = J.get(x['id'])
        if j is None or x['id'] in out or (not pairok.ok(j, x['human']) or S.get(f + x['id']) != 'yes' if name.startswith('flow') else j['missing'] or tot(j) > mx) or not .6 < w(x['ai']) / w(x['human']) < 2.2: continue
        out[x['id']] = dict(id=x['id'], ai=x['ai'], human=x['human'], way=name); k += 1
    n[name] = k
take('all-flow', 'flow', 0); take('all-flowm', 'flow mended', 0); take('all-gemma', 'plain', 2); take('all-long', 'plain long', 2)
have = {x['human'].strip() for x in out.values()}; base = [x for x in base if x['id'] not in out and x['human'].strip() not in have]
R = [dict(id=x['id'], ai=x['ai'], human=x['human']) for x in base] + [dict(id=x['id'], ai=x['ai'], human=x['human']) for x in out.values()]
open('job/train5.jsonl', 'w').write(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in R))
print('train5', len(R), 'old and web', len(base), n, 'mean words %.0f, over 900 words %d' % (sum(w(x['human']) for x in R) / len(R), sum(w(x['human']) > 900 for x in R)))
