# texts for Pangram, written down with our detector's score beside them before the check.  python3 tolist.py OUTNAME TEXTS.json SCORES.json TAG key#i key#i ...
import hashlib, json, sys, subprocess as sp
out, tx, sc, tag = sys.argv[1:5]; T = json.load(open(tx)); Z = json.load(open(sc)); O = {}
for q in sys.argv[5:]:
    k, i = q.split('#'); t = T[k][int(i)]['t']; O['%s|%s' % (tag, q)] = dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest(), ours=Z[q])
R = '/home/joel/claude-work/hip-test/repo'; D = 'state/generation/polished-pairs-20261226'
json.dump(O, open(R + '/' + D + '/' + out, 'w'), ensure_ascii=False, indent=1); print({k: [len(v['text'].split()), v['ours']] for k, v in O.items()}, sum(-(-len(v['text'].split()) // 100) for v in O.values()), 'credits')
g = lambda *a: sp.run(['git', '-C', R] + list(a), capture_output=True, text=True); g('pull', '-q', '--rebase', 'origin', 'claude/polished-pairs-20261226'); g('add', '--sparse', D); g('commit', '-qm', 'Texts for Pangram: ' + out); print(g('push', '-q', 'origin', 'HEAD:claude/polished-pairs-20261226').stderr[-200:]); print(g('rev-parse', 'HEAD').stdout)
