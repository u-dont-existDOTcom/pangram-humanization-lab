# the best versions so far held against their drafts by the same judge as before (Claude Sonnet; new, changed, missing).   python3 judge170.py OUT.json [state180.json]
import concurrent.futures as cf, json, re, statistics as st, sys
import ccheck as cc
from source76 import J, cutof, src
A = json.load(open('best170.json')) if len(sys.argv) < 3 else {d: dict(text=x['v'][-1]['text'], step='mended', pct=x['pct']) for d, x in json.load(open(sys.argv[2])).items()}; w = lambda t: len(t.split())
def one(d):
    q = 'hb|fresh|' + d
    for _ in range(4):
        try: x = json.loads(re.search(r'\{.*\}', cc.ask('claude-sonnet-5-6', J % (src(q), cutof(q), A[d]['text'])), re.S)[0], strict=False); return d, {z: x.get(z) or [] for z in ('new', 'changed', 'missing')}
        except Exception: pass
    return d, None
with cf.ThreadPoolExecutor(5) as ex: R = dict(ex.map(one, A))
json.dump({d: dict(step=A[d]['step'], pct=A[d]['pct'], judged=R[d]) for d in A}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1); G = [r for r in R.values() if r]
print(len(G), 'texts, a text:', {z: round(st.mean(len(r[z]) for r in G), 1) for z in ('new', 'changed', 'missing')}, 'words %.0f' % st.mean(w(a['text']) for a in A.values()), 'drafts %.0f' % st.mean(w(src('hb|fresh|' + d)) for d in A))
for d, r in sorted(R.items()): print(d, {z: len(r[z]) for z in r} if r else None, '| NEW:', ' // '.join(str(x)[:110] for x in (r or {}).get('new', [])[:6]))
