#!/usr/bin/env python3
"""Splits the writers' answers into drafts.json, applies the coordinator's fact correction, and builds the two readers' prompts in wave 20's wording.
build_readers.py ANSWERS.json (the writers' answers as copied from the chats)"""
import json, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
O = ['P1', 'P2', 'P3', 'P4', 'P5', 'R1', 'R2']
FIX = {"P2": [(" For an 8 × 5-inch print, for example, the paper can be cut to 5 inches in width and 8 inches in length.", "", "an example of the writer's own; the source doesn't say which way an 8 × 5 sheet is cut")]}
CH = {"RA": "P1 P4 R1", "RB": "P2 P3 P5 R2"}
if __name__ == '__main__':
    a = json.loads(pathlib.Path(sys.argv[1]).read_text('utf-8')); assert sorted(a) == sorted(O)
    w = {k: re.sub(r'^Rédaction\s+', '', re.split(r'\nFACTS\b', a[k])[0].strip()) for k in O}
    lists = {k: re.split(r'\nDernière réponse', re.split(r'\nFACTS\b', a[k])[1])[0].strip() for k in O}
    fixed, why = {}, {}
    for k, l in FIX.items():
        t = w[k]
        for x, y, r in l:
            assert t.count(x) == 1, (k, x); t = t.replace(x, y); why.setdefault(k, []).append({"was": x, "is": y, "why": r})
        fixed[k] = t
    (H / 'drafts.json').write_text(json.dumps({"as_written": w, "fact_lists": lists, "coordinator_fixes_before_reading": fixed, "why": why}, indent=1, ensure_ascii=False), 'utf-8')
    t = json.loads((H / 'targets.json').read_text('utf-8'))['packets']
    r20 = json.loads((H.parent / 'version3-wave20-20261223/reader-prompts.json').read_text('utf-8'))
    head = {3: r20['RA'].split('\n\n=== TEXT')[0], 4: r20['RC'].split('\n\n=== TEXT')[0]}
    o = {c: head[len(ks.split())] + ''.join('\n\n=== TEXT %s ===\nReader: %s\n\n%s' % (k, t[k]['reader'], fixed.get(k, w[k])) for k in ks.split()) for c, ks in CH.items()}
    (H / 'reader-prompts.json').write_text(json.dumps(o, indent=1, ensure_ascii=False), 'utf-8')
    for k in O: print(k, len(fixed.get(k, w[k]).split()), 'words; facts listed', len(set(re.findall(r'F\d\d', lists[k]))), 'of', len(t[k]['facts']))
