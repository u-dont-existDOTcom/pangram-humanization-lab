# plan113 for the 13 sets of model points of the crossing (gen126, side mq). The examples shown are people's notes on other subjects, never the same one.   python3 plan114.py OUT.json
import json, re, sys, concurrent.futures as cf
import prep24 as p
src = open('plan113.py').read(); T = src.split('T = """')[1].split('"""')[0]; G = json.load(open('job100/gen126.json')); ID = [k.split('|')[2] for k in G if k.startswith('mq|')]; O = {}; Q = {}
f = lambda k: (re.search(r'<request>\n(.*?)\n</request>', G[k], re.S)[1], re.search(r'<notes>\n(.*?)\n</notes>', G[k], re.S)[1]); fig = lambda L: set(re.findall(r'\d+', ' '.join(L)))
def one(i):
    k = 'mq|model|%s|1' % i; r, N = f(k); N = [t[2:] for t in N.split('\n') if t.startswith('- ')]; n = len(N); m = max(3, round(n / 3)); E = [e for e in ('cc-b52ee34c1c8ea2', 'fw-5db1ed12afe88d', 'se-d77f275f9a78dd', 'fw-5a878fe97cbe33', 'cc-1596f8cf77a887') if e != i][:3]
    ex = '\n\n'.join('NOTES %d\n%s' % (q, f('hq|people|%s|1' % e)[1]) for q, e in enumerate(E, 1))
    for _ in range(4):
        x = p.js(T % (ex, n, r, m, n, '\n'.join('- ' + t for t in N))); S = [str(q['t']) for q in x['notes'] if isinstance(q, dict) and q.get('t')]
        if .7 * n <= len(S) <= 1.4 * n + 3 and fig(S) <= fig(N) | {'1', '2', '3'}: break
        print('again', i, len(S), sorted(fig(S) - fig(N)), flush=True)
    return k, N, S, [str(q['t']) for q in x['notes'] if isinstance(q, dict) and q.get('added')], [str(q) for q in x.get('left', [])]
with cf.ThreadPoolExecutor(7) as e:
    for k, N, S, A, L in e.map(one, ID):
        a, b = G[k].split('<notes>\n')[0], G[k].split('\n</notes>')[1]; w = int(re.search(r'words: about (\d+)', a)[1]); O[k.replace('mq|', 'dq|')] = a + '<notes>\n' + '\n'.join('- ' + s for s in S) + '\n</notes>' + b; Q[k] = dict(notes=S, added=A, left=L); print(k, 'points', len(N), 'notes', len(S), 'added', len(A), 'left out', len(L), 'words asked', w, flush=True)
json.dump(dict(O, _n=8), open(sys.argv[1], 'w'), ensure_ascii=False); json.dump(Q, open(sys.argv[1].replace('.json', '-log.json'), 'w'), ensure_ascii=False, indent=1)
