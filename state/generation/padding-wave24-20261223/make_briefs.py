#!/usr/bin/env python3
"""Wave 24's eight briefs: wave 23's four failed products, arm A (its brief, unchanged) and arm B (one addition to the form)."""
import hashlib, json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent; W = H.parent / 'technical-products-wave23-20261223'; sys.path.insert(0, str(H.parents[2] / 'scripts')); sys.path.insert(0, str(W))
from wave_brief import brief
from make_targets import V3
NOPAD = " Every sentence has to tell the reader something that no other sentence tells them. Don't say a fact again in other words, don't make up situations or examples, and don't talk about the list of figures. The word count is the most, not the least: a shorter text is fine as long as every fact is in it with its conditions."
t = json.loads((W / 'targets.json').read_text('utf-8'))['packets']; old = json.loads((W / 'prompts.json').read_text('utf-8')); o = {}
for k in ['T3', 'T4', 'S3', 'S4']:
    v = t[k]; mk = lambda x: brief(v, ['[[REAL1]]', '[[REAL2]]'], words=v['words'], piece=v['piece'], v1=True, kind=True, form=v['form'] + V3 + x)
    o[k + 'A'], o[k + 'B'] = mk(''), mk(NOPAD)
    assert o[k + 'A'] == old[k] and o[k + 'B'].replace(NOPAD, '') == old[k]
(H / 'prompts.json').write_text(json.dumps(o, indent=1, ensure_ascii=False), 'utf-8')
L = ['%s %s' % (k, hashlib.sha256(v.encode()).hexdigest()[:16]) for k, v in o.items()]; (H / 'brief-hashes.txt').write_text('\n'.join(L) + '\n'); print('\n'.join(L))
