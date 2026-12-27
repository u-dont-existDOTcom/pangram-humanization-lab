# AI drafts edited by people (Beemo): how do people treat the claims? Claude Haiku by command line. A = the draft, B = the person's edit
import sys, difflib, re
sys.argv = ['x', 'run3b']; s = open('/home/joel/claude-work/hip-test/run3/pairsjudge.py').read(); exec(s[:s.index('# file by file')]); TH = 40; STEP = 160
B = '/mnt/hdd/home/joel/claude-train/people-src/beemo/'; wd = lambda t: len(t.split()); OK = ('mistralai', 'HuggingFaceH4', 'google')   # Llama 2 (and Tulu 2, built on it) forbids its output for training other models
X = []
for x in JL(B + 'beemo.jsonl'):
    a, b = x['model_output'].strip(), x['human_edits'].strip(); r1 = difflib.SequenceMatcher(None, a.split(), b.split()).ratio()
    if x['model'].split('/')[0] in OK and wd(b) >= 60 and wd(a) >= 60 and r1 < .85: X.append((str(x['id']), a, b, r1))
print('usable by licence, 60 words or more, edited by more than about a sixth:', len(X), 'words', sum(wd(b) for _, _, b, _ in X) / len(X))
J = judge({i: (a, b) for i, a, b, _ in X}, B + 'j-edits.json'); n = len(J)
print('mean', {z: round(sum(len(v[z]) for v in J.values()) / n, 1) for z in ('missing', 'added', 'changed')}, 'nothing added or changed, at most one missing', sum(len(v['missing']) <= 1 and not v['added'] and not v['changed'] for v in J.values()), 'nothing added', sum(not v['added'] for v in J.values()), 'of', n)
for lo, hi in ((0, .15), (.15, .4), (.4, .6), (.6, .85)):
    K = [J[i] for i, a, b, q in X if lo <= q < hi and i in J]; print('same words %.2f to %.2f' % (lo, hi), len(K), {z: round(sum(len(v[z]) for v in K) / max(1, len(K)), 1) for z in ('missing', 'added', 'changed')})
