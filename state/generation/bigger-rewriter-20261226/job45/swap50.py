# only the sections that Pangram marks are written again (the next random try of the same section), the others stay word for word.   python3 swap50.py CHECKS.json INTERVALS.txt OUT_CHECKS.json SEED
# INTERVALS: one line a text, "ARM|ID#TRIES 0-1260 3000-4000"
import json, re, sys, random, hashlib
O = json.load(open('/mnt/hdd/home/joel/claude-train/run45/out/texts/gen45.json')); K = json.load(open('mix45.json')); CH, IV, OUT, SEED = sys.argv[1:5]; C = json.load(open(CH)); g = random.Random(int(SEED)); N = {}; w = lambda t: len(t.split())
try: USED = json.load(open('used50.json'))
except Exception: USED = {}
def twice(t): L = [x.strip().lower() for x in re.split(r'(?<=[.!?])\s+', t) if len(x.split()) > 7]; return len(L) != len(set(L))
def body(q, n, i):
    t = O['%s|%d' % (q, n)][i]['t'].strip(); L = t.split('\n')
    if w(L[0]) < 9 and not L[0].rstrip().endswith('.'): t = '\n'.join(L[1:]).strip()
    return (K[q]['sections'][n - 1]['heading'] + '\n\n' if n > 1 else '') + t
for l in open(IV).read().strip().split('\n'):
    key, *Z = l.split(' '); q, tr = key.split('#'); Z = [tuple(map(int, z.split('-'))) for z in Z]; k = next(x for x in C if x.split(':')[-1] == key); t = C[k]['text']; S = K[q]['sections']; T = [int(c) for c in tr]; pos = 0; P = []; new = []
    for n in range(1, len(S) + 1):
        b = body(q, n, T[n - 1]); a = t.index(b, pos); pos = a + len(b); bad = sum(max(0, min(pos, e) - max(a, s)) for s, e in Z) / len(b); u = USED.setdefault('%s|%d' % (q, n), []); u += [T[n - 1]] if T[n - 1] not in u else []; i = T[n - 1]
        if bad > .25:
            X = [j for j, x in enumerate(O['%s|%d' % (q, n)]) if x['ended'] and j not in u and not twice(x['t'])] or [j for j, x in enumerate(O['%s|%d' % (q, n)]) if x['ended'] and j not in u]
            if X: i = g.choice(X); u.append(i)
        new.append(i); P.append('%s %.0f%%%s' % (S[n - 1]['heading'], 100 * bad, ' -> try %d' % i if i != T[n - 1] else ''))
    print(q, '|', ' | '.join(P))
    if new != T: x = '\n\n'.join(body(q, n, i) for n, i in enumerate(new, 1)); N[k.split('#')[0] + '#' + ''.join(map(str, new))] = dict(text=x, sha256=hashlib.sha256(x.encode()).hexdigest())
json.dump(N, open(OUT, 'w'), ensure_ascii=False, indent=0); json.dump(USED, open('used50.json', 'w')); print(len(N), 'texts', sum(w(x['text']) for x in N.values()), 'words')
