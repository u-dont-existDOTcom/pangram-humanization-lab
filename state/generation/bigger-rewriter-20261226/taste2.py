# does the model see it once it has Joel's own before/after pairs in front of it?   python3 taste2.py PAIRS.json TEACH.json K OUT.json
import json, random, re, sys, collections, concurrent.futures as cf
import ccheck as cc
P, T, K, OUT = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), int(sys.argv[3]), sys.argv[4]; M = ['codex:gpt-6.2-sol', 'claude-opus-5-5', 'claude-sonnet-5-6']
H = """One editor decides what goes out here. He is hard to please, and what most people call well written he often turns down. First %d passages he turned down, each with the version he wrote in its place. Work out what he wants from a text.

%s

Now two versions of another passage, in random order. One of them is what he turned down, the other is what he wrote in its place. Which one did HE write?
Reply with JSON only: {"why": "one sentence", "his": 1 or 2}

VERSION 1
%s

VERSION 2
%s"""
def one(j):
    for _ in range(3):
        try: return j[:3], json.loads(re.search(r'\{.*\}', cc.ask(j[1], j[3]), re.S)[0], strict=False)
        except Exception: pass
    return j[:3], None
J = []; R = random.Random(7); ids = sorted(T)
for n, (b, h) in P.items():
    for m in M:
        for side in (1, 2):
            S = R.sample([i for i in ids if i != n], K); ex = '\n\n'.join('--- %d\nTURNED DOWN:\n%s\n\nHIS:\n%s' % (i, T[s][0], T[s][1]) for i, s in enumerate(S, 1))
            J.append((n, m, side, H % (K, ex, *((h, b) if side == 1 else (b, h)))))
R.shuffle(J)
with cf.ThreadPoolExecutor(12) as ex: A = list(ex.map(one, J))
json.dump([[*k, v] for k, v in A], open(OUT, 'w'), ensure_ascii=False, indent=0); G = collections.defaultdict(list)
for (n, m, s), v in A:
    if v: G[m].append(str(v.get('his')) == str(s)); G['same text ' + n if len(P) < 9 else 'all'].append(str(v.get('his')) == str(s))
print('examples', K); [print(k, '| finds his %d of %d' % (sum(v), len(v))) for k, v in sorted(G.items())]
