# which of the 256 tries pass our line (text above -0.5, notes above 1), a draft at a time.   python3 many.py TAG [CANDIDATES.json] [MAX a draft]
import json, sys, collections, statistics as st
H = '/mnt/hdd/home/joel/claude-train/run10/out/texts/'; J = lambda f: json.load(open(f)); tag = sys.argv[1]; K = J(H + 'kept-%s.json' % tag); O = J(H + tag + '.json'); A = J(H + 'w8-%s.json' % tag); B = J(H + 'w8n-%s.json' % tag); S = J('t-n14b.json'); w = lambda t: len(t.split())
try: D = J(H + 'judge-%s.json' % tag)
except Exception: D = {}
src = lambda a: S['ms|' + a.split('|', 1)[1]]; C = collections.defaultdict(list); n = collections.Counter(); hi = collections.Counter()
for k, v in A.items(): a, i = k.rsplit('#', 1); n[a.split('|', 1)[1]] += 1; hi[a.split('|', 1)[1]] += v[0] > -.5
for q, v in K.items():
    a, i = q.rsplit('~', 1); t = v[0]['t']; x = A['%s#%s' % (a, i)][0]; y = B.get(q + '#0', [None])[0]; e = D.get(q + '#0')
    if y is not None: C[a.split('|', 1)[1]].append((x, y, w(t) / w(src(a)), e and (e['left'], e['wrong'], e['made up'], e['senseless']), q, t))
P = {}; ok = 0
for r in sorted(n):
    g = [z for z in C[r] if z[0] > -.5 and z[1] > 1]; ok += bool(g); g.sort(key=lambda z: -(min(z[0], 2) + .5 * min(z[1], 4) - 3 * max(0, z[2] - 1.25)))
    print('%-28s tries %d text over -.5: %d, both %d, of these m1 %d, not over 1.3 long: %d | %s' % (r, n[r], hi[r], len(g), sum(z[4].startswith('m1') for z in g), sum(z[2] <= 1.3 for z in g), ' '.join('%.1f/%.1f x%.2f' % z[:3] for z in g[:3])))
    for z in g[:int(sys.argv[3]) if len(sys.argv) > 3 else 6]: P[z[4]] = dict(text=z[5], score=[z[0], z[1]], long=round(z[2], 2))
print('drafts over the line', ok, 'of', len(n), '| candidates', len(P))
if len(sys.argv) > 2: json.dump(P, open(sys.argv[2], 'w'), ensure_ascii=False)
