# where does the verdict turn, and does it need one continuous text? Passages of number 47 that read fully Human alone.   -> checks8.json
import hashlib, json, random
J = lambda f: json.load(open(f)); C = J('/tmp/checks2.json'); w = lambda s: len(s.split()); one = {q.split('|')[1].split('#')[0]: v['text'].strip() for q, v in C.items() if q.startswith('m47|')}; W7 = J('checks7.json'); O = {}
S = {'N4': [one['N4.%d' % i] for i in range(4)], 'N1w': [W7['part|N1.%d' % i]['text'] for i in range(4)]}
for t, P in S.items():
    for n in (1, 2, 3, 4):
        for i in range(0, 5 - n):
            if t == 'N1w' and n in (1, 4): continue
            O['run|%s|%s' % (t, 'ABCD'[i:i + n])] = '\n\n'.join(P[i:i + n])
H = ['N4.0', 'N4.1', 'N4.2', 'N4.3', 'N2.0', 'N2.1', 'N2.2', 'N1.0', 'N1.2', 'B007.0', 'B007.3', 'B014.0', 'B014.1', 'B014.2', 'B018.3', 'B019.4', 'B020.1', 'B031.2', 'B036.2', 'B036.3', 'B041.0', 'B041.3', 'B042.1', 'B042.2', 'B042.3', 'B045.0']   # all read fully Human alone
M = [('N4.0', 'B041.0', 'N2.1', 'B036.2'), ('N1.0', 'B042.1', 'B014.1', 'N4.2'), ('B045.0', 'N2.2', 'B007.0', 'B020.1')]
for i, m in enumerate(M): assert all(k in H for k in m); O['mixed|%d|%s' % (i, '+'.join(m))] = '\n\n'.join(one[k] for k in m)
P = [json.loads(l) for l in open('people2.jsonl')]; g = random.Random(21); hs = g.sample([x for x in P if 560 <= w(x['human']) <= 640 and x['kind'] in ('essay or opinion', 'business or workplace')], 2)
for i, x in enumerate(hs): O['person|%d' % i] = x['human']; print(x['url'])
json.dump({q: dict(text=v, sha256=hashlib.sha256(v.encode()).hexdigest()) for q, v in O.items()}, open('checks8.json', 'w'), ensure_ascii=False, indent=1); print(len(O), 'texts', sum(-(-w(v) // 100) for v in O.values()), 'credits', {q: w(v) for q, v in O.items()})
