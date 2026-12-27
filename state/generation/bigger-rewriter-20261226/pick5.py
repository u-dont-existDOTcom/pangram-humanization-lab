# like pick4.py, but no copies: only tries that keep at most 35% of their words in six-word runs of the draft; among them the fewest claims different plus places broken. A text without such a try counts as "copied".   python3 pick5.py NAME SRC OUT [MAX]
import hashlib, json, math, statistics as st, sys, collections; from runs import runs
name, src, out = sys.argv[1:4]; mx = float(sys.argv[4]) if len(sys.argv) > 4 else .35; O = json.load(open(name + '.json')); R = json.load(open(name + '-scores.json')); S = json.load(open(src)); C = {}; G = collections.defaultdict(list); no = collections.Counter(); w = lambda s: len(s.split())
for k, L in O.items():
    g = k.split('|')[0]; q = [(sum(R['%s|%s#%d' % (name, k, i)]), i) for i, x in enumerate(L) if '%s|%s#%d' % (name, k, i) in R and x['ended'] and .5 < w(x['t']) / w(S[k]) < 1.7 and runs(x['t'], S[k]) <= mx]
    if not q: no[g] += 1; continue
    i = min(q)[1]; t = L[i]['t'].strip(); C['%s#%d' % (k, i)] = dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()); G[g].append((*R['%s|%s#%d' % (name, k, i)], w(S[k]), w(t), runs(t, S[k])))
json.dump(C, open(out, 'w'), ensure_ascii=False, indent=1); print(len(C), 'texts', sum(math.ceil(w(v['text']) / 100) for v in C.values()), 'credits')
for g, v in G.items(): print(g, len(v), 'copied', no[g], 'claims %.1f broken %.1f words %.0f -> %.0f runs %.2f' % tuple(st.mean(x[j] for x in v) for j in range(5)))
