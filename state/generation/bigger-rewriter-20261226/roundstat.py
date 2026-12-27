# how a round changed the writer, by our own measures, on the same 28 drafts and settings.   python3 roundstat.py TAG[:RUN] ...   (n14 = run 8's tries)
import json, sys, re, collections, statistics as st
H = '/mnt/hdd/home/joel/claude-train/'; J = lambda f: json.load(open(f)); w = lambda t: len(t.split()); P = J('job9/test9.json')
def load(tag):
    if tag == 'n14':
        T = H + 'run8b/out/texts/'; O = J('n14-gen7.json'); A = {k: v[0] for k, v in J(T + 'w8-tries.json').items()}; B = {k: v[0] for k, v in J(T + 'w8n-alltries.json').items()}; X = {k: (O[k.split('#')[0]][int(k.split('#')[1])], A[k], B.get(k)) for k in A if k[:3] in ('nn|', 'ms|') and '|person|' not in k}
        big = J(T + 'big8.json'); A = J(T + 'w8-big.json')
        for k, v in A.items():
            a, i = k.split('#')
            if a[:3] == 'ms|' and int(i) >= 4 and k in B: X[k] = (big[a][int(i)], v[0], B[k])
        return X, {}
    tag, run = tag.split(':'); T = H + run + '/out/texts/'; O = J(T + tag + '-test.json'); A = J(T + 'w8-%s.json' % tag); B = J(T + 'w8n-%s.json' % tag); return {k: (O[k.split('#')[0]][int(k.split('#')[1])], A[k][0], B[k][0] if k in B else None) for k in A}, J(T + 'judge-%s.json' % tag)
for tag in sys.argv[1:]:
    X, D = load(tag); print('==', tag, len(X), 'tries')
    for m in ('nn', 'ms'):
        for g in ('nb', 'model'):
            K = [k for k in X if k.startswith(m + '|' + g) and X[k][2] is not None]; good = [k for k in K if X[k][1] > -3 and X[k][2] > 0]; R = [w(X[k][0]['t']) / int(re.search(r'words: about (\d+)', P[k.split('#')[0]])[1]) for k in K]
            d = [D[k] for k in K if k in D]; print('  %s %-5s n %3d liked %.2f, drafts with one %d of %d | text middle %.1f mean %.2f, notes mean %.2f | length x%.2f' % (m, g, len(K), len(good) / len(K), len({k.split('#')[0] for k in good}), len({k.split('#')[0] for k in K}), st.median(X[k][1] for k in K), st.mean(X[k][1] for k in K), st.mean(X[k][2] for k in K), st.mean(R)), '| judge: left %.1f wrong %.1f made up %.1f senseless %.1f' % tuple(st.mean(x[q] for x in d) for q in ('left', 'wrong', 'made up', 'senseless')) if d else '')
