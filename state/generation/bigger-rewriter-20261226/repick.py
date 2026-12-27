# the same pick, but no try that copies a fifth or more of its six-word runs from the source
import hashlib, json, re, sys
name, src, out = sys.argv[1:4]; S = json.load(open(src)); O = json.load(open(name + '.json')); R = json.load(open(name + '-scores.json')); B = {}
def g(t, n=6): z = re.findall(r"\w+", t.lower()); return [tuple(z[i:i + n]) for i in range(len(z) - n + 1)]
for q, r in R.items():
    k, i = q.split('|', 1)[1].rsplit('#', 1); t = O[k][int(i)]['t']; A = set(g(S[k])); b = g(t); c = sum(x in A for x in b) / max(1, len(b))
    if c < .2 and (k not in B or sum(r) < sum(B[k][1])): B[k] = (q, r, round(c, 2), t)
json.dump({q: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()) for q, r, c, t in B.values()}, open(out, 'w'), ensure_ascii=False, indent=1)
print(name, len(B), 'picked: claims %.1f broken %.1f copied %.2f' % tuple(sum(z) / len(B) for z in zip(*[(b[1][0], b[1][1], b[2]) for b in B.values()])))
