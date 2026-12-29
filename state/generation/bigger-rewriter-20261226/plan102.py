# five drafts of tips that fail with every writer: what would carry them?   python3 plan102.py      -> job100/gen102.json (likelier words), gen103.json (all words)
#  b2: the same plan once more (chance) | r60: 60 words a point instead of 36 | u: uneven, as people write: the six or so points that matter get room, the rest goes along in groups of three to five, nothing is lost, same length | v: a light voice ("I would ...") | w: all words
import json, re, concurrent.futures as cf
import prep24 as p
M = json.load(open('mix67.json')); D = ['H06', 'H07', 'H09', 'H10', 'K10']; O = {}; W = {}
U = """Below are the notes for one article (or one section of it), in order. They all have the same weight, which no person who knows the subject would give them. Rearrange them as an experienced practitioner would tell it to a friend:
- choose the %d points that make the biggest difference or that readers get wrong; each stays a note of its own, with its reason, condition and figures
- put all others together in groups of three to five that belong together, each group in one note, in the fewest key words, with every figure, name, condition and warning kept
- order: what matters most first, what belongs together next to each other; steps that follow each other keep their order
Nothing gets lost, nothing is added. Telegram style.
Reply with JSON only: {"notes": ["...", "..."]}

%s"""
def one(j):
    k, i = j; r = M[k]; z = r['sections'][i]; N = [r['notes'][q - 1] for q in z['notes']]; n = len(N); big = max(3, round(n / 3.5))
    for _ in range(3):
        L = p.js(U % (big, '\n'.join('- ' + t for t in N))); L = L['notes'] if isinstance(L, dict) else L; fig = lambda T: set(re.findall(r'\d+', ' '.join(T)))
        if isinstance(L, list) and len(L) >= big and fig(N) <= fig(map(str, L)): break
    return k, i, z, N, [str(t) for t in L]
J = [('hb|fresh|' + d, i) for d in D for i in range(len(M['hb|fresh|' + d]['sections']))]
with cf.ThreadPoolExecutor(8) as ex: R = list(ex.map(one, J))
for a in ('b2', 'r60', 'u', 'v', 'w'):
    for d in D: M['%s|fresh|%s' % (a, d)] = json.loads(json.dumps(M['hb|fresh|' + d]))
un = {}
for k, i, z, N, L in R:
    d = k.split('|')[2]; n = len(N); q = lambda a: '%s|fresh|%s|%d' % (a, d, i + 1); un.setdefault(d, []).append(L)
    O[q('b2')] = p.head(z['request'], N, 'many', 'many', 'none', 36 * n); O[q('r60')] = p.head(z['request'], N, 'many', 'many', 'none', 60 * n); O[q('u')] = p.head(z['request'], L, 'many', 'many', 'none', 36 * n); O[q('v')] = p.head(z['request'], N, 'many', 'many', 'light', 36 * n); W[q('w')] = p.head(z['request'], N, 'many', 'many', 'none', 36 * n)
    print(d, i + 1, 'notes', n, '->', len(L), '|', L[0][:160], '|', L[-1][:200])
for d, S in un.items():
    r = M['u|fresh|' + d]; r['notes'] = [t for L in S for t in L]; c = 0
    for z, L in zip(r['sections'], S): z['notes'] = list(range(c + 1, c + len(L) + 1)); c += len(L)
json.dump(M, open('mix67.json', 'w'), ensure_ascii=False, indent=1); json.dump(dict(O, _n=8), open('job100/gen102.json', 'w'), ensure_ascii=False); json.dump(dict(W, _n=8, _top_p=1.0), open('job100/gen103.json', 'w'), ensure_ascii=False); print(len(O), len(W))
