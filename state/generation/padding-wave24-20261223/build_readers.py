#!/usr/bin/env python3
"""Splits the writers' answers into drafts.json, applies the coordinator's corrections, and builds the two readers' prompts in wave 20's wording.
build_readers.py ANSWERS.json (the writers' answers as copied from the chats)"""
import json, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
O = ['T3A', 'T3B', 'T4A', 'T4B', 'S3A', 'S3B', 'S4A', 'S4B']
LEAK = "a limit from the brief, not something the page says"
FIX = {"T4B": [("more than 25,000 shots, although this figure is not a guarantee.", "more than 25,000 shots.", LEAK)]}
CH = {"RA": "T3A T4B S3A S4B", "RB": "T3B T4A S3B S4A"}
if __name__ == '__main__':
    a = json.loads(pathlib.Path(sys.argv[1]).read_text('utf-8')); assert sorted(a) == sorted(O)
    w, lists = {}, {}
    for k in O:
        t, l = re.split(r'\nFACTS\b', a[k])
        w[k] = re.sub(r'\n{3,}', '\n\n', re.sub(r'^Rédaction\s+', '', t.strip())).strip(); lists[k] = re.split(r'\nDernière réponse', l)[0].strip()
    fixed, why = {}, {}
    for k, l in FIX.items():
        t = w[k]
        for x, y, r in l:
            assert t.count(x) == 1, (k, x); t = t.replace(x, y); why.setdefault(k, []).append({"was": x, "is": y, "why": r})
        fixed[k] = t
    (H / 'drafts.json').write_text(json.dumps({"as_written": w, "fact_lists": lists, "coordinator_fixes_before_reading": fixed, "why": why}, indent=1, ensure_ascii=False), 'utf-8')
    t = json.loads((H.parent / 'technical-products-wave23-20261223/targets.json').read_text('utf-8'))['packets']
    head = json.loads((H.parent / 'version3-wave20-20261223/reader-prompts.json').read_text('utf-8'))['RC'].split('\n\n=== TEXT')[0]
    o = {c: head + ''.join('\n\n=== TEXT %s ===\nReader: %s\n\n%s' % (k, t[k[:2]]['reader'], fixed.get(k, w[k])) for k in ks.split()) for c, ks in CH.items()}
    (H / 'reader-prompts.json').write_text(json.dumps(o, indent=1, ensure_ascii=False), 'utf-8')
    for k in O: print(k, len(fixed.get(k, w[k]).split()), 'words; facts listed', len(set(re.findall(r'F\d\d', lists[k]))), 'of', len(t[k[:2]]['facts']))
