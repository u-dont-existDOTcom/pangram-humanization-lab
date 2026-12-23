#!/usr/bin/env python3
"""Splits the writers' answers into drafts.json, applies the coordinator's corrections, and builds the four readers' prompts in wave 20's wording (three texts instead of four).
build_readers.py ANSWERS.json (the writers' answers as copied from the chats)"""
import json, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
O = [p + a + n for p in ('T3', 'T4', 'S4') for a in 'BC' for n in '12']
LEAK = "a limit from the brief, not something the page says"
FIX = {"T4B1": [("more than 25,000 shots, although this figure is not a guarantee.", "more than 25,000 shots.", LEAK)],
       "T4B2": [("more than 25,000 shots, although this figure is not a guarantee.", "more than 25,000 shots.", LEAK)],
       "S4B2": [("100% recycled polyester, with a water-repellent finish.", "100% recycled polyester, which is water-repellent.", "the page says the material is water-repellent, not that it has a finish")]}
CH = {"RA": "T3B1 T4C1 S4B1", "RB": "T3C1 T4B1 S4C1", "RC": "T3B2 T4C2 S4B2", "RD": "T3C2 T4B2 S4C2"}
if __name__ == '__main__':
    a = json.loads(pathlib.Path(sys.argv[1]).read_text('utf-8')); assert sorted(a) == sorted(O)
    w, lists = {}, {}
    for k in O:
        t, l = re.split(r'\nFACTS\b', a[k])
        w[k] = re.sub(r'\n{3,}', '\n\n', re.sub(r'^Rédaction\s+', '', t.strip())).strip(); lists[k] = re.split(r'\n(?:Make the catalogue copy more polished|ChatGPT peut faire)', l)[0].strip()
    fixed, why = {}, {}
    for k, l in FIX.items():
        t = w[k]
        for x, y, r in l:
            assert t.count(x) == 1, (k, x); t = t.replace(x, y); why.setdefault(k, []).append({"was": x, "is": y, "why": r})
        fixed[k] = t
    (H / 'drafts.json').write_text(json.dumps({"as_written": w, "fact_lists": lists, "coordinator_fixes_before_reading": fixed, "why": why}, indent=1, ensure_ascii=False), 'utf-8')
    t = json.loads((H.parent / 'technical-products-wave23-20261223/targets.json').read_text('utf-8'))['packets']
    head = json.loads((H.parent / 'version3-wave20-20261223/reader-prompts.json').read_text('utf-8'))['RC'].split('\n\n=== TEXT')[0]
    assert head.count('Below are four texts') == 1; head = head.replace('Below are four texts', 'Below are three texts')
    o = {c: head + ''.join('\n\n=== TEXT %s ===\nReader: %s\n\n%s' % (k, t[k[:2]]['reader'], fixed.get(k, w[k])) for k in ks.split()) for c, ks in CH.items()}
    (H / 'reader-prompts.json').write_text(json.dumps(o, indent=1, ensure_ascii=False), 'utf-8')
    for k in O: print(k, len(fixed.get(k, w[k]).split()), 'words; facts listed', len(set(re.findall(r'F\d\d', lists[k]))), 'of', len(t[k[:2]]['facts']))
