# the try with the fewest claims different plus places broken (Claude Haiku), one a text; Pangram has no say.   python3 pick4.py NAME SRC OUT
import hashlib, json, math, statistics as st, sys, collections
name, src, out = sys.argv[1:4]; O = json.load(open(name + '.json')); R = json.load(open(name + '-scores.json')); S = json.load(open(src)); C = {}; G = collections.defaultdict(list); w = lambda s: len(s.split())
for k, L in O.items():
    q = [(sum(R['%s|%s#%d' % (name, k, i)]), i) for i, x in enumerate(L) if '%s|%s#%d' % (name, k, i) in R and x['ended'] and .5 < w(x['t']) / w(S[k]) < 1.7]
    if not q: print('none for', k); continue
    i = min(q)[1]; t = L[i]['t'].strip(); C['%s#%d' % (k, i)] = dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()); G[k.split('|')[0]].append((*R['%s|%s#%d' % (name, k, i)], w(S[k]), w(t)))
json.dump(C, open(out, 'w'), ensure_ascii=False, indent=1); print(len(C), 'texts', sum(math.ceil(w(v['text']) / 100) for v in C.values()), 'credits')
for g, v in G.items(): print(g, len(v), 'claims %.1f broken %.1f words %.0f -> %.0f' % tuple(st.mean(x[j] for x in v) for j in range(4)))
