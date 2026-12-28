# one section at a time: the ordered notes are cut into stretches of about 12 to 22 notes, each written by itself with 20 words of room for a note. Long drafts first lose the points every reader knows.
#   python3 sect45.py      ->  mix45.json, job45/gen45.json   (arms l2: long, cut; l1: long, all points; e2: the 18 shorter drafts; r2: whole again, the five that failed)
import json, re, concurrent.futures as cf
import prep24 as p
D = json.load(open('job18/drafts18.json')); A = json.load(open('mix41.json')); B = json.load(open('mix43.json')); G = json.load(open('job32/gen41.json')); req = lambda i: re.search(r'<request>\n(.*?)\n</request>', p.G['s0|' + (i if '|' in i else 'model|' + i)], re.S)[1]; w = lambda t: len(t.split())
CUT = """These are the notes for an article, in order. D notes are the author's own, P notes come from other people. The article was asked for like this: %s

It has too many points for its length; each needs room. Name the %d D notes that the article can best do without: what every reader knows before reading, what another note says too, what only announces or sums up, one more example where there are two. Never a figure, a name, a condition, a warning, a step somebody needs, or a recommendation of the author. If that rule leaves fewer than %d, name fewer.
Reply with JSON only: [{"n": number, "why": "at most eight words"}]

%s"""
SEC = """These are the notes for an article, in order. It will be written in sections, each by itself by somebody who sees only the notes of that section. The article was asked for like this: %s

Divide the notes into %d sections. Each is a run of notes that follow each other, 10 to 24 of them; together they cover all notes without a gap. Cut where the subject turns. You may first move a note into the section where it belongs, if it stands far from its like. Give each section a plain heading of 2 to 6 words, as a person would write it, and a request for that section alone, in one or two sentences, worded the way the request above is, naming what it is about (for the first: that it opens the article; for the others nothing about being a part).
Reply with JSON only: [{"heading": "...", "request": "...", "notes": [numbers in order]}]

%s"""
lab = lambda x: '\n'.join('%d. %s %s' % (n, 'D' if s[0] == 'D' else 'P', t) for n, (t, s) in enumerate(zip(x['notes'], x['src']), 1))
def nums(v):   # 3, "3", "3-9", [3, "5-7"]
    O = []
    for z in v if isinstance(v, list) else [v]:
        m = re.findall(r'\d+', str(z)); O += list(range(int(m[0]), int(m[1]) + 1)) if len(m) == 2 and re.search('[-–]', str(z)) else [int(q) for q in m]
    return O
def balance(L):   # at most two persons' points in a row, three at the beginning
    O = []; run = 0
    for n, s in L:
        run = 0 if s[0] == 'D' else run + 1
        if run <= (3 if not any(z[0] == 'D' for _, z in O) else 2): O.append((n, s))
    return O
def sections(i, x):
    N = len(x['notes']); k = max(2, round(N / 17))
    for _ in range(3):
        S = p.js(SEC % (req(i), k, lab(x))); S = S.get('sections') if isinstance(S, dict) else S; S = [dict(t, notes=nums(t['notes'])) for t in (S if isinstance(S, list) else []) if isinstance(t, dict) and nums(t.get('notes'))]; got = [int(n) for s in S for n in s['notes']]
        if sorted(set(got)) == list(range(1, N + 1)) and len(got) == N: break
        print('again', i, len(S), 'sections', len(got), 'of', N, flush=True)
    miss = [n for n in range(1, N + 1) if n not in got]
    for n in miss: min(S, key=lambda s: min(abs(int(z) - n) for z in s['notes']))['notes'].append(n)
    seen = set(); [s.update(notes=[int(n) for n in s['notes'] if 0 < int(n) <= N and not (int(n) in seen or seen.add(int(n)))]) for s in S]; return S, len(miss)
def one(j):
    a, i = j; cut = []
    if a == 'e2': x = A[i]
    else:
        x = B['g2|' + i]; L = list(zip(x['notes'], x['src'])); d = sum(s[0] == 'D' for s in x['src']); keep = round(1.25 * w(D[i]) / 20 * .55)
        if a == 'l2' and d > keep: cut = p.js(CUT % (req(i), d - keep, d - keep, lab(x))); cut = next((v for v in cut.values() if isinstance(v, list)), []) if isinstance(cut, dict) else cut; C = {int(c['n']) for c in cut}; cut = [dict(note=x['notes'][int(c['n']) - 1], why=c['why']) for c in cut if x['src'][int(c['n']) - 1][0] == 'D']; L = [z for n, z in enumerate(L, 1) if n not in C or z[1][0] != 'D']
        L = balance(L); x = dict(notes=[n for n, _ in L], src=[s for _, s in L])
    S, miss = sections(i, x); return j, dict(notes=x['notes'], src=x['src'], cut=cut, sections=S, moved=miss)
if __name__ == '__main__':
    J = [(a, 'fresh|F%02d' % n) for a in ('l2', 'l1') for n in range(1, 7)] + [('e2', i) for i in A]
    with cf.ThreadPoolExecutor(9) as ex: R = dict(ex.map(one, J))
    O = {}; K = {}
    for (a, i), x in R.items():
        K[a + '|' + i] = x; runs = max(map(len, re.findall('D+', ''.join('D' if z[0] == 'D' else 'P' for z in x['src']))))
        for n, s in enumerate(x['sections'], 1): O['%s|%s|%d' % (a, i, n)] = p.head(s['request'], [x['notes'][q - 1] for q in s['notes']], 'many', 'many', 'none', max(150, 20 * len(s['notes'])))
        print(a, i, 'draft', w(D[i if '|' in i else 'model|' + i]), 'notes', len(x['notes']), 'persons %.0f%%' % (100 * sum(z[0] != 'D' for z in x['src']) / len(x['src'])), 'cut', len(x['cut']), 'run', runs, 'sections', [(s['heading'], len(s['notes'])) for s in x['sections']], 'words', 20 * len(x['notes']), 'put right', x['moved'], flush=True)
    for i in ('cc-1893da80266268', 'cc-9f7e9b65a1be6a', 'cc-b6845469d93f7e', 'fresh|F08', 'fresh|F10'): O['r2|' + i] = G['c2|' + i]
    json.dump(K, open('mix45.json', 'w'), ensure_ascii=False, indent=1); json.dump(dict(O, _n=8), open('job45/gen45.json', 'w'), ensure_ascii=False)
