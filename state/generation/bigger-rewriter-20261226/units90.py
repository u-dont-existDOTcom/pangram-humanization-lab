# the first writing of every section as a unit file for loop90.   python3 units90.py make RUN GEN PREFIX N SEED OUT.json   | whole UNITS FIELD CHECKS.json   | judge UNITS FIELD FIELD ...
import json, random, re, sys, hashlib, statistics as st, concurrent.futures as cf
w = lambda t: len(t.split()); h = lambda t: hashlib.sha256(t.encode()).hexdigest(); M = json.load(open('mix67.json'))
def twice(t): L = [x.strip().lower() for x in re.split(r'(?<=[.!?])\s+', t) if len(x.split()) > 7]; return len(L) != len(set(L))
def text(R, q, f): return '\n\n'.join((z['heading'] + '\n\n' if s > 1 else '') + R['%s|%d' % (q, s)][0][f] for s, z in enumerate(M[q]['sections'], 1))
what = sys.argv[1]
if what == 'make':
    run, gen, pre, n, seed, out = sys.argv[2:8]; O = json.load(open('/mnt/hdd/home/joel/claude-train/%s/out/texts/%s.json' % (run, gen))); g = random.Random(int(seed)); R = {}
    for k, v in O.items():
        if not k.startswith(pre): continue
        L = [i for i, x in enumerate(v) if x['ended'] and not twice(x['t']) and w(x['t']) > 60] or [i for i, x in enumerate(v) if x['ended']] or [0]; g.shuffle(L); R[k] = []
        for i in L[:int(n)]:
            t = v[i]['t'].strip(); a = t.split('\n')
            if w(a[0]) < 9 and not a[0].rstrip().endswith('.') and len(a) > 2: t = '\n'.join(a[1:]).strip()
            R[k].append(dict(i=i, raw=t))
    json.dump(R, open(out, 'w'), ensure_ascii=False); print(len(R), 'units', sum(w(v[0]['raw']) for v in R.values()), 'words')
elif what == 'whole':
    R = json.load(open(sys.argv[2])); f = sys.argv[3]; N = {}
    for q in sorted({k.rsplit('|', 1)[0] for k in R}): t = text(R, q, f); N['%s#%s' % (q, f)] = dict(text=t, sha256=h(t))
    json.dump(N, open(sys.argv[4], 'w'), ensure_ascii=False, indent=0); print(len(N), 'texts', sum(w(x['text']) for x in N.values()), 'words', {k.split('|', 2)[2]: w(x['text']) for k, x in N.items()})
else:
    import ccheck as cc; from source76 import J, F, cutof
    R = json.load(open(sys.argv[2]))
    def one(j):
        f, q = j; d = q.split('|')[2]; t = text(R, q, f)
        for _ in range(3):
            try: x = json.loads(re.search(r'\{.*\}', cc.ask('claude-sonnet-5-6', J % (F[d]['text'], cutof(q), t)), re.S).group(0), strict=False); return f, d, {z: x.get(z) or [] for z in ('new', 'changed', 'missing')}, w(t)
            except Exception: pass
        return f, d, None, 0
    D = sorted({k.rsplit('|', 1)[0] for k in R})
    J2 = [(f, q) for f in sys.argv[3:] for q in D]
    with cf.ThreadPoolExecutor(8) as ex: X = list(ex.map(one, J2))
    json.dump(X, open('judge90-%s' % sys.argv[2], 'w'), ensure_ascii=False, indent=0)
    for f in sys.argv[3:]:
        for a in sorted({(q.split('|')[0], q.split('|')[2][0]) for q in D}):
            Z = [(x, n) for (g, _, x, n), (_, q) in zip(X, J2) if g == f and x and (q.split('|')[0], q.split('|')[2][0]) == a]; W = sum(n for _, n in Z)
            if Z: print(f, *a, len(Z), 'texts, per 1,000 words:', ' '.join('%s %.1f' % (z, sum(len(x[z]) for x, _ in Z) / W * 1000) for z in ('new', 'changed', 'missing')), '| a text: ' + ' '.join('%s %.1f' % (z, st.mean(len(x[z]) for x, _ in Z)) for z in ('new', 'changed', 'missing')), 'words %.0f' % (W / len(Z)), flush=True)
