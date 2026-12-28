# best continuations of a queue file.   python3 cont12.py qa OUT.json [per draft] [tag]
import json, re, sys, collections, hashlib, statistics as st
H = '/mnt/hdd/home/joel/claude-train/run12/out/texts/'; J = lambda f: json.load(open(f)); w = lambda t: max(1, len(t.split())); q, out = sys.argv[1:3]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 1; O = J(H + q + '.json'); W = J(H + 'w8-%s.json' % q); I = J(q + '.json'); S = {k[3:]: v for k, v in J('t-n14b.json').items() if k.startswith('ms|')}; S.update({'fresh|' + k: v for k, v in J(H + 'drafts-all.json').items()})
base = lambda k: (lambda b: '|'.join(b[-2:]))(re.split('[#~]', k)[0].split('|')); C = collections.defaultdict(list); P = {}
for k, v in O.items():
    d = base(k); s = w(S[d]); g = [W['%s#%d' % (k, i)][0] for i in range(len(v))]; print('%-62s liked %3.0f%% median %.1f best %.1f, x%.2f of %d, beginning %d words' % (k, 100 * sum(x > -.5 for x in g) / len(g), st.median(g), max(g), st.median(w(x['t']) for x in v) / s, s, w(I[k]['prefix'])))
    for i, x in enumerate(v):
        r = w(x['t']) / s
        if x['ended'] and .6 <= r <= 1.7 and x['added'] >= 60: C[d].append((W['%s#%d' % (k, i)][0] - 2 * max(0, r - 1.35), '%s#%d' % (k, i), x['t'], r))
for d in C:
    seen = collections.Counter()
    for z in sorted(C[d], reverse=True):
        b = z[1].rsplit('#', 1)[0]
        if seen[b] or sum(seen.values()) >= n: continue
        seen[b] += 1; P[q + '|' + z[1]] = dict(text=z[2], sha256=hashlib.sha256(z[2].encode()).hexdigest()); print('pick', z[1], 'w8 %.1f x%.2f %d words' % (z[0], z[3], w(z[2])))
Q = J('q-prompts.json') if __import__('os').path.exists('q-prompts.json') else {}; Q.update({q + '|' + z: I[z.rsplit('#', 1)[0]]['prompt'] for z in (k[len(q) + 1:] for k in P)}); json.dump(Q, open('q-prompts.json', 'w'), ensure_ascii=False)
print(len(P), sum(w(x['text']) for x in P.values())); json.dump(P, open(out, 'w'), ensure_ascii=False, indent=0)
