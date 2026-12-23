#!/usr/bin/env python3
"""Splits the writers' answers into drafts.json, applies the coordinator's corrections, and builds the two readers' prompts in wave 20's wording.
build_readers.py ANSWERS.json (the writers' answers as copied from the chats)"""
import json, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
O = ['T1', 'T2', 'T3', 'T4', 'S1', 'S2', 'S3', 'S4']
LEAK = "a limit from the brief, not something the page says"
FIX = {"T4": [("more than 25,000 shots; this is not a guarantee.", "more than 25,000 shots.", LEAK), ("more than 25,000 shots (not a guarantee)", "more than 25,000 shots", LEAK)],
       "S2": [("The spatula has a curved end, which comes into use when you want to scoop up the food rather than stir it.", "The spatula has a curved end.", "a use of the writer's own; the page doesn't say what the curve is for")]}
CH = {"RA": "T1 T4 S1 S3", "RB": "T2 T3 S2 S4"}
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
    t = json.loads((H / 'targets.json').read_text('utf-8'))['packets']
    head = json.loads((H.parent / 'version3-wave20-20261223/reader-prompts.json').read_text('utf-8'))['RC'].split('\n\n=== TEXT')[0]
    o = {c: head + ''.join('\n\n=== TEXT %s ===\nReader: %s\n\n%s' % (k, t[k]['reader'], fixed.get(k, w[k])) for k in ks.split()) for c, ks in CH.items()}
    (H / 'reader-prompts.json').write_text(json.dumps(o, indent=1, ensure_ascii=False), 'utf-8')
    for k in O: print(k, len(fixed.get(k, w[k]).split()), 'words; facts listed', len(set(re.findall(r'F\d\d', lists[k]))), 'of', len(t[k]['facts']))
