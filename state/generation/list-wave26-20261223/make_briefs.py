#!/usr/bin/env python3
"""Wave 26's eight briefs. Arm C is wave 25's arm C brief; for wave 22's three products the same two additions go into wave 22's brief, in the same place. Arm L is arm C with one more rule: what only names or measures goes in the list. Two writers get each brief."""
import hashlib, json, pathlib
H = pathlib.Path(__file__).resolve().parent; G = H.parent; J = lambda p: json.loads((G / p).read_text('utf-8'))
w22, w25 = J('product-figures-wave22-20261223/prompts.json'), J('tails-wave25-20261223/prompts.json')
AT = "Don't write about what isn't known."; NEXT = " You decide the order."
c = w25['T3C']; i = c.index(AT) + len(AT); ADD = c[i:c.index(NEXT, i)]; assert ADD.startswith(" Every sentence has to tell") and ADD.endswith("unless the facts above say that themselves.")
LIST = " The list isn't only for measurements. A fact, or part of a fact, that only names a part, a feature or a standard, or only gives a figure, goes in the list and not in a paragraph: what it is, a colon, and the name or the figure, with its condition after it. The paragraphs are only for what a list can't say. Nothing goes in both, and nothing is left out."
o = {}
for k, b in [('T3', c), ('P1', None), ('P2', None), ('P3', None)]:
    if b is None:
        b = w22[k]; assert b.count(AT + NEXT) == 1; b = b.replace(AT + NEXT, AT + ADD + NEXT)
    assert b.count(ADD) == 1; o[k + 'C'] = b; o[k + 'L'] = b.replace(ADD, ADD + LIST)
(H / 'prompts.json').write_text(json.dumps(o, indent=1, ensure_ascii=False), 'utf-8')
L = ['%s %s' % (k, hashlib.sha256(v.encode()).hexdigest()[:16]) for k, v in o.items()]; (H / 'brief-hashes.txt').write_text('\n'.join(L) + '\n'); print('\n'.join(L))
