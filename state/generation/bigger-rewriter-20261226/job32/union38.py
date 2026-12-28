# repairs that at least two of the open model's readings agree on (or all of one reading), and the careful reader's verdict before and after.   python3 union38.py ANSWERS.json SOURCE_CHECKS.json OUT_CHECKS.json LOG.json RATINGS.json [NEED]
import json, re, sys, random, hashlib, collections, statistics as st, concurrent.futures as cf
AN, SRC, OUT, LOG, RAT = sys.argv[1:6]; need = int(sys.argv[6]) if len(sys.argv) > 6 else 2; GN = sys.argv[7] if len(sys.argv) > 7 else 'gen36'
A = json.load(open(AN)); C = json.load(open(SRC)); sys.argv = ['x', 'rate', GN, RAT]
import rate33 as r
sys.path.insert(0, 'job32'); from mend13 import split, apply
N = {}; L = {}; V = collections.defaultdict(list); f = r.f
for k, v in A.items():
    t = C[k]['text']; by = collections.defaultdict(list); n = 0
    for s in v:
        try: E = [e for e in json.loads(re.search(r'\[\s*(\{.*\})?\s*\]', s, re.S).group(0), strict=False) if isinstance(e, dict) and str(e.get('s', '')).isdigit()]
        except Exception: continue
        n += 1; [by[int(e['s'])].append(e) for e in {int(e['s']): e for e in E}.values()]
    S = split(t); pick = []
    for s, es in sorted(by.items()):
        if len(es) < need or s > len(S): continue
        old = S[s - 1][0].strip(); cut = [e for e in es if not str(e.get('new', '')).strip()]
        if len(old.split()) < 4 and '\n' in S[s - 1][1]: continue   # a heading stays
        pick.append(cut[0] if len(cut) * 2 > len(es) else max((e for e in es if str(e.get('new', '')).strip()), key=lambda e: len(set(e['new'].lower().split()) & set(old.lower().split())) / max(1, len(set(e['new'].lower().split()) | set(old.lower().split())))))
    new, log = apply(t, pick); q = k.replace('random:', 'agreed:'); N[q] = dict(text=new, sha256=hashlib.sha256(new.encode()).hexdigest()); L[q] = log; i = k.split('|', 1)[1].split('#')[0]
    print(q, n, 'readings', len(t.split()), '->', len(new.split()), 'changed', sum(e['kind'] == 'changed' for e in log), 'cut', sum(e['kind'] == 'cut' for e in log), 'of', len(S)); V[i] += [('before|' + k, t), ('agreed|' + q, new)]
json.dump(N, open(OUT, 'w'), ensure_ascii=False, indent=0); json.dump(L, open(LOG, 'w'), ensure_ascii=False, indent=1)
g = random.Random(5); Q = [(i, g.sample(x, len(x))) for i, x in V.items() for _ in range(3)]; R = collections.defaultdict(list)
with cf.ThreadPoolExecutor(9) as ex:
    for z in ex.map(r.one, Q): [R[k].append(x) for k, x in z.items()]
json.dump(R, open(RAT, 'w'), ensure_ascii=False, indent=0)
for a in ('before', 'agreed'): Z = [x for k, v in R.items() if k.startswith(a) for x in v]; print(a, len(Z), ' '.join('%s %.1f' % (q, st.mean(x[q] for x in Z)) for q in f + ('words',)))
for q in list(L)[:18]: print('\n' + q); [print('  -', e['old'][:200], '\n  +', e['new'][:200], '\n    ', e['why']) for e in L[q]]
