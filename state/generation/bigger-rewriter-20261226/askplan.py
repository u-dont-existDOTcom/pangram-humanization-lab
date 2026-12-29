# the same questions to a bigger model on Joel's plan instead of the open one (reading only; none of it is ever training data).   python3 askplan.py IN.json OUT.json MODEL [N] [THREADS]
import json, sys, os, concurrent.futures as cf
import ccheck as c
D = json.load(open(sys.argv[1])); out, M = sys.argv[2:4]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 1; A = json.load(open(out + '.part')) if os.path.exists(out + '.part') else {}
def one(k):
    if len(A.get(k, [])) >= n: return k, A[k]
    L = []
    for _ in range(n):
        for _ in range(3):
            try:
                t = c.ask(M, D[k])
                if '[' in t or '{' in t: L.append(t); break
            except Exception as e: err = e
    return k, L
with cf.ThreadPoolExecutor(int(sys.argv[5]) if len(sys.argv) > 5 else 6) as ex:
    for i, (k, L) in enumerate(ex.map(one, D)):
        A[k] = L
        if i % 5 == 4: json.dump(A, open(out + '.part', 'w'), ensure_ascii=False)
json.dump(A, open(out, 'w'), ensure_ascii=False); print(M, len(A), 'answered', sum(bool(v) for v in A.values()))
