# Joel, 21:25: human paragraphs strung together can flip to 0% when they don't connect well. (a) N4 with only its joins mended; (b) texts that read 100% Human whole, their paragraphs shuffled so that nothing connects.   -> checks14.json
import hashlib, json, random
J = lambda f: json.load(open(f)); w = lambda s: len(s.split()); A = J('checks8.json'); G = J('checks12.json'); H = J('checks10.json'); O = {}
def mend(t):
    for a, b in (("\n\nFirst off, an hour long meeting", "\n\nAn hour long meeting"), ("\n\nSecondly, a LOT of meetings", "\n\nAnd a LOT of meetings"), ("\n\nFirst off... sure, there's things you could do legitimately.", "\n\nSure, there's things meetings can do legitimately.")):
        if a in t: t = t.replace(a, b)
    return t
for k in ('ABCD', 'AB'): s = A['run|N4|' + k]['text']; m = mend(s); assert m != s; O['mended|N4|' + k] = m
for n, D in (('personscontent|G1', G), ('personscontent|G3', G), ('personscontent|G4', G), ('humanplan|H5', H)):
    ps = [p for p in D[n]['text'].split('\n\n') if p.strip()]; q = ps[:]; r = random.Random(n)
    for _ in range(200):
        r.shuffle(q)
        if not any(q[i:i + 2] == [ps[j], ps[j + 1]] for i in range(len(q) - 1) for j in range(len(ps) - 1)): break   # no two neighbours stay neighbours
    O['shuffled|' + n.split('|')[1]] = '\n\n'.join(q); print(n, len(ps), 'paragraphs')
json.dump({q: dict(text=v, sha256=hashlib.sha256(v.encode()).hexdigest()) for q, v in O.items()}, open('checks14.json', 'w'), ensure_ascii=False, indent=1); print(sum(-(-w(v) // 100) for v in O.values()), 'credits', {q: w(v) for q, v in O.items()})
