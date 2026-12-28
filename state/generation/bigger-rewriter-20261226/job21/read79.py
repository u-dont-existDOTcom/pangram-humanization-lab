# all Pangram readings of the bigger writer so far, and what was known of each text before.   X: key -> Human %   (keys as in checks73-79)
import json, re, statistics as st, collections, os
import read76 as r
T = '/mnt/hdd/home/joel/claude-train/run18/out/texts/'; J = lambda f: json.load(open(T + f)); w = lambda t: max(1, len(t.split())); three = re.compile(r"[\w’'()-]+(?: [\w’'()-]+){0,6}, [\w’'()-]+(?: [\w’'()-]+){0,6},? (?:and|or) [\w’'-]+"); rows = lambda t: len(three.findall(t)) / w(t) * 100
Y = json.load(open('read79.json')); C = {}; [C.update(json.load(open('checks%d.json' % n))) for n in (77, 78, 79) if os.path.exists('checks%d.json' % n)]
E = json.load(open('job18/exam40.json')); e16 = J('w16-exam40.json'); W8 = {s: json.load(open(r.H + 'w8-%s.json' % s)) for s in ('n15', 'n16')}
N = J('w16-n16x.json'); N.update(J('w16-fixed18.json')); O = J('w8-n16x.json'); N2, O2 = J('w16-n21y.json'), J('w8-n21y.json')
draft = lambda k: re.search(r'(fresh\|F\d+|nb\|\w+|model\|cc-\w+)', k)[1]
R = [dict(k=k, src='old readings', d=draft(k), y=r.X[k], t=E[k], new=e16[k][0], old=W8[k[:3]][k.split(':', 1)[1]][0]) for k in E if k in r.X]
for k, y in Y.items():
    q = k.split('|', 1)[1]; A, B = (N2, O2) if k.startswith('n21') else (N, O); R.append(dict(k=k, src=k[:3], d=draft(k), y=y, t=C[k]['text'], new=A[q][0], old=B[q][0]))
rk = lambda x: [st.mean([i for i, z in enumerate(sorted(x)) if z == v]) for v in x]; rho = lambda a, b: st.correlation(rk(a), rk(b)) if len(set(a)) > 1 and len(set(b)) > 1 else 0
F = {'new detector': lambda x: x['new'], 'old detector': lambda x: x['old'], 'few rows': lambda x: -rows(x['t']), 'words': lambda x: w(x['t']), 'you': lambda x: len(re.findall(r'\byou', x['t'], re.I)) / w(x['t']), 'figures': lambda x: len(re.findall(r'\d+', x['t'])) / w(x['t']), 'names': lambda x: len(re.findall(r'(?<=[a-z,] )[A-Z][a-z]+', x['t'])) / w(x['t']), 'past tense': lambda x: len(re.findall(r'\b(?:was|were|had|did|\w+ed)\b', x['t'])) / w(x['t']), 'colons': lambda x: x['t'].count(':') / w(x['t']), 'short lines': lambda x: sum(0 < len(l.split()) < 9 for l in x['t'].split('\n')) / w(x['t']), 'words a sentence': lambda x: w(x['t']) / max(1, len(re.findall(r'[.!?](?:\s|$)', x['t']))), 'words a paragraph': lambda x: w(x['t']) / max(1, sum(bool(l.strip()) for l in x['t'].split('\n')))}
if __name__ == '__main__':
    print(len(R), 'texts,', sum(x['y'] >= 95 for x in R), 'at 95 or more')
    G = collections.defaultdict(list); [G[x['d']].append(x) for x in R]; M = {d: st.mean(x['y'] for x in v) for d, v in G.items()}
    for s in ('old readings', 'w18', 'n21'): L = [x for x in R if x['src'] == s]; print(s, len(L), 'mean %.0f' % st.mean(x['y'] for x in L), 'full', sum(x['y'] >= 95 for x in L), '|', ' '.join('%s %.2f' % (n, rho([f(x) for x in L], [x['y'] for x in L])) for n, f in F.items()))
    print('all, order       ', ' '.join('%s %.2f' % (n, rho([f(x) for x in R], [x['y'] for x in R])) for n, f in F.items()))
    L = [x for x in R if len(G[x['d']]) > 1]; print('within the draft ', len(L), ' '.join('%s %.2f' % (n, st.correlation([f(x) - st.mean(f(z) for z in G[x['d']]) for x in L], [x['y'] - M[x['d']] for x in L])) for n, f in F.items()))
    tot = sum((x['y'] - st.mean(z['y'] for z in L)) ** 2 for x in L); print('share of the differences that lies between drafts: %.2f' % (1 - sum((x['y'] - M[x['d']]) ** 2 for x in L) / tot))
    for d in sorted(G, key=lambda d: -M[d]): print('%-24s mean %3.0f  %s' % (d, M[d], ' '.join('%s:%d' % (x['src'][:3], x['y']) for x in G[d])))
