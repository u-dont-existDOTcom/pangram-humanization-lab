# per draft: which of the 64 tries and of the repaired texts to read next. Judged by both own detectors and by how few bare rows they have, among the texts the open editor finds clear.   python3 pick21.py
import json, re, collections, statistics as st, sys
T = '/mnt/hdd/home/joel/claude-train/run18/out/texts/'; J = lambda f: json.load(open(T + f)); w = lambda t: max(1, len(t.split())); three = re.compile(r"[\w’'()-]+(?: [\w’'()-]+){0,6}, [\w’'()-]+(?: [\w’'()-]+){0,6},? (?:and|or) [\w’'-]+"); L = lambda t: len(three.findall(t)) / w(t) * 100
N = J('w16-n16x.json'); N.update(J('w16-fixed18.json')); O = J('w8-n16x.json'); A = J('judged18.json'); F = J('fixed18.json'); X = {'%s#%d' % (k, i): x['t'] for k, v in J('n16x.json').items() for i, x in enumerate(v)}; X.update({k: x['text'] for k, x in F.items()})
# scale from the forty texts that Pangram has read
import read76 as r
E = json.load(open('job18/exam40.json')); W8 = {s: json.load(open(r.H + 'w8-%s.json' % s)) for s in ('n15', 'n16')}; e16 = J('w16-exam40.json'); K = [k for k in E if k.startswith('n16')]
S = [(st.mean(v), st.pstdev(v)) for v in ([e16[k][0] for k in K], [W8['n16'][k.split(':', 1)[1]][0] for k in K], [L(E[k]) for k in K])]
score = lambda k: (N[k][0] - S[0][0]) / S[0][1] + (O[k][0] - S[1][0]) / S[1][1] - (L(X[k]) - S[2][0]) / S[2][1]
exam = {k: (e16[k][0] - S[0][0]) / S[0][1] + (W8['n16'][k.split(':', 1)[1]][0] - S[1][0]) / S[1][1] - (L(E[k]) - S[2][0]) / S[2][1] for k in K}
draft = lambda k: (k[6:].rsplit('~', 1)[0] if k.startswith('fixed|') else k).split('|', 1)[1].rsplit('#', 1)[0]
if __name__ == '__main__':
    print('exam scores of passing', sorted(round(exam[k], 1) for k in K if r.X[k] >= 95), 'others', sorted(round(exam[k], 1) for k in K if r.X[k] < 95))
    C = collections.defaultdict(list)
    for k in X:
        if k in N and k in O and w(X[k]) > 350: C[draft(k)].append((score(k), k))
    P = {}
    for d in sorted(C, key=lambda d: -max(C[d])[0]):
        c = sorted(C[d], reverse=True); f = [x for x in c if x[1].startswith('fixed|')]; P[d] = dict(tries=[x[1] for x in c if not x[1].startswith('fixed|')][:12], fixed=[x[1] for x in f][:4])
        print('%-24s' % d, 'tries', ' '.join('%.1f' % x[0] for x in c if not x[1].startswith('fixed|'))[:24], '| repaired', ' '.join('%.1f' % x[0] for x in f)[:20], '| best try rows %.2f' % L(X[P[d]['tries'][0]]), 'words', w(X[P[d]['tries'][0]]), 'judged' if P[d]['tries'][0] in A else '')
    json.dump(P, open('pick21.json', 'w'))
