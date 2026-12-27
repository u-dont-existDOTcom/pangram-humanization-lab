# Claude Haiku checks the backwards pairs: does the squeezed version still hold what the article says, and nothing else?   python3 backcheck.py IN.jsonl OUT.json [PER CALL] [CALLS]
import concurrent.futures as cf, json, re, sys, statistics as st, ccheck as c
L = [json.loads(l) for l in open(sys.argv[1])]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 5; th = int(sys.argv[4]) if len(sys.argv) > 4 else 8
P = """Below are {n} pairs. A is an article, B a denser version of it that should say the same. For every pair list, in short lines:
"hard": figures, names, dates, conditions, limits, warnings or steps that A has and B lacks or gives differently
"soft": reasons, explanations, examples or remarks of A that are missing in B
"added": claims, facts, reasons or advice in B that A doesn't have (general padding such as "this is important" goes into "padding", as a number)
"wrong": things B says that contradict A
Reply with JSON only: {{"1":{{"hard":[],"soft":[],"added":[],"wrong":[],"padding":0}},"2":...}}
"""
def one(i):
    B = L[i:i + n]; p = P.format(n=len(B)) + ''.join('\n=== PAIR %d ===\nA\n%s\n\nB\n%s\n' % (j + 1, x['human'], x['ai']) for j, x in enumerate(B))
    for _ in range(3):
        try: J = json.loads(re.search(r'\{.*\}', c.ask('claude-haiku-5-5', p), re.S).group(0)); return {B[int(k) - 1]['id']: v for k, v in J.items()}
        except Exception as e: err = e
    print('lost', i, repr(err)[:100], flush=True); return {}
R = {}
with cf.ThreadPoolExecutor(th) as ex: [R.update(r) for r in ex.map(one, range(0, len(L), n))]
json.dump(R, open(sys.argv[2], 'w'), ensure_ascii=False); q = lambda f: [len(v.get(f) or []) for v in R.values()]
print(len(R), 'of', len(L), {f: '%.1f (none in %d)' % (st.mean(q(f)), sum(x == 0 for x in q(f))) for f in ('hard', 'soft', 'added', 'wrong')}, 'good (hard<=1, added<=1, wrong 0):', sum(len(v.get('hard') or []) <= 1 and len(v.get('added') or []) <= 1 and not v.get('wrong') for v in R.values()))
