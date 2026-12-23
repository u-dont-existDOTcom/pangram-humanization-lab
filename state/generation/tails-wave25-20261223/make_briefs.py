#!/usr/bin/env python3
"""Wave 25's briefs: arm B is wave 24's no-padding brief, unchanged; arm C is the same with one more sentence on tails. Two writers get each brief."""
import hashlib, json, pathlib
H = pathlib.Path(__file__).resolve().parent; old = json.loads((H.parent / 'padding-wave24-20261223/prompts.json').read_text('utf-8'))
END = "a shorter text is fine as long as every fact is in it with its conditions."
TAIL = " Say the fact and go on. Don't end a sentence with, or follow it by, what the fact allows, gives or means (\"allowing ...\", \"giving ...\", \"so you can ...\", \"This lets you ...\"), unless the facts above say that themselves."
o = {}
for k in ['T3', 'T4', 'S4']:
    b = old[k + 'B']; assert b.count(END) == 1; o[k + 'B'] = b; o[k + 'C'] = b.replace(END, END + TAIL)
(H / 'prompts.json').write_text(json.dumps(o, indent=1, ensure_ascii=False), 'utf-8')
L = ['%s %s' % (k, hashlib.sha256(v.encode()).hexdigest()[:16]) for k, v in o.items()]; (H / 'brief-hashes.txt').write_text('\n'.join(L) + '\n'); print('\n'.join(L))
