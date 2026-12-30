# how strict are our two judges against HumanizerEval's own marks? The 20 rewrites (Emulate, WriteHuman, ten inputs) that have been on this machine since 26 December.   python3 calib190.py show | judge OUT.json
import collections, concurrent.futures as cf, csv, hashlib, json, os, re, statistics as st, sys
import ccheck as cc
E = '/home/joel/claude-work/hip-test/evalread/'; T = json.load(open('/home/joel/claude-work/hip-test/run2/job/tools.json')); sha = lambda t: hashlib.sha256(t.encode()).hexdigest(); P = {r['output_sha256']: r for r in csv.DictReader(open(E + 'scores.csv'))}
W = dict(readability=25, meaning=20, structure=15, factual_consistency=10, completeness=10, grammar_syntax=10, hallucination_free=5, stance_preservation=5); JUDGES = ['codex:gpt-6.2-sol', 'claude-opus-5-5']; q = lambda x: sum(x[z] * W[z] for z in W) / 100
N = {(r['humanizer_id'], r['sample_id']): r for r in P.values()}; L = [(N[k.split('|')[0], 'sample_' + k.split('|')[1]], T['input|' + k.split('|')[1]], t) for k, t in T.items() if not k.startswith('input|')]
if sys.argv[1] == 'show':
    print(len(L), collections.Counter(r['humanizer_id'] for r, _, _ in L), 'same source', sum(sha(a) == r['source_sha256'] for r, a, _ in L), 'same rewrite', sum(sha(t) == r['output_sha256'] for r, _, t in L))
else:
    PR = open(E + 'community-judge.txt').read()
    def one(a):
        (r, s, t), m = a; p = PR + '\n\nThe JSON object:\n' + json.dumps(dict(input_text=s, output_text=t), ensure_ascii=False)
        for _ in range(4):
            try: x = json.loads(re.search(r'\{[^{}]*\}', cc.ask(m, p), re.S)[0]); assert set(W) <= set(x); return r['record_id'], m, {z: int(x[z]) for z in W}
            except Exception as e: err = repr(e)[:120]
        return r['record_id'], m, None
    J = collections.defaultdict(dict)
    with cf.ThreadPoolExecutor(6) as ex:
        for k, m, x in ex.map(one, [(l, m) for l in L for m in JUDGES]):
            if x: J[k][m] = x
    json.dump(J, open(sys.argv[2], 'w'), indent=0)
    for h in ('emulate', 'writehuman'):
        R = [r for r, _, _ in L if r['humanizer_id'] == h and r['record_id'] in J]
        def line(n, X): print('%-34s %2d  quality %.1f | ' % (n, len(X), st.mean(map(q, X))) + ' '.join('%s %.0f' % (z[:9], st.mean(x[z] for x in X)) for z in W))
        line(h + ', their marks', [{z: float(r[z]) for z in W} for r in R]); line(h + ', our two judges', [{z: st.mean(v[z] for v in J[r['record_id']].values()) for z in W} for r in R])
        for m in JUDGES: line('   ' + m, [J[r['record_id']][m] for r in R if m in J[r['record_id']]])
