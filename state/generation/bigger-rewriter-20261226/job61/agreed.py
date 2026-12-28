import json, re, sys, collections
sys.path.insert(0, 'job32'); from mend13 import split, apply
ws = lambda s: set(s.lower().split())
def agree(t, S68, need):
    by = collections.defaultdict(list)
    for s in S68:
        try: E = [e for e in json.loads(re.search(r'\[\s*(\{.*\})?\s*\]', s, re.S).group(0), strict=False) if isinstance(e, dict) and str(e.get('s', '')).isdigit()]
        except Exception: continue
        [by[int(e['s'])].append(e) for e in {int(e['s']): e for e in E}.values()]
    S = split(t); pick = []
    for s, es in sorted(by.items()):
        if len(es) < need or not 0 < s <= len(S): continue
        old = S[s - 1][0].strip(); full = [e for e in es if str(e.get('new', '')).strip()]
        if len(old.split()) < 8 and not re.search(r'[.!?:]["”’)]?$', old): continue
        pick.append(next(e for e in es if not str(e.get('new', '')).strip()) if (len(es) - len(full)) * 2 > len(es) or not full else max(full, key=lambda e: sum(len(ws(e['new']) & ws(g['new'])) / max(1, len(ws(e['new']) | ws(g['new']))) for g in full) + len(ws(e['new']) & ws(old)) / max(1, len(ws(e['new']) | ws(old)))))
    return apply(t, pick)
