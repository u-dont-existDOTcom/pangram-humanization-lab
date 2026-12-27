# what a text written from notes adds, loses and gets wrong against the draft, by kind (Claude Haiku, 4 a call).   python3 addmiss.py CHECKS.json SRC.json OUT.json
import concurrent.futures as cf, json, re, sys, statistics as st, collections, ccheck as c
C = json.load(open(sys.argv[1])); S = json.load(open(sys.argv[2])); K = list(C)
P = """Below are {n} pairs. A is a draft, B an article written from its points. For every pair list in short lines:
"missing": points, steps, figures, names, conditions or warnings of A that B doesn't have
"wrong": things B says differently from A or against it
"facts added": checkable facts, figures, names, studies, events or experiences in B that aren't in A
"reasons added": explanations, consequences or general advice in B that aren't in A but that most readers would accept
"asides added": jokes, images, questions to the reader, examples in B that aren't in A
Reply with JSON only: {{"1":{{"missing":[],"wrong":[],"facts added":[],"reasons added":[],"asides added":[]}},"2":...}}
"""
def one(B):
    p = P.format(n=len(B)) + ''.join('\n=== PAIR %d ===\nA\n%s\n\nB\n%s\n' % (j + 1, S[k.split('#')[0]], C[k]['text']) for j, k in enumerate(B))
    for _ in range(3):
        try: J = json.loads(re.search(r'\{.*\}', c.ask('claude-haiku-5-5', p), re.S).group(0)); return {B[int(q) - 1]: v for q, v in J.items()}
        except Exception as e: err = e
    print('lost', repr(err)[:100]); return {}
R = {}
with cf.ThreadPoolExecutor(8) as ex: [R.update(r) for r in ex.map(one, [K[i:i + 4] for i in range(0, len(K), 4)])]
json.dump(R, open(sys.argv[3], 'w'), ensure_ascii=False, indent=1); G = collections.defaultdict(list); [G['|'.join(k.split('|')[:2])].append(v) for k, v in R.items()]
for g, V in G.items(): print(g, len(V), {f: '%.1f' % st.mean(len(v.get(f) or []) for v in V) for f in ('missing', 'wrong', 'facts added', 'reasons added', 'asides added')})
for k in list(R)[:3]: print(k, {f: v[:4] for f, v in R[k].items()})
