# PLAN-IN-ONE-GO.md: the hard texts written in one go.   python3 onego290.py prompts | pick
import sys, json, re, statistics as st, concurrent.futures as cf
what = sys.argv[1]; J = lambda f: json.load(open(f)); w = lambda t: len(t.split()); IDS = 'N13 N14 N19 N25 N50'.split()
if what == 'prompts':
    from prep24 import head
    S = J('state280.json'); M = J('mix67.json'); O = {}
    for d in IDS:
        m = M['hb|fresh|' + d]; assert m['notes'] == S[d]['notes']; O['K|' + d] = S[d]['prompt']; O['G|' + d] = head(m['request'], m['notes'], 'many', 'many', 'none', 36 * len(m['notes']))
    json.dump(dict(O, _n=24), open('job144/gen290.json', 'w'), ensure_ascii=False); print({k: re.search(r'<settings>(.*?)</settings>', v)[1] for k, v in O.items()})
else:
    X = J('/mnt/hdd/home/joel/claude-train/run290/out/texts/gen290.json'); sys.argv = [sys.argv[0], 'x', 'x']
    from factmend import js, J as JP, F, cutof, KINDS
    G = J('job144/gen290.json'); ask = {k: int(re.search(r'words: about (\d+)', G[k])[1]) for k in X}; body = lambda t: re.sub(r'\n{3,}', '\n\n', t).strip()
    def twice(t): z = t.split(); g = [' '.join(z[i:i + 12]) for i in range(len(z) - 11)]; return len(g) - len(set(g)) > 12
    T = {(k, i): body(c['t']) for k, v in X.items() for i, c in enumerate(v) if c['ended'] and w(c['t']) >= .7 * ask[k] and not twice(c['t'])}; print(len(T), 'tries of', sum(map(len, X.values())), flush=True)
    def one(q):   # no answer from the judge is no answer, never "no faults"
        k, i = q; d = k.split('|')[1]
        for _ in range(3):
            x = js('claude-sonnet-5-6', JP % (F[d]['text'], cutof('hb|fresh|' + d), T[q]), r'\{', r'\}')
            if isinstance(x, dict) and all(isinstance(x.get(z), list) for z in KINDS): return q, {z: x[z] for z in KINDS}
        return q, None
    with cf.ThreadPoolExecutor(10) as ex: R = dict(ex.map(one, T))
    json.dump({'%s#%d' % q: v for q, v in R.items()}, open('facts290.json', 'w'), ensure_ascii=False, indent=0); print('no answer:', sum(v is None for v in R.values())); C = {}
    for k in X:
        L = sorted((sum(len(v[z]) for z in KINDS), i) for (e, i), v in R.items() if e == k and v); n, i = L[0]; v = R[k, i]; C[k] = T[k, i]
        print(k, 'try', i, 'faults', n, [len(v[z]) for z in KINDS], 'words', w(C[k]), 'of', ask[k], '| all tries', [a for a, _ in L][:12], 'middle', st.median(a for a, _ in L), flush=True)
    import hashlib; json.dump({k: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()) for k, t in C.items()}, open('checks290.json', 'w'), ensure_ascii=False, indent=0); print('READY 290')
