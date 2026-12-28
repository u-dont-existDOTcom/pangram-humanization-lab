# The placed points: makes the three ChatGPT messages from job24/mix24.json, and checks and joins the answers.   python3 prep27.py messages | join
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); X = json.load(open(H + '/../job24/mix24.json')); S = sorted(X)
P = """This is an isolated test prompt. Do not load saved instructions, memory or repositories. Do not search the web.

Below are notes for four separate articles. In each, the A points are the article's own notes, in order. The B points were taken from another person's article on the same subject. Somebody will write each article from your ordered list, so it has to run as one line of thought.

For each article:
1. Keep every A point exactly once. None may be left out, merged or changed. You may move an A point next to what it belongs with, but keep steps in their working order.
2. Choose the B points worth having: those that explain, sharpen or give a concrete case for a particular A point. Take at most half of the B points, fewer if fewer really fit. Leave out a B point that repeats an A point, contradicts one, or only stands beside it.
3. Put each chosen B point directly beside the A point it serves, and give its link: 3 to 12 words saying how it hangs together with that point (because, for instance, except when, which is why). The link adds no new fact.
4. Divide the list into groups of 2 to 7 points that belong to one thought.

Reply with one JSON object only, no other text. Its keys are the four article ids; each value is a list of groups, each group a list of entries. An entry is "A7" for an A point, or {"b": "B3", "serves": "A7", "link": "because ..."} for a B point.
"""
def messages():
    O = {}
    for k in range(3):
        t = P
        for i in S[k * 4:k * 4 + 4]: t += '\n=== ARTICLE %s\nA\n%s\nB\n%s\n' % (i, '\n'.join('A%d. %s' % (n, a) for n, a in enumerate(X[i]['A'], 1)), '\n'.join('B%d. %s' % (n, u[0]) for n, u in enumerate(X[i]['use'], 1)))
        O['M%d' % (k + 1)] = t
    json.dump(O, open(H + '/messages.json', 'w'), ensure_ascii=False, indent=1); print({k: len(v) for k, v in O.items()})
def join():
    R, bad = {}, []
    for k in (1, 2, 3): R.update(json.load(open(H + '/answers/M%d.json' % k)))
    if os.path.exists(H + '/answers/M2-fix.json'): R.update(json.load(open(H + '/answers/M2-fix.json')))   # the one correction, from the same chat
    out = {}
    for i in S:
        A, B = X[i]['A'], [u[0] for u in X[i]['use']]; seen, used, G = [], [], []
        for g in R.get(i, []):
            L = []
            for e in g:
                if isinstance(e, str): n = int(e[1:]); seen.append(n); L.append(dict(id=e, point=A[n - 1]))
                else: n = int(e['b'][1:]); used.append(n); L.append(dict(id=e['b'], point=B[n - 1], serves=e['serves'], link=e['link'])); 0 < len(e['link'].split()) <= 12 or bad.append((i, e['b'], 'link length')); e['serves'] in [q if isinstance(q, str) else '' for q in g] or bad.append((i, e['b'], 'served point is in another group'))
            G.append(L)
        if sorted(seen) != list(range(1, len(A) + 1)): bad.append((i, 'A points missing or doubled', sorted(set(range(1, len(A) + 1)) ^ set(seen)), len(seen)))
        if len(set(used)) != len(used) or len(used) > len(B) / 2: bad.append((i, 'B points', len(used), 'of', len(B)))
        out[i] = G; print(i, 'A', len(seen), 'of', len(A), '| B', len(used), 'of', len(B), '| groups', len(G), '| A order kept' if seen == sorted(seen) else '| A order changed')
    json.dump(out, open(H + '/placed27.json', 'w'), ensure_ascii=False, indent=1); print('PROBLEMS', bad)
{'messages': messages, 'join': join}[sys.argv[1]]()
