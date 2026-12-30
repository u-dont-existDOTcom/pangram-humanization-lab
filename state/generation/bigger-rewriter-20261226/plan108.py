# 22 of 22 texts are fully Human when the points come from a person's article, about 6 of 10 when they come from an AI draft, with the same writer: it is the points. People's points hang together, the machine's stand in a row.
# arm t: the draft's points as a person would hold them: linked, with reasons, with what people usually do or get wrong, some long and some short. Nothing lost; whatever is added is plain common knowledge, is marked and goes into the log.   python3 plan108.py FROMARM ARM OUT.json DRAFT ...
import json, re, sys, concurrent.futures as cf
import prep24 as p, ccheck as c
src, arm, out = sys.argv[1:4]; D = sys.argv[4:]; M = json.load(open('mix67.json')); G = json.load(open('job100/gen107.json')); O = {}; H = json.load(open('mix63.json'))
ex = lambda k: re.search(r'<notes>\n(.*?)\n</notes>', G['hq|people|%s|1' % k], re.S)[1]; EX = '\n\n'.join('NOTES %d\n%s' % (n, ex(k)) for n, k in enumerate(('cc-b52ee34c1c8ea2', 'fw-5db1ed12afe88d', 'se-f0451ad12c2866'), 1))
T = """These are notes taken from three articles written by people:

%s

See how their points hang together. One leads to the next (so, that's why, but then, in that case). A concern comes back later. Something is said about what readers usually do, think, want or get wrong. The writer lets it be seen what matters to him and what doesn't. Some matters get three lines, others half a line.

The POINTS below come from a draft by a machine: complete, even, one neat piece of information after another, nothing connected. Turn them into notes of the kind above, for this article: %s

- Every figure, name, condition, limit, warning, step and piece of advice in the POINTS stays, with the same degree of certainty. Small ones may share a line.
- You may add what links them: a plain reason, a consequence, what people commonly do or think, a judgement about what matters more. Only what every reader accepts as common knowledge. Never a figure, name, source, study, place, event or experience of the writer.
- Put them in the order in which somebody who knows the matter would explain it, not sorted into categories. Steps that follow each other keep their order.
- Telegram style, key words, about %d lines.

Reply with JSON only: {"notes": [{"t": "the note", "added": false}, {"t": "a line that is new altogether", "added": true}]}

POINTS
%s"""
def one(j):
    d, i = j; r = M['%s|fresh|%s' % (src, d)]; z = r['sections'][i]; N = [r['notes'][q - 1] for q in z['notes']]; fig = lambda L: set(re.findall(r'\d+', ' '.join(L)))
    for _ in range(4):
        L = p.js(T % (EX, z['request'], round(len(N) * 1.25), '\n'.join('- ' + t for t in N))); L = L['notes'] if isinstance(L, dict) else L; S = [str(x['t']) for x in L if isinstance(x, dict) and x.get('t')]
        if len(S) >= .7 * len(N) and fig(N) <= fig(S) and fig(S) <= fig(N) | {'1', '2', '3'}: break
        print('again', d, i, sorted(fig(N) - fig(S)), sorted(fig(S) - fig(N)), flush=True)
    return d, i, z, N, S, [str(x['t']) for x in L if isinstance(x, dict) and x.get('added')]
J = [(d, i) for d in D for i in range(len(M['%s|fresh|%s' % (src, d)]['sections']))]
with cf.ThreadPoolExecutor(8) as e: R = list(e.map(one, J))
un = {}
for d, i, z, N, S, A in R:
    un.setdefault(d, []).append((S, A)); O['%s|fresh|%s|%d' % (arm, d, i + 1)] = p.head(z['request'], S, 'many', 'many', 'none', 36 * len(N) if len(N) * 36 < 1000 else 1000); print(d, i + 1, 'points', len(N), '->', len(S), 'lines, added', len(A), 'words', len(' '.join(N).split()), '->', len(' '.join(S).split()))
for d, L in un.items():
    r = json.loads(json.dumps(M['%s|fresh|%s' % (src, d)])); r['notes'] = [t for S, _ in L for t in S]; r['added'] = [t for _, A in L for t in A]; r['cut'] = r.get('cut') if r.get('cut') is not None else H['h|fresh|' + d]['cut']; r['src'] = ['D'] * len(r['notes']); q = 0
    for z, (S, _) in zip(r['sections'], L): z['notes'] = list(range(q + 1, q + len(S) + 1)); q += len(S)
    M['%s|fresh|%s' % (arm, d)] = r
json.dump(M, open('mix67.json', 'w'), ensure_ascii=False, indent=1); json.dump(dict(O, _n=8), open(out, 'w'), ensure_ascii=False); print(len(O))
