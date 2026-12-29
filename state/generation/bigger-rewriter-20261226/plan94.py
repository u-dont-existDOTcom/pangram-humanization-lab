# the editor's repairs of the draft (draft93.py) go into the plan before anything is written: arm hr = arm hb with the notes put right and completed. A question the author hasn't answered changes nothing.   python3 plan94.py
import json, re, sys, concurrent.futures as cf
import prep24 as p
from plan91lay import room
M = json.load(open('mix67.json')); R = json.load(open('draft-questions93.json')); K = sorted(k for k in R if k[0] in 'HK' and len(k) == 3)
P = """Below are the notes an article will be written from, in sections, and the editor's corrections of the draft the notes come from. Work the corrections into the notes: change the note a correction concerns, or add a note where it belongs, or take out what has to go. Everything else stays word for word, in the same order and section. A note stays in telegram style, one matter each, 5 to 35 words, with every figure, name, condition and reason. If a correction concerns something that isn't in the notes, leave it out.

Reply with JSON only: {"sections": [["note", "note", ...], ...]} with exactly %d sections.

SECTIONS
%s

CORRECTIONS
%s"""
def one(k):
    r = M['hb|fresh|' + k]; Z = r['sections']; old = [[r['notes'][i - 1] for i in z['notes']] for z in Z]; X = R[k].get('repairs', [])
    if not X: S = old
    else:
        for _ in range(4):
            S = p.js(P % (len(Z), '\n\n'.join('Section %d\n%s' % (n, '\n'.join('- ' + t for t in L)) for n, L in enumerate(old, 1)), '\n'.join('- “%s” (%s): %s' % (x['quote'], x['kind'], x['say']) for x in X))); S = S.get('sections') if isinstance(S, dict) else S
            if isinstance(S, list) and len(S) == len(Z) and all(len(s) > .7 * len(o) for s, o in zip(S, old)): break
        S = [[re.sub(r'^[-\s]+', '', str(t)) for t in s] for s in S]
    N = []; Q = []
    for z, s in zip(Z, S): Q.append(dict(z, notes=list(range(len(N) + 1, len(N) + 1 + len(s))))); N += s
    e = dict(zip(r['notes'], r.get('extra', [0] * len(r['notes'])))); return k, dict(notes=N, src=['D'] * len(N), extra=[e.get(t, 0) for t in N], sections=Q, cut=r.get('cut'), fixed=['“%s”: %s' % (x['quote'], x['say']) for x in X]), sum(t not in r['notes'] for t in N)
with cf.ThreadPoolExecutor(8) as ex: X = list(ex.map(one, K))
O = {}; H = json.load(open('mix63.json'))
for k, r, n in X:
    if r['cut'] is None: r['cut'] = H['h|fresh|' + k]['cut']
    M['hr|fresh|' + k] = r
    for i, y in enumerate(r['sections'], 1): O['hr|fresh|%s|%d' % (k, i)] = p.head(y['request'], [r['notes'][j - 1] for j in y['notes']], 'many', 'many', 'none', room(r, y))
    print(k, 'corrections', len(r['fixed']), 'notes', len(M['hb|fresh|' + k]['notes']), '->', len(r['notes']), 'new or changed', n, 'words', sum(room(r, y) for y in r['sections']))
json.dump(M, open('mix67.json', 'w'), ensure_ascii=False, indent=1); json.dump(dict(O, _n=8), open('job80/gen94.json', 'w'), ensure_ascii=False); print(len(O), 'prompts')
