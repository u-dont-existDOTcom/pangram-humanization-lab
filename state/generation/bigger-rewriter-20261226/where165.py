# which part of the surroundings gets a place marked: places taken out, put elsewhere, others put in; and two texts with repeats cut.   python3 where165.py checks165.json
import hashlib, json, re, sys
O = json.load(open('orders161.json')); C = json.load(open('checks164.json')); c158 = json.load(open('checks158.json'))
w = lambda t: len(t.split()); par = lambda t: [p for p in re.split(r'\n\s*\n', t) if p.strip()]; J = '\n\n'.join; R = {}
def put(k, t): t = t.strip(); R[k] = dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest())
best = lambda x: json.load(open([o for o in O if o['id'] == x][0]['file']))[[o for o in O if o['id'] == x][0]['key']]['text']
HOST = {'dog': C['ob|fresh|L02#o']['text']}
for k, v in c158.items():
    if 'L09' in k: HOST['transport'] = v['text']
def middle(t, n):   # paragraphs next to the middle of t with about n words
    P = par(t); half = w(t) / 2; s = 0
    for i, p in enumerate(P):
        if s + w(p) > half: break
        s += w(p)
    L = [i]
    while w(J([P[j] for j in L])) < n * .85 and L[-1] + 1 < len(P): L.append(L[-1] + 1)
    return P[:i], [P[j] for j in L], P[L[-1] + 1:]
info = {}
for x in ('H06', 'H09', 'L03'):
    o = [o for o in O if o['id'] == x][-1]; t = best(x); place = t[o['start']:o['end']].strip(); A, B = par(t[:o['start']]), par(t[o['end']:]); n = w(place)
    if x == 'L03': o1 = [o for o in O if o['id'] == x][0]
    put(x + '|without', J(A + B)); put(x + '|two before out', J(A[:-2] + [place] + B))
    if len(B) > 2: put(x + '|two after out', J(A + [place] + B[2:]))
    i = len(A) - 1
    while i > 0 and w(J(A[i:])) < 170: i -= 1
    put(x + '|only what is near', J(A[i:] + [place] + B[:3]))
    for h, ht in HOST.items():
        a, m, b = middle(ht, n); put('%s|in the %s text' % (x, h), J(a + [place] + b))   # in place of its own middle
    a, m, b = middle(HOST['dog'], n); put(x + '|dog passage in its place', J(A + m + B))
    a, m, b = middle(HOST['transport'], n); put(x + '|transport passage in its place', J(A + m + B)); info[x] = (n, w(J(A)), w(J(B)))
def cut(k, *S):
    t = C[k]['text']
    for s, r in S: assert t.count(s) == 1, s; t = t.replace(s, r)
    return re.sub(r'\n{3,}', '\n\n', t)
put('L10|repeats cut', cut('ob|fresh|L10#o', ('If you live far from your parents, it’s a good idea to decide ahead of time who you and your parent both think should have a set of their house keys on hand in case someone has to get in to take care of an emergency. You should also decide ahead of time who among you or your friends or family will go first in an emergency situation.', ''), ('• Is your parent’s home a safe place for them to be?', 'Is your parent’s home a safe place for them to be?')))
put('K10|repeats cut', cut('ob|fresh|K10#o', ("Or you could have a picnic in one of the gardens and make your own sandwiches with bread, cheese and perhaps some tinned sardines from the local supermarket, with some fruit to follow. If you take", "If you take")))
json.dump(R, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0); print(info); [print(w(v['text']), k) for k, v in R.items()]; print(sum(w(v['text']) for v in R.values()), len(R))
