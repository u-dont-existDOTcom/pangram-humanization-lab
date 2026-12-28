# puts in the changes that at least NEED of the open model's readings agree on.   python3 agree48.py ANSWERS.json SOURCE_CHECKS.json OUT_CHECKS.json LOG.json WORD [NEED]
import json, re, sys, hashlib, collections
sys.path.insert(0, 'job32'); from mend13 import split, apply
AN, SRC, OUT, LOG, WORD = sys.argv[1:6]; need = int(sys.argv[6]) if len(sys.argv) > 6 else 2; A = json.load(open(AN)); C = json.load(open(SRC)); N = {}; L = {}; ws = lambda s: set(s.lower().split())
for k, x in C.items():
    t = x['text']; by = collections.defaultdict(list); n = 0
    for s in A.get(k, []):
        try: E = [e for e in json.loads(re.search(r'\[\s*(\{.*\})?\s*\]', s, re.S).group(0), strict=False) if isinstance(e, dict) and str(e.get('s', '')).isdigit()]
        except Exception: continue
        n += 1; [by[int(e['s'])].append(e) for e in {int(e['s']): e for e in E}.values()]
    S = split(t); pick = []
    for s, es in sorted(by.items()):
        if len(es) < need or not 0 < s <= len(S): continue
        old = S[s - 1][0].strip(); full = [e for e in es if str(e.get('new', '')).strip()]
        if len(old.split()) < 8 and not re.search(r'[.!?:]["”’)]?$', old): continue   # a heading stays
        if (len(es) - len(full)) * 2 > len(es) or not full: pick.append(next(e for e in es if not str(e.get('new', '')).strip()))
        else:   # the change most like the others, so no outlier gets in
            pick.append(max(full, key=lambda e: sum(len(ws(e['new']) & ws(f['new'])) / max(1, len(ws(e['new']) | ws(f['new']))) for f in full) + len(ws(e['new']) & ws(old)) / max(1, len(ws(e['new']) | ws(old)))))
    new, log = apply(t, pick); q = re.sub(r'^([^:]+):[^:]+:', r'\1:%s:' % WORD, k); N[q] = dict(text=new, sha256=hashlib.sha256(new.encode()).hexdigest()); L[q] = log
    print(q, n, 'readings', len(t.split()), '->', len(new.split()), 'changed', sum(e['kind'] == 'changed' for e in log), 'cut', sum(e['kind'] == 'cut' for e in log), 'of', len(S))
json.dump(N, open(OUT, 'w'), ensure_ascii=False, indent=0); json.dump(L, open(LOG, 'w'), ensure_ascii=False, indent=1)
