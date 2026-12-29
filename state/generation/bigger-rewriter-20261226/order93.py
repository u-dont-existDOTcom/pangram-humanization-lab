# the editor moves whole paragraphs, since the writer only sees the one he revises.   python3 order93.py ask UNITS FIELD OUT.json | put UNITS FIELD ANSWERS.json NEWFIELD
import json, re, sys
from loop90 import par, js
P = """You are the editor of the article below; its paragraphs are numbered (headings and list items count as paragraphs). It was put together from parts written separately. Only the order is your concern now: does something come before what it needs (a term, a step, a decision that is explained later), does a paragraph stand under the wrong heading or far from what it belongs to, does the text start with something that isn't its beginning?

Move as little as possible. If the order is good, reply with []. Otherwise reply with JSON only, one entry for each paragraph (or run of paragraphs) that has to move: [{"from": [5, 6], "after": 14, "why": "at most 15 words"}]. "after": 0 means to the very beginning. Never move a list item away from its list.

%s"""
what, U, f = sys.argv[1:4]; R = json.load(open(U))
if what == 'ask': json.dump({k: P % '\n\n'.join('[%d] %s' % (i, x) for i, x in enumerate(par(v[0][f]), 1)) for k, v in R.items()}, open(sys.argv[4], 'w'), ensure_ascii=False); print(len(R))
else:
    A = json.load(open(sys.argv[4])); new = sys.argv[5]; n = 0
    for k, v in R.items():
        X = par(v[0][f]); O = list(range(1, len(X) + 1)); log = []
        for e in js((A.get(k) or [''])[0], r'\[', r'\]') or []:
            try: S = [int(i) for i in e['from'] if int(i) in O]; a = int(e['after'])
            except Exception: continue
            if not S or a in S or not 0 <= a <= len(X) or len(S) > .5 * len(X): continue
            O = [i for i in O if i not in S]; j = O.index(a) + 1 if a else 0; O[j:j] = S; log.append(dict(moved=[X[i - 1][:120] for i in S], after=X[a - 1][:80] if a else '(beginning)', why=e.get('why'))); n += 1
        v[0][new] = '\n\n'.join(X[i - 1] for i in O); v[0]['moves_' + new] = log
    json.dump(R, open(U, 'w'), ensure_ascii=False); print(n, 'moves in', sum(bool(v[0]['moves_' + new]) for v in R.values()), 'of', len(R), 'texts')
