# the 24 texts of a state (pt144-state.json) held against their drafts by the same judge as before (Claude Sonnet; new, changed, missing).   python3 judge24.py OUT.json [IDS]
import concurrent.futures as cf, json, re, statistics as st, sys
import ccheck as cc
from source76 import J, cutof, src
M = json.load(open('mix67.json')); S = json.load(open('pt144-state.json')); w = lambda t: len(t.split())
def whole(q): return '\n\n'.join((z['heading'] + '\n\n' if n > 1 else '') + S['%s|%d' % (q, n)]['now'] for n, z in enumerate(M[q]['sections'], 1))
Q = sorted({s.rsplit('|', 1)[0] for s in S}); T = {q: whole(q) for q in Q}
def one(q):
    for _ in range(3):
        try: x = json.loads(re.search(r'\{.*\}', cc.ask('claude-sonnet-5-6', J % (src(q), cutof(q), T[q])), re.S)[0], strict=False); return q, {z: x.get(z) or [] for z in ('new', 'changed', 'missing')}
        except Exception as e: err = str(e)
    return q, None
with cf.ThreadPoolExecutor(5) as ex: R = dict(ex.map(one, Q))
json.dump({q: dict(text=T[q], judged=R[q]) for q in Q}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1); G = [r for r in R.values() if r]
print(len(G), 'texts', {z: round(st.mean(len(r[z]) for r in G), 1) for z in ('new', 'changed', 'missing')}, 'words %.0f' % st.mean(map(w, T.values())), 'drafts %.0f' % st.mean(w(src(q)) for q in Q))
for q in Q: print(q.split('|')[2], {z: len(R[q][z]) for z in R[q]} if R[q] else None, end='; ')
