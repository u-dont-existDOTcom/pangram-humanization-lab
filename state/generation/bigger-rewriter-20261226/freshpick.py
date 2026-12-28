# the best try of each fresh draft by our own detector.   python3 freshpick.py OUT.json [how many]
import json, re, sys, collections, hashlib, statistics as st
H = '/mnt/hdd/home/joel/claude-train/run12/out/texts/'; J = lambda f: json.load(open(H + f)); O = J('fresh12.json'); W = J('w8-fresh12.json'); D = J('drafts-all.json'); w = lambda t: max(1, len(t.split())); C = collections.defaultdict(list); P = {}; n = int(sys.argv[2]) if len(sys.argv) > 2 else 1
for k in sorted(O, key=lambda k: k[::-1]):
    d = k.split('|')[-1]; g = [W['%s#%d' % (k, i)][0] for i in range(len(O[k]))]; print('%-14s liked %3.0f%% median %.1f best %.1f length x%.2f of %d' % (k, 100 * sum(x > -.5 for x in g) / len(g), st.median(g), max(g), st.median(w(x['t']) for x in O[k]) / w(D[d]), w(D[d])))
    for i, x in enumerate(O[k]):
        r = w(x['t']) / w(D[d])
        if x['ended'] and .6 <= r <= 1.7: C[d].append((W['%s#%d' % (k, i)][0] - 2 * max(0, r - 1.4), '%s#%d' % (k, i), x['t'], r))
for d in sorted(C):
    for z in sorted(C[d], reverse=True)[:n]: P['first|' + z[1]] = dict(text=z[2], sha256=hashlib.sha256(z[2].encode()).hexdigest()); print('pick', z[1], 'w8 %.1f x%.2f %d words' % (z[0], z[3], w(z[2])))
print(len(P), sum(w(x['text']) for x in P.values())); json.dump(P, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0)
