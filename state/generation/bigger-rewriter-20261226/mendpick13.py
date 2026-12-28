# of the second way of repairing: per text and kind (c wrong+invented, d missing points too) the try our detector likes best among the thorough ones.   python3 mendpick13.py OUT.json
import json, sys, collections, hashlib, statistics as st, difflib
H = '/mnt/hdd/home/joel/claude-train/run12/out/texts/'; J = lambda f: json.load(open(f)); M = J(H + 'mend13.json'); W = J(H + 'w8-mend13.json'); I = J('job12/mend-in13.json'); w = lambda t: len(t.split()); G = collections.defaultdict(list); P = {}
same = lambda a, b: 100 * sum(m.size for m in difflib.SequenceMatcher(None, a.split(), b.split(), autojunk=False).get_matching_blocks()) / max(1, w(a))
for k, x in M.items(): v, r = k.split('|', 1); r, i = r.rsplit('~', 1); G[(r, v[-1])].append((len(x['log']), W[k][0], x))
for v in 'cd':
    X = [(len(x['log']), same(I[r]['text'], x['text']), w(x['text']) / w(I[r]['text'])) for (r, q), c in G.items() if q == v for _, _, x in c[:2]]; print(v, 'changes %.1f, words kept %.0f%%, length x%.2f' % tuple(st.mean(z[i] for z in X) for i in range(3)))
for r in I:
    for v in 'cd':
        c = G.get((r, v)) or []; c = [z for z in c if z[0] >= .7 * max(y[0] for y in c)]
        if not c: print('none', r, v); continue
        z = max(c, key=lambda z: z[1]); P['mend%s|%s' % (v, r)] = dict(text=z[2]['text'], sha256=hashlib.sha256(z[2]['text'].encode()).hexdigest(), log=z[2]['log']); print('%-44s %s changes %2d w8 %.1f kept %.0f%% words %d -> %d (listed: %d wrong or invented)' % (r, v, z[0], z[1], same(I[r]['text'], z[2]['text']), w(I[r]['text']), w(z[2]['text']), len(I[r]['lists'].get('wrong') or []) + len(I[r]['lists'].get('facts added') or [])))
print(len(P), sum(w(x['text']) for x in P.values())); json.dump(P, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0)
