# the writer before and after the learning round, same forty drafts, sixteen tries a setting, nothing chosen.   python3 see22.py
import json, re, statistics as st, collections
T = '/mnt/hdd/home/joel/claude-train/run18/out/texts/'; J = lambda f: json.load(open(T + f)); w = lambda t: max(1, len(t.split())); three = re.compile(r"[\w’'()-]+(?: [\w’'()-]+){0,6}, [\w’'()-]+(?: [\w’'()-]+){0,6},? (?:and|or) [\w’'-]+")
D = json.load(open('job18/drafts18.json')); M = {'commas': lambda t: t.count(','), 'rows': lambda t: len(three.findall(t)), 'chat words and !': lambda t: len(re.findall(r"\b(?:folks|guys|gonna|wanna|kinda|yeah|yep|nope|lol|btw|first off|anyway|okay|ok)\b|!", t, re.I)), 'I': lambda t: len(re.findall(r"\b(?:I|my|I'm|I’m|I've|I’ve)\b", t)), 'you': lambda t: len(re.findall(r"\byou(?:r|rs)?\b", t, re.I)), 'bullets and headings': lambda t: sum(bool(re.match(r'\s*([-*•#]|\d+[.)])', l)) for l in t.split('\n')), 'dashes': lambda t: len(re.findall('[—–]', t))}
def twice(t): L = [x.strip().lower() for x in re.split(r'(?<=[.!?])\s+', t) if len(x.split()) > 7]; return len(L) != len(set(L))
R = {}
for n, f in (('before', 'n16x.json'), ('after', 'n21x.json'), ('shorter', 'n21y.json')):
    O = J(f); A, B = J('w16-' + f), J('w8-' + f); K = [(k, i, x) for k, v in O.items() for i, x in enumerate(v[:16])]; R[n] = {}
    for g in ('all', 'fresh', 'old'):
        L = [(k, i, x) for k, i, x in K if g == 'all' or ('fresh' in k) == (g == 'fresh')]; key = lambda k, i: '%s#%d' % (k, i)
        print('%-6s %-5s %d' % (n, g, len(L)), 'new detector %.1f likes %.0f%%, old detector %.1f likes %.0f%%, both %.0f%%' % (st.mean(A[key(k, i)][0] for k, i, _ in L), 100 * st.mean(A[key(k, i)][0] > -.5 for k, i, _ in L), st.mean(B[key(k, i)][0] for k, i, _ in L), 100 * st.mean(B[key(k, i)][0] > -.5 for k, i, _ in L), 100 * st.mean(A[key(k, i)][0] > -.5 and B[key(k, i)][0] > -.5 for k, i, _ in L)), '| finished %.0f%% twice %.0f%% length x%.2f' % (100 * st.mean(x['ended'] for _, _, x in L), 100 * st.mean(twice(x['t']) for _, _, x in L), st.median(w(x['t']) / w(D[k.split('|', 1)[1]]) for k, _, x in L)), '|', ' '.join('%s %.2f' % (m, 100 * sum(f_(x['t']) for _, _, x in L) / sum(w(x['t']) for _, _, x in L)) for m, f_ in M.items()))
    C = collections.defaultdict(list); [C[k.split('|', 1)[1]].append(A['%s#%d' % (k, i)][0] > -.5) for k, i, x in K]; R[n] = {d: 100 * st.mean(v) for d, v in C.items()}
print('new detector likes, by draft:', ' '.join('%s %.0f>%.0f' % (d[-8:], R['before'][d], R['after'][d]) for d in R['before']))
for f in ('judged18.json', 'judged22.json'): A = J(f); print(f, len(A), 'clear %.1f' % st.mean(z['clear'] for z in A.values()), ' '.join('%s %.1f' % (q, st.mean(len(z.get(q, [])) for z in A.values())) for q in ('senseless', 'unsafe', 'wrong', 'invented', 'missing')))
