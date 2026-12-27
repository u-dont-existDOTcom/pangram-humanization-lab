import sys
sys.argv = ['x', 'run3b']; s = open('/home/joel/claude-work/hip-test/run3/pairsjudge.py').read(); exec(s[:s.index('# file by file')]); TH = 30; STEP = 200
import pairok; D = R + '/out/direct/'; K = []
for f in ('joel-gemma', 'joel-mistral'):
    X = JL(D + f + '.jsonl'); J = judge({x['id']: (x['human'], x['ai']) for x in X}, D + 'j-%s.json' % f); g = [x for x in X if x['id'] in J and pairok.ok(J[x['id']], x['human'])]; K += g; print(f, len(X), 'good', len(g), {z: round(sum(len(v[z]) for v in J.values()) / len(J), 1) for z in ('missing', 'added', 'changed')})
open('job/trainj.jsonl', 'w').write(''.join(json.dumps(dict(id=x['id'], ai=x['ai'], human=x['human']), ensure_ascii=False) + '\n' for x in K)); print('pairs', len(K), 'texts', len({x['id'] for x in K}))
