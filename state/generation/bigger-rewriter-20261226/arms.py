# the texts for Pangram: one try each, nothing chosen (the first try that ended and has 70 to 140% of the source's length); or the best of all tries by one detector.   python3 arms.py OUT.json VERSION[:DETECTOR] ...
import hashlib, json, sys
R2 = '/mnt/hdd/home/joel/claude-train/run2/out/many/'; R3 = '/mnt/hdd/home/joel/claude-train/run3/out/texts/'; import os
S = json.load(open('/home/joel/claude-work/hip-test/run2/job/tests-pass.json')); out = sys.argv[1]; O = {}; w = lambda s: len(s.split()); A = {}
for a in sys.argv[2:]:
    v, _, d = a.partition(':'); f = R2 + 'pass-%s.json' % v; T = json.load(open(f if os.path.exists(f) else R3 + 'pass-%s.json' % v)); Z = json.load(open(R2 + 'pass-%s-%s.json' % (v, d))) if d else None
    for k in S:
        ok = [i for i, x in enumerate(T[k]) if x['ended'] and (.7 <= w(x['t']) / w(S[k]) <= 1.4 if not d else .82 <= w(x['t']) / w(S[k]) <= 1.25) and w(x['t']) >= 50] or [0]
        i = ok[0] if not d else max(ok, key=lambda i: sum(Z['%s#%d' % (k, i)])); t = T[k][i]['t']; A['%s|%s#%d' % (a, k, i)] = t
K = sorted(A, key=lambda q: hashlib.sha256(q.encode()).hexdigest())   # mixed, so that a change of the detector during the evening would hit all versions alike
json.dump({q: dict(text=A[q], sha256=hashlib.sha256(A[q].encode()).hexdigest()) for q in K}, open(out, 'w'), ensure_ascii=False, indent=1); print(len(K), 'texts', sum(-(-w(A[q]) // 100) for q in K), 'credits', {a: round(sum(w(t) for q, t in A.items() if q.startswith(a + '|')) / sum(map(w, S.values())), 2) for a in sys.argv[2:]})
