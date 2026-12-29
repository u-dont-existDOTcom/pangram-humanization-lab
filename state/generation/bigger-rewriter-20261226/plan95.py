# short parts: Pangram's readings of 36 first writings show 9% AI in the first 150 words of a section and 24% after 750, so the writer drifts while he goes on from his own text. Arm hs = arm hr in parts of 6 to 10 notes, each written alone.   python3 plan95.py
import json, re, sys, concurrent.futures as cf
import prep24 as p, sect45 as s
from plan91lay import room
M = json.load(open('mix67.json')); K = sorted(k.split('|')[2] for k in M if k.startswith('hr|')); F = json.load(open('fresh60.json'))
SEC = """These are the notes for an article, in order. It will be written in parts, each by itself by somebody who sees only the notes of that part. The article was asked for like this: %s

Divide the notes into %d parts. Each is a run of notes that follow each other, 5 to 11 of them; together they cover all notes without a gap. Cut where the subject turns. Give each part a plain heading of 2 to 6 words, as a person would write it, and a request for that part alone, in one or two sentences, worded the way the request above is, naming what it is about (for the first: that it opens the article; for the others nothing about being a part, and no introduction wanted).
Reply with JSON only: [{"heading": "...", "request": "...", "notes": [numbers in order]}]

%s"""
def one(k):
    r = M['hr|fresh|' + k]; N = len(r['notes']); n = max(2, round(N / 8)); q = F[k]['request']
    for _ in range(4):
        S = p.js(SEC % (q, n, p.num(r['notes']))); S = S.get('parts') or S.get('sections') if isinstance(S, dict) else S; S = [dict(heading=t['heading'], request=t['request'], notes=s.nums(t['notes'])) for t in S if isinstance(t, dict)]
        if [i for z in S for i in z['notes']] == list(range(1, N + 1)): return k, dict(r, sections=S)
    got = 0   # by force
    for z in S: z['notes'] = [i for i in range(got + 1, max([got + 1] + [i for i in z['notes'] if i <= N]) + 1)]; got = z['notes'][-1]
    S[-1]['notes'] += list(range(got + 1, N + 1)); return k, dict(r, sections=S)
with cf.ThreadPoolExecutor(8) as ex: X = list(ex.map(one, K))
O = {}
for k, r in X:
    M['hs|fresh|' + k] = r
    for i, y in enumerate(r['sections'], 1): O['hs|fresh|%s|%d' % (k, i)] = p.head(y['request'], [r['notes'][j - 1] for j in y['notes']], 'many', 'many', 'none', room(r, y))
    print(k, 'notes', len(r['notes']), 'parts', [len(y['notes']) for y in r['sections']], 'words', sum(room(r, y) for y in r['sections']), [y['heading'] for y in r['sections']][:4])
json.dump(M, open('mix67.json', 'w'), ensure_ascii=False, indent=1); json.dump(dict(O, _n=8), open('job80/gen95.json', 'w'), ensure_ascii=False); json.dump(dict(O, _n=8, _top_p=1.0), open('job80/gen96.json', 'w'), ensure_ascii=False); print(len(O), 'prompts')
