# the sections that still read as AI after two tries: the next plain try, and one with more room (27 words for a note instead of 20). Each is read by itself.   python3 room52.py ask | pick CHECKS.json
import json, re, sys, random, hashlib
import prep24 as p
K = json.load(open('mix45.json')); w = lambda t: len(t.split()); IV = {l.split(' ')[0]: [tuple(map(int, z.split('-'))) for z in l.split(' ')[1:]] for l in open('iv101.txt').read().strip().split('\n')}; O = json.load(open('/mnt/hdd/home/joel/claude-train/run45/out/texts/gen45.json')); C = json.load(open('checks101.json')); U = json.load(open('used50.json')); T = []
def body(t, h):
    t = t.strip(); L = t.split('\n')
    if w(L[0]) < 9 and not L[0].rstrip().endswith('.'): t = '\n'.join(L[1:]).strip()
    return (h + '\n\n' if h else '') + t
for k, x in C.items():
    q, tr = k.split(':')[-1].split('#'); pos = 0
    for n, i in enumerate(map(int, tr), 1):
        s = K[q]['sections'][n - 1]; b = body(O['%s|%d' % (q, n)][i]['t'], s['heading'] if n > 1 else ''); a = x['text'].index(b, pos); pos = a + len(b)
        if sum(max(0, min(pos, e) - max(a, z)) for z, e in IV.get(q + '#' + tr, [])) / len(b) > .25: T.append((q, n))
if __name__ == '__main__':
    if sys.argv[1] == 'ask':
        A = {'w%s|%d' % (q, n): p.head(K[q]['sections'][n - 1]['request'], [K[q]['notes'][z - 1] for z in K[q]['sections'][n - 1]['notes']], 'many', 'many', 'none', 27 * len(K[q]['sections'][n - 1]['notes'])) for q, n in T}; json.dump(dict(A, _n=8), open('job45/gen52.json', 'w'), ensure_ascii=False); print(len(A), list(A))
    else:
        W = json.load(open('/mnt/hdd/home/joel/claude-train/run45/out/texts/gen52.json')); g = random.Random(52); N = {}; h = lambda t: hashlib.sha256(t.encode()).hexdigest()
        for q, n in T:
            H = K[q]['sections'][n - 1]['heading'] if n > 1 else ''; k = '%s|%d' % (q, n)
            for a, D, used in (('plain', O[k], U.get(k, [])), ('room', W['w' + k], [])):
                X = [i for i, x in enumerate(D) if x['ended'] and i not in used]; i = g.choice(X); t = body(D[i]['t'], H); N['%s:%s#%d' % (a, k, i)] = dict(text=t, sha256=h(t))
        json.dump(N, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
        for a in ('plain', 'room'): L = [w(x['text']) for k, x in N.items() if k.startswith(a)]; print(a, len(L), sum(L) / len(L), sum(L))
