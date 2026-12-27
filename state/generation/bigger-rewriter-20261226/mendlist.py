import json
from pairok import *
X, J = load('all-flow'); O = []
for x in X:
    j = J.get(x['id'])
    if j is None or ok(j, x['human']): continue
    c = [a for a in j['added'] if concrete(a, x['human'])]
    if len(j['missing']) + len(j['changed']) + len(c) > 9: continue
    O.append(dict(id=x['id'], human=x['human'], ai=x['ai'], missing=j['missing'], changed=j['changed'], added=c, turned=x['turned'], rep=x['rep']))
open('mend.jsonl', 'w').write(''.join(json.dumps(o, ensure_ascii=False) + '\n' for o in O)); print('MENDLIST', len(O), 'of', len(X), 'good already', sum(ok(J[x['id']], x['human']) for x in X if x['id'] in J))
