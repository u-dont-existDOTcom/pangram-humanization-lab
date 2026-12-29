# A person's 23 notes hold about seven things to say, each stayed with for three or four notes; the 23 notes of a machine's draft hold 23. Arm d: a third of the matters, each developed; what is left out goes into the log and can be put back.   python3 plan113.py FROMARM ARM OUT.json DRAFT ...
# Joel, 27 Dec 01:30: details "any good editor would have cut"; "pangram hates unnecessary overcompletion".
import json, re, sys, concurrent.futures as cf
import prep24 as p
src, arm, out = sys.argv[1:4]; D = sys.argv[4:] or [a + '%02d' % i for a in 'HK' for i in range(1, 13)]; M = json.load(open('mix67.json')); G = json.load(open('job100/gen107.json')); O = {}; H = json.load(open('mix63.json')); w = lambda t: len(t.split())
ex = lambda k: re.search(r'<notes>\n(.*?)\n</notes>', G['hq|people|%s|1' % k], re.S)[1]; EX = '\n\n'.join('NOTES %d\n%s' % (n, ex(k)) for n, k in enumerate(('cc-b52ee34c1c8ea2', 'fw-5db1ed12afe88d', 'se-d77f275f9a78dd'), 1))
T = """These are notes taken from three articles written by people:

%s

Each writer has few things to say and stays with each of them: the claim, then why, then what follows from it or what people usually do, then a case or an exception. Twenty notes, six or seven matters.

The POINTS below come from a draft by a machine. It has %d separate pieces of information and stays with none of them. Be the editor who makes a person's article out of it: %s

1. Choose the %d matters that are worth staying with: what helps this reader most, what he gets wrong, what the rest depends on. Points of the draft that belong to a chosen matter go into it (a figure, a condition, an example). A warning about health, safety, law or money that belongs to a chosen matter always goes along.
2. Develop each matter in 3 to 4 notes: use the draft's own points first; where they don't suffice, add a plain reason, a consequence, what people commonly do or think, a judgement what matters more. Only what every reader accepts as common knowledge: never a new figure, name, source, study, place, event or an experience of the writer.
3. Order: as somebody would tell it. Telegram style, key words, plain; about %d notes in all.
4. List every point of the draft that isn't in your notes, so that the author can put it back.

Reply with JSON only: {"notes": [{"t": "...", "added": false}, {"t": "a note that isn't from the draft", "added": true}], "left": ["the point, as it stands", "..."]}

POINTS
%s"""
def one(j):
    d, i = j; r = M['%s|fresh|%s' % (src, d)]; z = r['sections'][i]; N = [r['notes'][q - 1] for q in z['notes']]; fig = lambda L: set(re.findall(r'\d+', ' '.join(L))); n = len(N); k = max(3, round(n / 3))
    for _ in range(4):
        x = p.js(T % (EX, n, z['request'], k, round(n * 1.0) if n > 9 else 9, '\n'.join('- ' + t for t in N))); S = [str(q['t']) for q in x['notes'] if isinstance(q, dict) and q.get('t')]
        if .7 * n <= len(S) <= 1.4 * n + 3 and fig(S) <= fig(N) | {'1', '2', '3'}: break
        print('again', d, i, len(S), sorted(fig(S) - fig(N)), flush=True)
    return d, i, z, N, S, [str(q['t']) for q in x['notes'] if isinstance(q, dict) and q.get('added')], [str(q) for q in x.get('left', [])], k
J = [(d, i) for d in D for i in range(len(M['%s|fresh|%s' % (src, d)]['sections']))]
with cf.ThreadPoolExecutor(8) as e: R = list(e.map(one, J))
un = {}
for d, i, z, N, S, A, L, k in R:
    un.setdefault(d, []).append((S, A, L)); O['%s|fresh|%s|%d' % (arm, d, i + 1)] = p.head(z['request'], S, 'many', 'many', 'none', 36 * len(S)); print(d, i + 1, 'points', len(N), '-> matters', k, 'notes', len(S), 'added', len(A), 'left out', len(L))
for d, Q in un.items():
    r = json.loads(json.dumps(M['%s|fresh|%s' % (src, d)])); r['notes'] = [t for S, _, _ in Q for t in S]; r['added'] = [t for _, A, _ in Q for t in A]; r['cut'] = (r.get('cut') if r.get('cut') is not None else H['h|fresh|' + d]['cut']) + [t for _, _, L in Q for t in L]; r['src'] = ['D'] * len(r['notes']); q = 0
    for z, (S, _, _) in zip(r['sections'], Q): z['notes'] = list(range(q + 1, q + len(S) + 1)); q += len(S)
    M['%s|fresh|%s' % (arm, d)] = r
json.dump(M, open('mix67.json', 'w'), ensure_ascii=False, indent=1); json.dump(dict(O, _n=8), open(out, 'w'), ensure_ascii=False); print(len(O), 'left out in all', sum(len(L) for Q in un.values() for _, _, L in Q))
