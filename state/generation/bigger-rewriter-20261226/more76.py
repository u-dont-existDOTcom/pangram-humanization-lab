# how often does a text of the bigger writer pass, and what goes with it? Three more tries a fresh draft, taken by the editor's rating only, without our old detector; and one a draft for the old drafts, at random.   python3 more76.py
import json, re, random, hashlib, collections, statistics as st
H = '/mnt/hdd/home/joel/claude-train/'; R = '../repo/state/generation/bigger-rewriter-20261226/'; J = lambda f: json.load(open(f)); w = lambda t: max(1, len(t.split())); sha = lambda t: hashlib.sha256(t.encode()).hexdigest(); O = J(H + 'run13/out/texts/n16.json'); A = J('rate13.json'); D = J(H + 'run12/out/texts/drafts-all.json'); g = random.Random(76)
done = {v['sha256'] for n in (74, 75) for v in J(R + 'checks%d.json' % n).values()}; score = lambda z: z['clear'] - z['senseless'] * .7 - 2 * z['unsafe'] - .7 * z['wrong'] - .5 * z['invented'] - .4 * z['own'] - .15 * z['missing']; P = {}
C = collections.defaultdict(list)
for k, z in A.items():
    if not k.startswith('n16:') or k[4:6] == 's2': continue
    q, i = k[4:].rsplit('#', 1); x = O[q][int(i)]; d = q.split('|')[-1]
    if x['ended'] and .55 <= w(x['t']) / w(D[d]) <= 1.7 and sha(x['t']) not in done: C[d].append((score(z), k, x['t'], z['clear']))
for d in sorted(C):
    s, k, t, c = max(C[d]); P['second|' + k] = dict(text=t, sha256=sha(t)); print(d, k, 'clear', c, 'score %.1f' % s, w(t), 'words')
S = J('t-n14b.json')
for k in sorted(O):
    if k.startswith('s0|') and '|fresh|' not in k:
        d = k.split('|', 1)[1]; L = [i for i, x in enumerate(O[k]) if x['ended'] and .6 <= w(x['t']) / w(S['ms|' + d]) <= 1.6]; i = g.choice(L); t = O[k][i]['t']; P['old|n16:%s#%d' % (k, i)] = dict(text=t, sha256=sha(t)); print(k, i, w(t), 'words')
json.dump(P, open(R + 'checks76.json', 'w'), ensure_ascii=False, indent=0); print(len(P), sum(w(x['text']) for x in P.values()))
