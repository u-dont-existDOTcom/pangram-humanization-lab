# arm uu: every plan made uneven, as people write: the points that matter get room of their own, the others go along in groups; nothing is lost. On five drafts that always failed: 4 of 5 fully Human, 0 of 5 with the even plan.   python3 plan104.py FROMARM OUT.json
import json, re, concurrent.futures as cf
import prep24 as p
M = json.load(open('mix67.json')); import sys; src, out = sys.argv[1:3]; D = [a + '%02d' % i for a in 'HK' for i in range(1, 13)]; O = {}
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
J = [(src + '|fresh|' + d, i) for d in D for i in range(len(M[src + '|fresh|' + d]['sections']))]
with cf.ThreadPoolExecutor(8) as ex: R = list(ex.map(one, J))
H = json.load(open('mix63.json')); un = {}
for k, i, z, N, L in R:
    d = k.split('|')[2]; un.setdefault(d, []).append(L); O['uu|fresh|%s|%d' % (d, i + 1)] = p.head(z['request'], L, 'many', 'many', 'none', 36 * len(N)); print(d, i + 1, 'notes', len(N), '->', len(L), 'words of notes', len(' '.join(N).split()), '->', len(' '.join(L).split()))
for d, S in un.items():
    r = M['uu|fresh|' + d] = json.loads(json.dumps(M[src + '|fresh|' + d])); r['notes'] = [t for L in S for t in L]; r['cut'] = r.get('cut') if r.get('cut') is not None else H['h|fresh|' + d]['cut']; r['src'] = ['D'] * len(r['notes']); c = 0
    for z, L in zip(r['sections'], S): z['notes'] = list(range(c + 1, c + len(L) + 1)); c += len(L)
json.dump(M, open('mix67.json', 'w'), ensure_ascii=False, indent=1); json.dump(dict(O, _n=8), open(out, 'w'), ensure_ascii=False); print(len(O))
