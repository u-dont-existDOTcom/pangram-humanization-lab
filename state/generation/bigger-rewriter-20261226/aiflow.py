# AI versions that also MOVE like a model's article: the sentences of the faithful AI version are sorted by theme into a model's outline (numbers only, so nothing can get lost), then every new paragraph is written out alone.
#   python aiflow.py plan IN.jsonl PLAN.jsonl N        (gpt-oss-20b)     python aiflow.py write PLAN.jsonl OUT.jsonl     (Gemma 12B)
import json, os, random, re, sys
_a = sys.argv; sys.argv = ['x', 'none', '0']; import genlocal; sys.argv = _a
PLAN = """Below are the numbered sentences of an article, in no useful order. You are to write this article from scratch and need an outline. Sort the sentences by theme the way you find most logical: the general statement or thesis first, then one theme a paragraph, the other side or limits near the end, a conclusion last. The order below must not shape yours; bring together what belongs together. In stories and step-by-step instructions keep what must follow in time.
Every number must appear exactly once. {k} to {m} paragraphs. Reply with JSON only: a list of paragraphs, each a list of sentence numbers in the order you want them, for example [[4,1],[7,2,9],[3,8],[5,6]].

{t}"""
WR = """Below are the points for one paragraph ({pos}) of an article on this subject: {s}
{prev}Write the paragraph the way you normally write: lead into its theme, connect the points with your own transitions, your own wording. About {w} words, not longer than the points together: no sentence that only comments, praises, sums up or explains what a point means. Every claim, number, name, condition, quotation and opinion below must be in it with the same degree of certainty and from the same point of view (keep I or we); add nothing else, no new facts, examples or remarks. If two points clearly don't belong in one paragraph, make two. Reply with the text only.

{t}"""
w = lambda s: len(s.split()); JL = lambda f: [json.loads(l) for l in open(f)]
def sents(t): return [s.strip() for p in t.split('\n\n') for s in re.split(r'(?<=[.!?]["”\')])\s+(?=["“A-Z])|(?<=[.!?])\s+(?=["“A-Z])', p.strip()) if s.strip()]
def run(mod, P, mx, temp, eff=None):
    from vllm import LLM, SamplingParams
    genlocal.mod = mod; m = LLM(mod, gpu_memory_utilization=.92, max_model_len=12000, seed=5, **({'limit_mm_per_prompt': {'image': 0}} if 'gemma' in mod else {}))
    return [x.outputs[0].text for x in m.chat([[dict(role='user', content=p)] for p in P], SamplingParams(temperature=temp, top_p=.95, max_tokens=mx, seed=5), use_tqdm=False, **({'chat_template_kwargs': {'reasoning_effort': eff}} if eff else {}))]
if sys.argv[1] == 'plan':
    R = JL(sys.argv[2]); N = int(sys.argv[4]); random.Random(9).shuffle(R); R = R[:N] if N else R; P = []; Q = []
    for r in R:
        S = sents(r['ai']); n = len(S)
        if n < 8: continue
        o = list(range(n)); random.Random(r['id']).shuffle(o); r['S'] = [S[i] for i in o]; r['o'] = o; Q.append(r); P.append(PLAN.format(k=max(4, n // 6), m=max(5, n // 3), t='\n'.join('%d. %s' % (i + 1, s) for i, s in enumerate(r['S']))))
    # in portions, saved as it goes: the first run gave nothing back for forty minutes
    import time; from vllm import LLM, SamplingParams
    m = LLM('openai/gpt-oss-20b', gpu_memory_utilization=.92, max_model_len=12000, seed=5, max_num_seqs=512); ok = 0; inv = []; t0 = time.time(); f = open(sys.argv[3], 'w'); tk = 0
    for z0 in range(0, len(P), 600):
        Z = m.chat([[dict(role='user', content=p)] for p in P[z0:z0 + 600]], SamplingParams(temperature=.3, top_p=.95, max_tokens=4000, seed=5), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'low'}); tk += sum(len(x.outputs[0].token_ids) for x in Z)
        for r, t in zip(Q[z0:z0 + 600], [x.outputs[0].text for x in Z]):
            t = t.split('assistantfinal', 1)[-1]; g = re.search(r'\[\s*\[.*\]\s*\]', t, re.S)
            try: L = json.loads(g.group(0))
            except Exception: continue
            n = len(r['S']); seen = set(); G = []
            for p in L:
                q = [int(i) for i in p if str(i).isdigit() and 1 <= int(i) <= n and not (int(i) in seen or seen.add(int(i)))]
                if q: G.append(q)
            miss = [i for i in range(1, n + 1) if i not in seen]
            if len(miss) > .15 * n or len(G) < 3: continue
            for i in miss: G[-2].append(i)
            z = [r['o'][i - 1] for p in G for i in p]; inv.append(sum(z[a] > z[b] for a in range(n) for b in range(a + 1, n)) / (n * (n - 1) / 2)); ok += 1
            f.write(json.dumps(dict(id=r['id'], human=r['human'], ai0=r['ai'], groups=[[r['S'][i - 1] for i in p] for p in G], turned=round(inv[-1], 2)), ensure_ascii=False) + '\n')
        f.flush(); print('portion', z0, 'good so far', ok, 'tokens', tk, 'seconds %.0f' % (time.time() - t0), flush=True)
    f.close()
    print('PLANNED', ok, 'of', len(R), 'pairs of sentences turned round, mean %.2f' % (sum(inv) / max(1, len(inv))), flush=True)
else:
    # short names for the subject and the paragraphs, so that no sentence of another paragraph is in the prompt (Gemma repeated them)
    from vllm import LLM, SamplingParams
    mod = 'unsloth/gemma-3-12b-it'; genlocal.mod = mod; m = LLM(mod, gpu_memory_utilization=.92, max_model_len=8192, seed=5, limit_mm_per_prompt={'image': 0})
    def ask(P, mx, temp): return [x.outputs[0].text for x in m.chat([[dict(role='user', content=p)] for p in P], SamplingParams(temperature=temp, top_p=.95, max_tokens=mx, seed=5), use_tqdm=False)]
    R = JL(sys.argv[2]); P = []; K = []
    NM = "What is this about? Answer with a plain noun phrase of three to eight words, no full stop, nothing else.\n\n"
    short = lambda t: ' '.join(t.strip().strip('."*').split()[:12])
    T = [short(t) for t in ask([NM + ' '.join(r['human'].split()[:900]) for r in R], 30, 0)]
    G = [(a, j) for a, r in enumerate(R) for j in range(len(r['groups']))]; H = dict(zip(G, [short(t) for t in ask([NM + ' '.join(R[a]['groups'][j]) for a, j in G], 30, 0)]))
    for a, r in enumerate(R):
        for j, g in enumerate(r['groups']):
            pos = 'the opening' if j == 0 else 'the last one, the conclusion' if j == len(r['groups']) - 1 else 'number %d of %d' % (j + 1, len(r['groups']))
            P.append(WR.format(w=max(20, round(sum(map(w, g)) * 1.1 / 5) * 5), pos=pos, s=T[a], prev='' if j == 0 else 'The paragraph before is about: %s\n' % H[a, j - 1], t='\n'.join('- ' + x for x in g))); K.append(r['id'])
    X = ask(P, 1500, .7); O = {}
    for k, t in zip(K, X): O.setdefault(k, []).append(genlocal.tidy(t))
    # Joel, 26 Dec 21:59: a model's article also says things twice from slightly different angles; keeping facts must not mean keeping that. So most AI versions get repeats that say nothing new, and the person's side teaches to say it once.
    B = "Every word of it must follow from the text below: no new fact, number, name, example, reason, advice or opinion. Keep the point of view (I or we). Reply with that text only.\n\n"
    J = []; rnd = random.Random(26)
    for a, r in enumerate(R):
        o = O[r['id']]; r['rep'] = 0
        if rnd.random() < .3 or len(o) < 3: continue
        body = '\n\n'.join(o)[:9000]
        if rnd.random() < .4: J.append((a, 'open', 0, 'Write the two or three general sentences with which such an article opens before it gets to anything concrete: they announce its subject and message. ' + B + body))
        if rnd.random() < .6: J.append((a, 'end', 0, 'Write the concluding paragraph for this article, three to five sentences that sum up its main points again in other words. ' + B + body))
        for j in range(len(o)):
            if rnd.random() < .35: J.append((a, 'close', j, 'Write one sentence that closes this paragraph by saying its main point again in other, more general words. ' + B + o[j]))
        for j in rnd.sample(range(len(o) - 1), min(len(o) - 1, rnd.choice([0, 1, 1, 2]))): J.append((a, 'angle', j, 'Write a short paragraph of two to four sentences that makes the main point of this paragraph once more from a slightly different angle, as it could stand further down in the same article, in other words. ' + B + o[j]))
    Y = ask([q[3] for q in J], 400, .8); D = {}
    for (a, kind, j, _), t in zip(J, Y): D.setdefault(a, []).append((kind, j, ' '.join(genlocal.tidy(t).split())))
    for a, L in D.items():
        o = O[R[a]['id']]; q = [[x] for x in o]; R[a]['rep'] = len(L)
        for kind, j, t in L:
            if kind == 'close': q[j][0] = q[j][0].rstrip() + ' ' + t
        for kind, j, t in L:
            if kind == 'angle': q[min(len(q) - 1, j + rnd.choice([1, 2, 3]))].append(t)
        z = [x for y in q for x in y]; z = [t for kind, j, t in L if kind == 'open'] + z + [t for kind, j, t in L if kind == 'end']; O[R[a]['id']] = z
    def rep(t):   # share of seven-word runs that come twice
        z = re.findall(r"\w+", t.lower()); q = [tuple(z[i:i + 7]) for i in range(len(z) - 6)]; return 1 - len(set(q)) / max(1, len(q))
    with open(sys.argv[3], 'w') as f:
        for r in R: f.write(json.dumps(dict(id=r['id'], human=r['human'], ai='\n\n'.join(O[r['id']]), way='flow', writer='gemma', rep=r['rep'], turned=r['turned'], twice=round(rep(' '.join(O[r['id']])), 3)), ensure_ascii=False) + '\n')
    print('WROTE', len(R), 'words %.0f against %.0f, said twice %.3f (persons %.3f)' % (sum(w(' '.join(O[r['id']])) for r in R) / len(R), sum(w(r['human']) for r in R) / len(R), sum(rep(' '.join(O[r['id']])) for r in R) / len(R), sum(rep(r['human']) for r in R) / len(R)), flush=True)
