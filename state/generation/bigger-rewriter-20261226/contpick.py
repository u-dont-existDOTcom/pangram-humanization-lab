# best continuations of Human beginnings, and best tries from the notes without rows.   python3 contpick.py cont|un OUT.json [how many a beginning/draft] [drafts,comma]
import json, re, sys, collections, hashlib, statistics as st
H = '/mnt/hdd/home/joel/claude-train/run11/out/texts/'; J = lambda f: json.load(open(f)); w = lambda t: max(1, len(t.split())); S = J('t-n14b.json'); three = re.compile(r"[\w’'()-]+(?: [\w’'()-]+){0,6}, [\w’'()-]+(?: [\w’'()-]+){0,6},? (?:and|or) [\w’'-]+")
kind, out = sys.argv[1:3]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 1; only = sys.argv[4].split(',') if len(sys.argv) > 4 else None; P = {}; f = 'cont14' if kind == 'cont' else 'un12'; O = J(H + f + '.json'); W = J(H + 'w8-%s.json' % f); I = J('cont-in.json') if kind == 'cont' else {}
C = collections.defaultdict(list)
for k, v in O.items():
    d = '|'.join(k.split('~')[0].split('|')[-2:]); src = S['ms|' + d]; g = [W['%s#%d' % (k, i)][0] for i in range(len(v)) if '%s#%d' % (k, i) in W]; li = [len(three.findall(x['t'])) / w(x['t']) * 100 for x in v]
    print('%-46s liked %2.0f%% (median %.1f, best %.1f) lists %.2f length x%.2f%s' % (k, 100 * sum(x > -.5 for x in g) / len(g), st.median(g), max(g), st.mean(li), st.median(w(x['t']) for x in v) / w(src), ' kept beginning %d words' % w(I[k]['prefix']) if k in I else ''))
    for i, x in enumerate(v):
        s = '%s#%d' % (k, i); r = w(x['t']) / w(src)
        if s in W and x['ended'] and .7 <= r <= 1.7 and x.get('added', 99) >= 60: C[k if kind == 'cont' else d].append((W[s][0] - 2 * max(0, r - 1.4), s, x['t'], r))
for q in C:
    if only and not any(o in q for o in only): continue
    for z in sorted(C[q], reverse=True)[:n]: P[(kind if kind == 'un' else 'on') + '|' + z[1]] = dict(text=z[2], sha256=hashlib.sha256(z[2].encode()).hexdigest()); print('   pick', z[1], 'w8 %.1f x%.2f' % (z[0], z[3]))
print(len(P), sum(w(x['text']) for x in P.values())); json.dump(P, open(out, 'w'), ensure_ascii=False, indent=0)
