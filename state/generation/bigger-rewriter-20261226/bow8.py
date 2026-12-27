# a cheap first look, on the laptop: can plain word counts of the bare notes tell a person's points from a model's, and does that go with Pangram's readings?
import json, re, random, sys, numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from scipy.sparse import hstack, csr_matrix
JL = lambda f: [json.loads(l) for l in open(f)]
N = {x['id']: x for f in ('job8/notes8p0.jsonl', '/mnt/hdd/home/joel/claude-train/run8b/out/texts/notes8.jsonl') for x in JL(f)}
ids = sorted({k[2:] for k in N if k[0] == 'p'} & {k[2:] for k in N if k[0] == 'm'}); random.Random(1).shuffle(ids); C0 = 3
if 'pairs' in sys.argv: P0 = {x['id'][2:] for x in JL('job8/notes8p0.jsonl')}; ids = [i for i in ids if i not in P0]
if 'articles' in sys.argv: P0 = {x['id'][2:] for x in JL('job8/notes8p0.jsonl')}; ids = [i for i in ids if i in P0]
te, tr = ids[:500], ids[500:]
K = ('point', 'step', 'fact', 'reason', 'example', 'aside'); import unicodedata
def bare(x): return re.sub(r'[^a-z0-9$%?\n]+', ' ', unicodedata.normalize('NFKD', '\n'.join(s for _, s in x['notes'])).replace('\u2019', "'").lower().replace("'", ''))
def num(x):
    n = len(x['notes']); L = [len(s.split()) for _, s in x['notes']]; t = bare(x)
    return [sum(k == q for k, _ in x['notes']) / n for q in K] + [np.mean(L) / 10, np.std(L) / 10, len(re.findall(r'\d', t)) / n, len(re.findall(r'\b(i|my|we|our|me)\b', t)) / n, t.count('?') / n, sum(bool(re.search(r'[A-Z]', s[1:])) for _, s in x['notes']) / n, n / max(50, x['words']) * 10]
def fit(TR, words=True, nums=True):
    v = TfidfVectorizer(ngram_range=(1, 2), min_df=4, sublinear_tf=True); T = v.fit_transform([bare(N[k]) for k in TR]); f = lambda ks, t=None: hstack(([v.transform([bare(N[k]) for k in ks]) if t is None else t] if words else []) + ([csr_matrix(np.array([num(N[k]) for k in ks]))] if nums else [])).tocsr()
    m = LogisticRegression(C=C0, max_iter=400).fit(f(TR, T), [k[0] == 'p' for k in TR]); return lambda ks: m.decision_function(f(ks))
from sklearn.metrics import roc_auc_score as auc
L = [k for k in N if k[0] == 'L']; TR = [a + '|' + i for i in tr for a in 'pm']; TE = [a + '|' + i for i in te for a in 'pm']
for name, a in (('words and counts', {}), ('words', dict(nums=False)), ('counts', dict(words=False))):
    s = fit(TR, **a); print(name, 'held out: person against model %.3f' % auc([k[0] == 'p' for k in TE], s(TE)), flush=True); json.dump({k[2:]: [float(z), float(z)] for k, z in zip(L, s(L))}, open('/tmp/bow-%s.json' % name.split()[0], 'w'))
    if name == 'counts': json.dump({k[2:]: [float(z), float(z)] for k, z in zip(L, s(L))}, open('/tmp/bow-counts.json', 'w'))

v = TfidfVectorizer(ngram_range=(1, 2), min_df=8, sublinear_tf=True); X = v.fit_transform([bare(N[k]) for k in TR]); m = LogisticRegression(C=C0, max_iter=400).fit(X, [k[0] == 'p' for k in TR]); f = v.get_feature_names_out(); o = np.argsort(m.coef_[0])
print('MODEL:', ', '.join(f[i] for i in o[:45])); print('PERSON:', ', '.join(f[i] for i in o[::-1][:45]))
if 'thirds' in sys.argv:   # are the last points of an article more like a model's than its first ones?
    G = json.load(open('job8/gen7ms.json')); s1 = lambda NN: m.decision_function(v.transform([re.sub(r"[^a-z0-9$%?\n]+", ' ', unicodedata.normalize('NFKD', t).replace('\u2019', "'").lower().replace("'", '')) for t in NN]))
    for name, sets in (('persons, held out', [[s for _, s in N[k]['notes']] for k in TE if k[0] == 'p']), ('models, held out', [[s for _, s in N[k]['notes']] for k in TE if k[0] == 'm']), ('our test texts, a model', [re.search(r'<notes>\n(.*?)\n</notes>', p, re.S)[1].split('\n') for p in G.values()])):
        o = [s1(['\n'.join(x[len(x) * i // 4:len(x) * (i + 1) // 4]) for x in sets if len(x) >= 8]) for i in range(4)]; print(name, 'quarters', ['%.2f' % np.mean(z) for z in o], flush=True)
