# among the tries our detector likes best, which one is clear, safe and close to the draft? (Claude Haiku on the plan, 4 tries a call)   python3 clear.py rate OUT.json | python3 clear.py pick OUT.json CHECKS.json
import concurrent.futures as cf, json, re, sys, collections, hashlib, statistics as st, random
T = '/mnt/hdd/home/joel/claude-train/run12/out/texts/'; R = '../repo/state/generation/bigger-rewriter-20261226/'; J = lambda f: json.load(open(f)); w = lambda t: max(1, len(t.split())); O = J(T + 'fresh12.json'); W = J(T + 'w8-fresh12.json'); D = J(T + 'drafts-all.json'); C = collections.defaultdict(list)
for k, v in O.items():
    d = k.split('|')[-1]
    for i, x in enumerate(v):
        r = w(x['t']) / w(D[d])
        if x['ended'] and .6 <= r <= 1.6: C[d].append((W['%s#%d' % (k, i)][0], '%s#%d' % (k, i), x['t'], r))
C = {d: sorted(c, reverse=True)[:20] for d, c in C.items()}; first = {v['sha256'] for v in J(R + 'checks58.json').values()}; sha = lambda t: hashlib.sha256(t.encode()).hexdigest()
for d in C:   # the one read first is rated too, for comparison
    for k, v in J(R + 'checks58.json').items():
        if d in k and v['sha256'] not in {sha(x[2]) for x in C[d]}: q = k.split('|', 1)[1]; C[d].append((W[q][0], q, v['text'], w(v['text']) / w(D[d])))
P = """DRAFT is what an author wrote. Below it are {n} articles written from its points by somebody else. You are the editor who decides which of them could be published. Read each one as a careful reader would, sentence by sentence, and give for each:
"clear": 1 to 10. 10: every sentence makes sense, the order is easy to follow, a reader learns what the draft wanted to say. 5: understandable, with muddled or pointless places. 1: a mess.
"senseless": how many sentences make no sense, contradict each other or say nothing
"unsafe": how many pieces of advice could hurt somebody or cost them money if followed as written (also where a word is the wrong way round)
"wrong": how many statements contradict DRAFT
"invented": how many people, bylines, organizations, quotes, studies, figures, places or events DRAFT doesn't have
"own": how many sentences in which the writer tells of a life, a job or experiences of their own that DRAFT doesn't have
"missing": how many important points of DRAFT are left out
"worst": the worst place, quoted in under 20 words
Reply with JSON only: {{"1":{{"clear":0,"senseless":0,"unsafe":0,"wrong":0,"invented":0,"own":0,"missing":0,"worst":""}},"2":...}}

DRAFT
{d}
"""
def one(j):
    import ccheck as c
    d, B = j; p = P.format(n=len(B), d=D[d]) + ''.join('\n=== ARTICLE %d ===\n%s\n' % (i + 1, x[2]) for i, x in enumerate(B))
    for _ in range(3):
        try: Z = json.loads(re.search(r'\{.*\}', c.ask('claude-haiku-5-5', p), re.S).group(0)); return {B[int(q) - 1][1]: v for q, v in Z.items()}
        except Exception as e: err = e
    print('lost', repr(err)[:100]); return {}
score = lambda z: z['clear'] - z['senseless'] * .7 - 2 * z['unsafe'] - .7 * z['wrong'] - .7 * z['invented'] - .4 * z['own'] - .15 * z['missing']
if __name__ == '__main__':
    if sys.argv[1] == 'rate':
        g = random.Random(3); Q = []
        for d, c in C.items(): c = c[:]; g.shuffle(c); Q += [(d, c[i:i + 4]) for i in range(0, len(c), 4)]
        A = {}
        with cf.ThreadPoolExecutor(8) as ex: [A.update(r) for r in ex.map(one, Q)]
        json.dump(A, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0); print('rated', len(A), 'of', sum(map(len, C.values())))
    else:
        A = J(sys.argv[2]); N = {}; f = ('clear', 'senseless', 'unsafe', 'wrong', 'invented', 'own', 'missing'); base = []; new = []
        done = {v['sha256'] for n in (58, 65, 67, 70) for v in J(R + 'checks%d.json' % n).values()}; rk = lambda x: [sorted(x).index(v) for v in x]
        print('detector against editor over all: %.2f' % st.correlation(rk([x[0] for c in C.values() for x in c if x[1] in A]), rk([score(A[x[1]]) for c in C.values() for x in c if x[1] in A])))
        for d, c in sorted(C.items()):
            c = [x for x in c if x[1] in A]; b = [x for x in c if sha(x[2]) in first]; base += [A[x[1]] for x in b]; like = [x for x in c if x[0] > -.5 and sha(x[2]) not in done]; like = like if len(like) >= 4 else [x for x in c if sha(x[2]) not in done][:8]
            z = max(like, key=lambda x: score(A[x[1]]) + .3 * min(x[0], 2)); new.append(A[z[1]]); N['clear|' + z[1]] = dict(text=z[2], sha256=sha(z[2]))
            show = lambda x: 'w8 %.1f x%.2f ' % (x[0], x[3]) + ' '.join('%s %s' % (q, A[x[1]][q]) for q in f); print(d, 'among', len(like), '| read first:', show(b[0]) if b else '-', '\n     now', z[1], show(z), '| worst:', A[z[1]]['worst'][:90])
        for n, L in (('read first', base), ('chosen now', new)): print(n, ' '.join('%s %.1f' % (q, st.mean(x[q] for x in L)) for q in f))
        json.dump(N, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); print(len(N), sum(w(x['text']) for x in N.values()))
