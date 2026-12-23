#!/usr/bin/env python3
"""Splits the writers' answers into drafts.json, applies the coordinator's fact corrections, and builds the readers' prompts in wave 20's wording and layout.
build_readers.py ANSWERS.json (the writers' answers as copied from the chats, by subject)"""
import json, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
O = [k + s for s in 'ab' for k in ['K%d' % i for i in range(1, 11)]]
FIX = {
 "K5b": [("We are sorry that, having raised the matter with the council and then with us, you had to take your complaint to the Ombudsman.", "Having raised the matter with the council and then with us, you had to take your complaint to the Ombudsman.", "the source records no apology, and none was in the facts")],
 "K6b": [("Members recorded as present:", "Members named in these minutes:", "the facts give no attendance list, so the list is only of those named")],
 "K8a": [(" People have been keeping watch on the tides for a very long time.", "", "not in the facts; the station's 150 years follow and say what the source says")]}
CH = {"RA": "K1a K2a K3a", "RB": "K4a K5a K6a", "RC": "K7a K8a K9a K10a", "RD": "K1b K2b K3b", "RE": "K4b K5b K6b", "RF": "K7b K8b K9b K10b"}
if __name__ == '__main__':
    a = json.loads(pathlib.Path(sys.argv[1]).read_text('utf-8')); assert sorted(a) == sorted(O), sorted(a)
    w = {k: re.split(r'\nFACTS\b', a[k])[0].strip() for k in O}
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
    print({c: len(v) for c, v in o.items()}); print(head[4][:400])
