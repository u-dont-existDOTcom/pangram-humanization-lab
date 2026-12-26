# does our detector agree with Pangram 4.2 on texts Pangram has read?  python3 agree.py readings-K.json     (Pangram's readings are only looked at here, never trained on)
import json, sys
H = '/home/joel/claude-work/hip-test/'; Z = json.load(open(sys.argv[1])); E = json.load(open(H + 'run2/job/readings.json')); L = {}
R = json.load(open(H + 'repo/state/generation/training-pairs-20261225/wide-check/readings.json'))
for k, v in R.items():
    for q in Z:
        if q.split('/', 1)[1] == k and q.startswith('wide-check'): L[q] = v['ai_likelihood']
ai = lambda s: {x: 1 for x in s.split()}; hu = lambda s: {x: 0 for x in s.split()}
P = {**ai('S34 S5 P34 P5 A1|P34 A1|S-meet A1|S-porto whole|N1 whole|N2 whole|N3 whole|N4 N1|3 N2|0 N2|3 N3|0 N3|1 N3|2 N4|0 N4|2 N4|3'), **hu('A1|P5 A1|S34 N1|0 N1|2 N2|1 N2|2')}
Q = {**ai('par|N3|5 par|N3|4 par|N3|3 par|N3|1 par|N3|0 par|N2|9 par|N2|6 par|N2|1 par|N4|5 par|N4|3 par|N4|1 par|N4|0 par|N1|8'), **hu('par|N3|2 par|N2|8 par|N2|7 par|N2|5 par|N2|4 par|N2|2 par|N4|7 par|N4|6 par|N4|4 par|N4|2 par|N1|6 par|N1|5 par|N1|3 par|N1|2 par|N1|1 par|N1|0')}
for q in Z:
    d, k = q.split('/', 1)
    if d == 'plain' and k in P: L[q] = P[k]
    if d == 'plain' and k.startswith('dressed'): L[q] = .7
    if d == 'run2' and k in Q: L[q] = Q[k]
def auc(p, n):
    a = sorted([(v, 1) for v in p] + [(v, 0) for v in n]); s = sum(i * y for i, (v, y) in enumerate(a, 1)); return round((s - len(p) * (len(p) + 1) / 2) / (len(p) * len(n)), 3)
def show(name, S, c):
    p = [Z[q][c] for q in S if L[q] < .2]; n = [Z[q][c] for q in S if L[q] >= .9]
    if p and n: m = lambda x: round(sorted(x)[len(x) // 2], 2); print('%-34s Human %3d (middle %5.2f)  AI %3d (middle %5.2f)  agreement %.3f' % (name, len(p), m(p), len(n), m(n), auc(p, n)))
A = list(L); w = lambda q: len(E[q].split())
for c, t in ((0, 'whole'), (1, 'lowest stretch')):
    print('--', t); show('all', A, c); show('over 300 words', [q for q in A if w(q) > 300], c); show('written by our rewriter', [q for q in A if q.split('/', 1)[1].startswith(('A', 'whole', 'N', 'par'))], c); show('   of these over 300 words', [q for q in A if q.split('/', 1)[1].startswith(('A', 'whole')) and w(q) > 300], c); show('single paragraphs', [q for q in A if '/par' in q], c)
