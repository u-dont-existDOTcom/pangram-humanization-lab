# the pairs of the first round once more, without its lesson that longer is better: the better try keeps to the length asked for, and in every second pair it is the shorter one.   python pairs22.py OUT.jsonl     (needs tries21, judged21 and the marks in out/texts)
import json, random, re, sys, collections, statistics as st
import judge21 as j
from pairs21 import chat, me, bad
C = j.load(); A = json.load(open('out/texts/judged21.json')); T = j.T; g = random.Random(22); O = []; L = lambda q: j.w(T[q]['t']); n = collections.Counter()
for k, c in C.items():
    want = j.want[k]; c = [(s, q, A[q]) for s, q in c if q in A]; good = [x for x in c if .8 <= L(x[1]) / want <= 1.15 and x[2]['clear'] >= 7 and x[2]['senseless'] <= 1 and x[2]['wrong'] <= 1 and x[2]['invented'] <= 1 and x[2]['twice'] <= 1 and chat(T[x[1]]['t']) <= .4 and me(T[x[1]]['t']) <= max(.3, me(' '.join(j.NO[k])))]; used = set()
    for s, q, z in good[:2]:
        lo = [x for x in c if x[0] <= s - 1.2 and x[1] not in used and .75 <= L(x[1]) / L(q) <= 1.5]
        if lo: x = min(lo, key=lambda x: x[0] - .8 * (L(x[1]) > L(q))); used.add(x[1]); O.append(dict(kind='person', k=k, prompt=j.Q[k], chosen=T[q]['t'], rejected=T[x[1]]['t'], a=q, b=x[1]))
    if good:
        s, q, z = good[0]; mud = [x for x in c if x[1] not in used and bad(x[2]) >= bad(z) + 2.5 and .7 <= L(x[1]) / L(q) <= 1.6]
        if mud: x = max(mud, key=lambda x: bad(x[2])); O.append(dict(kind='clear', k=k, prompt=j.Q[k], chosen=T[q]['t'], rejected=T[x[1]]['t'], a=q, b=x[1]))
sh = [x for x in O if L(x['a']) <= L(x['b'])]; lg = [x for x in O if L(x['a']) > L(x['b'])]; g.shuffle(lg); O = sh + lg[:len(sh)]; g.shuffle(O); [n.update([x['kind']]) for x in O]; open(sys.argv[1], 'w').write(''.join(json.dumps(o, ensure_ascii=False) + '\n' for o in O)); print('PAIRS', len(O), dict(n), 'length asked for x%.2f better, x%.2f worse, better one longer in %.0f%%' % (st.mean(L(x['a']) / j.want[x['k']] for x in O), st.mean(L(x['b']) / j.want[x['k']] for x in O), 100 * st.mean(L(x['a']) > L(x['b']) for x in O)))
