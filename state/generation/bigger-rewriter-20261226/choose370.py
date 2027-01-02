# PLAN-TASTE.md, part 12 (free): among the twelve truest tries of each text the one that is also easiest to follow and says least that is wrong: faults + 2 x serious + places where a first reader stumbles.   python3 choose370.py
import concurrent.futures as cf, hashlib, json, re, statistics as st, sys
sys.argv = ['x', 'x']; src = open('loopt.py').read(); exec(src[:src.index("if sys.argv[1] == 'serious'")]); READ = re.search(r'Q = """(.*?)"""', open('reader170.py').read(), re.S)[1]
X = J('/mnt/hdd/home/joel/claude-train/run350/out/texts/gen350.json'); V = J('facts350.json'); n = lambda v: sum(len(v[z]) for z in ('new', 'changed', 'missing'))
def stumbles(t):
    for _ in range(3):
        try: return len([e for e in json.loads(re.search(r'\[.*\]', cc.ask(SON, READ % t), re.S)[0], strict=False) if e.get('quote')])
        except Exception: pass
    return 15
Q = []
for d in X:
    L = sorted((n(v), int(k.split('#')[1])) for k, v in V.items() if v and k.startswith(d + '#'))[:12]
    Q += [(d, i, a, re.sub(r'\n{3,}', '\n\n', X[d][i]['t']).strip()) for a, i in L]
with cf.ThreadPoolExecutor(8) as e: R = list(e.map(lambda q: (q, len([y for y in serious(q[0], q[3]) if y != 'no answer']), stumbles(q[3])), Q))
C = {}; A = []; B = []
for d in X:
    L = sorted(((q[2] + 2 * s + u, q[2], s, u, q[1], q[3]) for q, s, u in R if q[0] == d)); one = min((z for z in L), key=lambda z: (z[1], z[4])); A.append(one[1:4]); B.append(L[0][1:4]); C['c|' + d] = dict(text=L[0][5], sha256=hashlib.sha256(L[0][5].encode()).hexdigest())
    print(d, 'the truest: faults %d, serious %d, stumbles %d' % one[1:4], '| chosen: try %d, faults %d, serious %d, stumbles %d' % (L[0][4], *L[0][1:4]), '| stumbles of the twelve', sorted(z[3] for z in L), flush=True)
for nm, L in (('truest', A), ('chosen', B)): print(nm, 'faults %.1f, serious %.1f, stumbles %.1f' % tuple(st.mean(z) for z in zip(*L)))
json.dump(C, open('checks370.json', 'w'), ensure_ascii=False, indent=0); print('READY 370')
