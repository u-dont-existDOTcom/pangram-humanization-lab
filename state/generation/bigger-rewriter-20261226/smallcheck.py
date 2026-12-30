# every small change is held against the author's draft before it may stay (it was one that made a tester the designer of the dashboard).   python3 smallcheck.py BASE.json CHANGED.json OUT.json [LOG.json]
import concurrent.futures as cf, difflib, hashlib, json, re, sys
import ccheck as cc
from source76 import F
B, C = (json.load(open(f)) for f in sys.argv[1:3]); par = lambda t: [p for p in re.split(r'\n\s*\n', t) if p.strip()]; did = lambda k: k.split('#')[0].split('|')[-1]; w = lambda t: len(t.split())
Q = """ORIGINAL is an author's draft. OLD is a place in an article made from it, NEW is the same place after an editor changed it. Look only at what the change did:
wrong: a statement in NEW, not in OLD, that says something else than ORIGINAL or than the rest of the place (who did what, figure, cause, order, how certain), or makes up a fact, a person, a feeling of the author or an event
lost: a point of ORIGINAL that OLD says and NEW no longer says
Plain reasons anybody can check, everyday examples and other wording are fine.
Reply with JSON only: {"wrong": ["..."], "lost": ["..."]}

ORIGINAL
%s

OLD
%s

NEW
%s"""
J = []
for k, v in C.items():
    d = did(k); a = par(next(x for q, x in B.items() if did(q) == d)['text']); b = par(v['text'])
    for op, i, j, m, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal': continue
        if op == 'replace' and j - i == n - m: J += [(k, i + z, i + z + 1, m + z, m + z + 1, a, b) for z in range(j - i)]
        else: J.append((k, i, j, m, n, a, b))
def one(x):
    k, i, j, m, n, a, b = x
    for _ in range(4):
        try: r = json.loads(re.search(r'\{.*\}', cc.ask('claude-sonnet-5-6', Q % (F[did(k)]['text'], '\n\n'.join(a[i:j]) or '(nothing)', '\n\n'.join(b[m:n]) or '(cut)')), re.S)[0], strict=False); return x, r
        except Exception: pass
    return x, dict(wrong=['no answer'], lost=[])
with cf.ThreadPoolExecutor(8) as ex: R = list(ex.map(one, J))
O = {}; log = []
for k, v in C.items():
    b = par(v['text']); back = 0; mine = [z for z in R if z[0][0] == k]
    for (q, i, j, m, n, a, _), r in sorted(mine, key=lambda z: -z[0][3]):
        bad = (r.get('wrong') or []) + (r.get('lost') or []); log.append(dict(text=did(k), old='\n\n'.join(a[i:j]), new='\n\n'.join(b[m:n]), wrong=r.get('wrong'), lost=r.get('lost'), taken_back=bool(bad)))
        if bad: b[m:n] = a[i:j]; back += 1
    t = '\n\n'.join(b); O[k + 'c'] = dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()); print(did(k), 'places changed', len(mine), 'taken back', back, 'words', w(t))
json.dump(O, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0)
if len(sys.argv) > 4: json.dump(log, open(sys.argv[4], 'w'), ensure_ascii=False, indent=1)
for l in log: print(l['text'], 'BACK' if l['taken_back'] else 'stays', l['wrong'], l['lost'])
