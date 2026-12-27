# does a text that says things twice read more often as AI?   ~/claude-work/hip-test/env/bin/python repeat.py
import json, re, collections, statistics as st, math, numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
E = json.load(open('exam.json')); STOP = set("the a an of to in and or for on with that this it is are be was were as at by from you your we our i my he she they their them his her not no can will would should could may might have has had do does did if when what which who how but so than then there these those also just more most some any all one two about into out up down over only very it's don't".split())
stem = lambda w: re.sub(r'(ing|ed|es|s|ly)$', '', w) if len(w) > 4 else w
W = lambda t: [stem(x) for x in re.findall(r"[a-z][a-z’'-]+", t.lower()) if x not in STOP]
def sents(t): return [s for s in re.split(r'(?<=[.!?])\s+|\n+', t) if len(W(s)) >= 4]
def f(t):
    s = sents(t); v = TfidfVectorizer(tokenizer=W, lowercase=False, token_pattern=None, sublinear_tf=True); X = v.fit_transform(s); C = (X @ X.T).toarray(); n = len(s); far = [max([C[i][j] for j in range(i)] or [0]) for i in range(n)]
    p = [q for q in re.split(r'\n+', t) if len(W(q)) >= 15]; Y = TfidfVectorizer(tokenizer=W, lowercase=False, token_pattern=None, sublinear_tf=True).fit_transform(p) if len(p) > 2 else None; D = (Y @ Y.T).toarray() if Y is not None else None
    w = W(t); return dict(sentence_max=st.mean(far), sentences_said_twice=100 * sum(x > .45 for x in far) / n, sentences_near=100 * sum(x > .3 for x in far) / n, paragraph_max=st.mean([max(D[i][j] for j in range(len(p)) if j != i) for i in range(len(p))]) if D is not None else 0, new_words=len(set(w)) / len(w) ** .5, words=len(t.split()))
rk = lambda x: np.argsort(np.argsort(x)).astype(float); rho = lambda a, b: float(np.corrcoef(rk(np.array(a) + 1e-9 * np.arange(len(a))), rk(np.array(b) + 1e-9 * np.arange(len(b))))[0, 1])
X = [(k, f(t), r) for k, (t, r) in E.items() if '|person|' not in k and not k.startswith('sect')]
B = collections.defaultdict(list); [B[re.sub('#.*', '', x[0].split('|')[-1])].append(x) for x in X]
print(len(X), 'texts')
for m in X[0][1]:
    a = n = 0
    for q in B.values():
        for i in range(len(q)):
            for j in range(i):
                d = q[i][2] - q[j][2]
                if abs(d) >= 50 and q[i][1][m] != q[j][1][m]: n += 1; a += (q[i][1][m] < q[j][1][m]) == (d > 0)
    hi, lo = [x[1][m] for x in X if x[2] >= 95], [x[1][m] for x in X if x[2] <= 5]; dm = {d: (st.mean(x[1][m] for x in q), st.mean(x[2] for x in q)) for d, q in B.items()}
    print('%-22s fully Human %.2f, fully AI %.2f | order %.2f | between drafts %.2f | same draft: less of it reads higher in %.0f%% of %d' % (m, st.mean(hi), st.mean(lo), rho([x[1][m] for x in X], [x[2] for x in X]), rho([v[0] for v in dm.values()], [v[1] for v in dm.values()]), 100 * a / n, n))
