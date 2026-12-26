# do whole texts fail because weak passages add up, or because something gets worse in a whole? The same words read whole and in parts, for number 47 (after the rounds).   -> checks7.json
import hashlib, json, re
J = lambda f: json.load(open(f)); R2 = '/mnt/hdd/home/joel/claude-train/run2/out/many/'; w = lambda s: len(s.split()); S = J('job/tests-pass.json'); W = J('job/tests-nb.json'); C = J('/tmp/checks2.json'); O = {}
P = {}; [P.setdefault(k.split('.')[0], []).append(k) for k in S]
one = {q.split('|')[1].split('#')[0]: v['text'] for q, v in C.items() if q.startswith('m47|')}
exact = [t for t in P if ' '.join('\n\n'.join(S[k] for k in P[t]).split()) == ' '.join(W[t].split())]
for t in exact: O['join|' + t] = '\n\n'.join(one[k].strip() for k in P[t])
M = J(R2 + 'm47.json')
for t in ('N1', 'N3', 'B003', 'B041', 'B020'):
    x = next(x['t'] for x in M[t] if x['ended'] and .8 <= w(x['t']) / w(W[t]) <= 1.3); O['whole|' + t] = x; ps = [p for p in x.split('\n\n') if p.strip()]; n = len(P[t]); parts = [[]]; goal = w(x) / n
    for i, p in enumerate(ps):
        if parts[-1] and len(parts) < n and sum(map(w, parts[-1])) + w(p) / 2 > goal: parts.append([])
        parts[-1].append(p)
    for i, c in enumerate(parts): O['part|%s.%d' % (t, i)] = '\n\n'.join(c)
json.dump({q: dict(text=v, sha256=hashlib.sha256(v.encode()).hexdigest()) for q, v in O.items()}, open('checks7.json', 'w'), ensure_ascii=False, indent=1); print(len(O), 'texts', sum(-(-w(v) // 100) for v in O.values()), 'credits', {q: w(v) for q, v in O.items()})
