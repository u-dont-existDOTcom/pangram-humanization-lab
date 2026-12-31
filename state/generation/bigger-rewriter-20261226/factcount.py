# strict judge, N readings a text.   python3 factcount.py TEXTS.json [N]
import json, statistics as st, sys, concurrent.futures as cf
sys.argv, A = [sys.argv[0], 'x', 'x'], sys.argv
from factmend import judge, KINDS
D = json.load(open(A[1])); n = int(A[2]) if len(A) > 2 else 2
with cf.ThreadPoolExecutor(8) as ex: X = list(ex.map(lambda j: (j[0], judge(j[0], D[j[0]])), [(d, i) for d in D for i in range(n)]))
for d in D: print(d, [' '.join(str(len(x[z])) for z in KINDS) for e, x in X if e == d], 'NEW:', ' // '.join(next(x for e, x in X if e == d)['new'])[:200])
print(len(D), 'texts:', ' '.join('%s %.1f' % (z, st.mean(len(x[z]) for _, x in X)) for z in KINDS))
