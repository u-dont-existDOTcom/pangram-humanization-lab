# takes back changes in marked paragraphs of texts that turned.   python3 takeback.py TEXTS.json WIN.json OUT.json LOG.json [LOG.json ...]      logs: {id: {log: [{old, new, stays}]}}, the newest first; only texts that aren't fully Human are written
import json, re, sys
from pt190 import marks
T, W = (json.load(open(f)) for f in sys.argv[1:3]); logs = [json.load(open(f)) for f in sys.argv[4:]]; O = {}; w = lambda t: len(t.split())
def bad(t, mk): X = [(m.start(), m.end()) for m in re.finditer(r'[^\n]+(?:\n(?!\s*\n)[^\n]+)*', t)]; f = lambda lim: [(s, e) for s, e in X if any(min(e, y) - max(s, x) > lim * (e - s) for x, y in mk)]; return f(.2) or f(.03)
for d, win in W.items():
    if not re.search(r'\dA', win): continue
    t = T[d]; ps = [t[s:e] for s, e in bad(t, [(a, e) for a, e, l in marks(t, win) if l == 'A'])]; back = left = cuts = 0
    for i, p in enumerate(ps):   # paragraph by paragraph, the last change first
        q = p
        for L in logs:
            for x in reversed([x for x in L.get(d, {}).get('log', []) if x['stays']]):
                if x['new'] and q.count(x['new']) == 1: q = q.replace(x['new'], x['old']); back += 1
        if t.count(p) == 1: t = t.replace(p, q)
    O[d] = t; print(d, 'marked paragraphs', len(ps), 'taken back', back, 'words', w(T[d]), '->', w(t))
json.dump(O, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0)
