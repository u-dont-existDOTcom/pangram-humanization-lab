# joins: a marked middle is replaced by what the writer wrote when it went on from there; a marked beginning by the beginning of another try. Writes candidates for the detector.   python3 swap12.py -> swap.json
import json, re
H = '/mnt/hdd/home/joel/claude-train/run12/out/texts/'; R = '../repo/state/generation/bigger-rewriter-20261226/'; J = lambda f: json.load(open(f)); L = J(R + 'checks63.json'); L.update(J(R + 'checks65.json')); L.update(J(R + 'checks58.json')); w = lambda t: len(t.split()); O = {}
def paras(t, lo, hi):   # whole paragraphs from the start of t, at least lo words
    for m in re.finditer(r'\n+|$', t):
        n = w(t[:m.start()])
        if n >= lo: return t[:m.start()].rstrip() if n <= hi else None
# F04: middle
k = [k for k in L if 'F04#27#41' in k][0]; t = L[k]['text']; i = t.index('Reduced emissions'); j = t.index('While the lifecycle emissions'); D = J(H + 'qd.json'); q = [x for x in D if x.startswith('mid|')][0]
for n, x in enumerate(D[q]):
    m = paras(x['t'][len(t[:i].rstrip()):].lstrip(), 70, 230)
    if m: O['mid|F04~%d' % n] = t[:i].rstrip() + '\n\n' + m + '\n\n' + t[j:]
# F12, F05: beginning from another try, body from where it reads Human
def body(k, a, b=None):
    t = L[k]['text']; s = min(m.end() for m in re.finditer(r'\n+', t) if m.end() >= a - 40); return t[s:b]
F = J(H + 'fresh12.json'); C = J(H + 'qc.json')
for d, key, a, b in (('F12', 'F12#8#95', 1061, None), ('F05', 'F05#25', 2011, 7467)):
    k = [k for k in L if k.endswith(key)][0]; B = body(k, a, b); own = L[k]['text'][:200]
    if b: B = B[:max(m.start() for m in re.finditer(r'\n+', B))].rstrip()
    seen = set()
    for f, v in list(F.items()) + list(C.items()):
        if d not in f: continue
        for n, x in enumerate(v):
            o = paras(x['t'], 90, 220)
            if not o or o[:80] in seen or o[:120] == own[:120]: continue
            seen.add(o[:80]); O['begin|%s~%s#%d' % (d, f, n)] = o + '\n\n' + B
    print(d, len(seen), 'beginnings; body', w(B), 'words, starts:', B[:200].replace('\n', ' / '))
json.dump(O, open('swap.json', 'w'), ensure_ascii=False); print(len(O))
