# plans worked over before writing: what our two detectors say, by kind of plan and writer.   python3 see17.py
import json, collections, statistics as st, re
H = '/mnt/hdd/home/joel/claude-train/run13/out/texts/'; J = lambda f: json.load(open(H + f)); w = lambda t: len(t.split()); O = J('plans17.json'); N = J('w8n-plans17.json'); way = collections.defaultdict(list)
for k, x in O.items(): v, r = k.split('|', 1); way[v].append((N[k][0], x['kept'], x['new'], len(x['notes'])))
for v, L in way.items(): print('%-9s %3d plans, notes detector median %.1f, liked %.0f%%, points kept %.0f%%, new lines %.0f%%, lines %.0f' % (v, len(L), st.median(x[0] for x in L), 100 * st.mean(x[0] > 0 for x in L), 100 * st.mean(x[1] for x in L), 100 * st.mean(x[2] for x in L), st.mean(x[3] for x in L)))
a = {k: v[0] for k, v in N.items() if k.startswith('asis')}; print('as they were: median %.1f, liked %.0f%%' % (st.median(a.values()), 100 * st.mean(v > 0 for v in a.values())))
used = {(x['used'], k.split('|', 1)[1].rsplit('~', 1)[0]): (k.split('|')[0], round(N[k][0], 1), round(x['kept'], 2), round(x['new'], 2)) for k, x in O.items() if 'used' in x}; print('best plans by way', collections.Counter(v[0] for (t, d), v in used.items() if t == 'best'))
for p in ('p15', 'p16', 'n15', 'n16'):
    T, W = J(p + '.json'), J('w8-%s.json' % p); G = collections.defaultdict(list)
    for k, v in T.items():
        for i, x in enumerate(v): G[(k.split('|')[0], 'fresh' if '|fresh|' in k else 'old')].append((W['%s#%d' % (k, i)][0], x, k))
    for q in sorted(G): L = G[q]; print(p, '%-7s %-5s %3d liked %3.0f%% median %.1f words %.0f finished %.0f%%' % (*q, len(L), 100 * st.mean(x[0] > -.5 for x in L), st.median(x[0] for x in L), st.median(w(x[1]['t']) for x in L), 100 * st.mean(x[1]['ended'] for x in L)))
D = sorted({k.split('|', 1)[1] for k in J('gen17.json')})
for d in D: print('%-22s' % d, 'asis notes %.1f' % a['asis|%s~0' % d], '|', ' '.join('%s %s' % (t, used.get((t, d))) for t in ('best', 'second', 'any')), '|', ' '.join('%s %s' % (p, '/'.join('%.0f' % (100 * st.mean(J2[p][1]['%s|%s#%d' % (t, d, i)][0] > -.5 for i in range(12))) for t in ('asis', 'best', 'second', 'any') if '%s|%s' % (t, d) in J2[p][0])) for p in ('p15', 'p16'))) if (J2 := {p: (J(p + '.json'), J('w8-%s.json' % p)) for p in ('p15', 'p16')}) else 0
