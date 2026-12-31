# a repair that turned the text isn't only taken back: the same repair is tried in other words.   python3 reword.py TEXTS.json WIN.json LOG.json BACK_OUT.json REWORDED_OUT.json LOG_OUT.json
#   BACK: the changes in marked paragraphs taken back; REWORDED: in their place the same repairs in other words, each checked against the draft
import concurrent.futures as cf, json, re, sys
A = sys.argv; sys.argv = [A[0], 'x', 'x']
from factmend import js, Q
from source76 import F
from pt190 import marks
w = lambda t: len(t.split())
P = """An editor repaired a place in an article so that it agrees with the author's draft (ORIGINAL) again. The repair is right, but it sounds like a machine: too neat, too complete. Make the same repair in another way.

- Start from BEFORE and change as little as you can. AFTER shows what the repair has to bring about; use other words and another sentence shape than AFTER.
- Say it the way the writer of BEFORE talks, as he would add or correct it in passing. A half sentence is enough. Plain words, no dash, no "not X but Y", no row of three, no summing up.
- Nothing that ORIGINAL doesn't say. Everything else in BEFORE stays word for word.

Give three different versions. Reply with JSON only: ["...", "...", "..."]

ORIGINAL
%s

THE PARAGRAPH IT STANDS IN
%s

BEFORE
%s

AFTER
%s"""
T, W, L = (json.load(open(f)) for f in A[1:4]); B = {}; N = {}; log = []
def paras(t): return [(m.start(), m.end()) for m in re.finditer(r'[^\n]+(?:\n(?!\s*\n)[^\n]+)*', t)]
def bad(t, mk):
    f = lambda lim: [(s, e) for s, e in paras(t) if any(min(e, y) - max(s, x) > lim * (e - s) for x, y in mk)]; return f(.2) or f(.03)
jobs = []
for d, win in W.items():
    if d not in L or not re.search(r'\dA', win): continue
    t = T[d]; ps = [t[s:e] for s, e in bad(t, [(a, e) for a, e, l in marks(t, win) if l == 'A'])]; ch = []
    for x in reversed([x for x in L[d]['log'] if x['stays'] and x['new']]):
        p = next((p for p in ps if p.count(x['new']) == 1), None)
        if p and t.count(x['new']) == 1: ch.append(dict(x, para=p))
    b = t
    for x in ch:
        if b.count(x['new']) == 1: b = b.replace(x['new'], x['old'])
    B[d] = b; N[d] = t; jobs += [(d, x) for x in ch]; print(d, 'marked paragraphs', len(ps), 'repairs in them', len(ch), 'words', w(t), '->', w(b))
def one(j):
    d, x = j
    for v in (js('codex:gpt-6.2-sol', P % (F[d]['text'], x['para'], x['old'], x['new']), r'\[', r'\]') or [])[:3]:
        v = str(v).strip()
        if v in (x['old'], x['new']) or not v: continue
        c = js('claude-sonnet-5-6', Q % (F[d]['text'], x['old'], v), r'\{', r'\}') or dict(wrong=['no answer'])
        if not (c.get('wrong') or c.get('lost')): return d, x, v
    return d, x, None
with cf.ThreadPoolExecutor(8) as ex: R = list(ex.map(one, jobs))
for d, x, v in R:
    ok = N[d].count(x['new']) == 1
    if ok: N[d] = N[d].replace(x['new'], v or x['old'])
    log.append(dict(text=d, old=x['old'], first=x['new'], new=v, put_in=ok)); print(d, '|', (v or 'NONE, stays as before')[:260].replace('\n', ' / '))
json.dump(B, open(A[4], 'w'), ensure_ascii=False, indent=0); json.dump(N, open(A[5], 'w'), ensure_ascii=False, indent=0); json.dump(log, open(A[6], 'w'), ensure_ascii=False, indent=1)
