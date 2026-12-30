# PLAN-SAME-INPUTS.md: the public community prompt of HumanizerEval (docs/community-judge.txt) on our versions of the 15 inputs, by two of their three judges.
#   python3 eval190.py judge OUT.json NAME=FILE.json ...      FILE: {id: text} or a state file (best190.json, state190.json); NAME=self judges the untouched input against itself
#   python3 eval190.py show OUT.json
import collections, concurrent.futures as cf, csv, json, os, re, statistics as st, sys
import ccheck as cc
E = '/home/joel/claude-work/hip-test/evalread/'; F = json.load(open('fresh60.json')); IDS = [k for k in F if re.fullmatch(r'N\d\d', k)]; w = lambda t: len(t.split())
W = dict(readability=25, meaning=20, structure=15, factual_consistency=10, completeness=10, grammar_syntax=10, hallucination_free=5, stance_preservation=5); JUDGES = ['codex:gpt-6.2-sol', 'claude-opus-5-5']; q = lambda x: sum(x[z] * W[z] for z in W) / 100
def load(f):
    D = json.load(open(f)); return {k: v if isinstance(v, str) else v['text'] if 'text' in v else v['v'][-1]['text'] for k, v in D.items()}
J = json.load(open(sys.argv[2])) if os.path.exists(sys.argv[2]) else {}
if sys.argv[1] == 'judge':
    PR = open(E + 'community-judge.txt').read(); T = {}
    for a in sys.argv[3:]:
        n, f = a.split('='); X = {k: F[k]['text'] for k in IDS} if f == 'self' else load(f); T.update({'%s|%s' % (n, k): X[k] for k in IDS if k in X})
    def one(a):
        k, m = a
        if m in J.get(k, {}): return k, m, J[k][m]
        p = PR + '\n\nThe JSON object:\n' + json.dumps(dict(input_text=F[k.split('|')[1]]['text'], output_text=T[k]), ensure_ascii=False); err = ''
        for _ in range(4):
            try: x = json.loads(re.search(r'\{[^{}]*\}', cc.ask(m, p), re.S)[0]); assert set(W) <= set(x); return k, m, {z: int(x[z]) for z in W}
            except Exception as e: err = repr(e)[:150]
        print(k, m, err); return k, m, None
    with cf.ThreadPoolExecutor(6) as ex:
        for k, m, x in ex.map(one, [(k, m) for k in T for m in JUDGES]):
            if x: J.setdefault(k, {})[m] = x
    json.dump(J, open(sys.argv[2], 'w'), indent=0)
G = collections.defaultdict(list); [G[k.split('|')[0]].append(v) for k, v in J.items()]; I = {'sample_0' + k[1:] for k in IDS}; P = collections.defaultdict(list); [P[r['humanizer']].append(r) for r in csv.DictReader(open(E + 'scores-nov.csv')) if r['sample_id'] in I]
def line(n, X): print('%-34s %2d  quality %.1f | ' % (n, len(X), st.mean(map(q, X))) + ' '.join('%s %.0f' % (z[:9], st.mean(x[z] for x in X)) for z in W))
for g, L in G.items():
    line(g + ', both judges', [{z: st.mean(v[m][z] for m in v) for z in W} for v in L])
    for m in JUDGES: X = [v[m] for v in L if m in v]; X and line('   ' + m, X)
for h in ('phrasly', 'stealth', 'writehuman', 'gpthuman', 'grammarly-pro'): line(h + ', published in November', [{z: float(r[z]) for z in W} for r in P[h]])
