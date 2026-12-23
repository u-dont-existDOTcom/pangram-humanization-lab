#!/usr/bin/env python3
"""Builds wave 20's briefs from targets.json with scripts/wave_brief.py, version 3's options.
[[REAL1]] and [[REAL2]] stand for the two real pieces. They are filled in the browser tab, because most are under copyright."""
import hashlib, json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[2] / 'scripts'))
from wave_brief import brief
V3 = " End when the last fact is told. Give each fact a sentence with room for its condition. Don't pack two or three facts into one sentence to save words; if the facts need more words than this, use them. Don't write about what isn't known."
if __name__ == '__main__':
    t = json.loads((H / 'targets.json').read_text('utf-8'))['packets']
    o = {k: brief(v, ['[[REAL1]]', '[[REAL2]]'], words=v['words'], piece=v['piece'], v1=True, kind=True, form=v['form'] + V3) for k, v in t.items()}
    (H / 'prompts.json').write_text(json.dumps(o, indent=1, ensure_ascii=False), 'utf-8')
    for k, v in o.items(): print(k, len(t[k]['facts']), t[k]['words'], len(v), hashlib.sha256(v.encode()).hexdigest()[:16])
