# had the writer seen the person's articles in training, and how much of them does it give back?   python3 leak36.py GEN arm arm
import json, re, sys, statistics as st
T = json.load(open('t-gh.json')); text = lambda x: x if isinstance(x, str) else x.get('text') or x.get('t') or x.get('article')
W = lambda s: re.findall(r"[a-z0-9$%']+", s.lower().replace('’', "'")); gr = lambda s, n: (lambda w: {tuple(w[i:i + n]) for i in range(len(w) - n + 1)})(W(s))
ids = sorted(k.split('|')[1] for k in T if k.startswith('person|cc-')); L = [json.loads(l) for l in open('job13/src7.jsonl')]; seen = {x['id'] for x in L}
print('ids in training:', [i for i in ids if i in seen]); P = {i: text(T['person|' + i]) for i in ids}; H = {i: gr(P[i], 8) for i in ids}; worst = {i: 0 for i in ids}
for x in L:
    g = gr(x['text'], 8)
    for i in ids: worst[i] = max(worst[i], len(g & H[i]) / max(1, len(H[i])))
print('largest share of a person\'s article found in one training text:', max(worst.values()))
O = json.load(open('/mnt/hdd/home/joel/claude-train/run32/out/texts/%s.json' % sys.argv[1]))
def share(t, src, n):
    w = W(t); g = gr(src, n); c = [0] * len(w)
    for i in range(len(w) - n + 1):
        if tuple(w[i:i + n]) in g: c[i:i + n] = [1] * n
    run = best = 0
    for z in c: run = run + 1 if z else 0; best = max(best, run)
    return sum(c) / max(1, len(c)), best
for a in sys.argv[2:]:
    R = []
    for i in ids:
        k = '%s|%s' % (a, i)
        if k not in O: continue
        z = [share(x['t'], P[i], 6) for x in O[k]]; R += z; print(a, i, 'words in six-word runs from the person\'s article: mean %.0f%%, most %.0f%%, longest run %d words' % (100 * st.mean(q[0] for q in z), 100 * max(q[0] for q in z), max(q[1] for q in z)))
    print(a, 'mean %.1f%%' % (100 * st.mean(q[0] for q in R)))
