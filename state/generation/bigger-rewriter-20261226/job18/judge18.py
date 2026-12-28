# the open model as editor and checker: rates the tries our detector likes best, lists what is wrong in the best ones and repairs them, change by change.   python judge18.py MODELDIR
import json, os, re, collections
from mend13 import P as MP, C as MC, split, apply
D = json.load(open('drafts18.json')); NO = json.load(open('notes18.json')); O = json.load(open('out/texts/n16x.json')); W = json.load(open('out/texts/w16-n16x.json')); w = lambda t: max(1, len(t.split())); C = collections.defaultdict(list); fin = lambda t: t.split('assistantfinal')[-1]
for k, v in O.items():
    d = k.split('|', 1)[1]
    for i, x in enumerate(v):
        r = w(x['t']) / w(D[d])
        if x['ended'] and (os.environ.get('DRY') or .6 <= r <= 1.6): C[d].append((W['%s#%d' % (k, i)][0], '%s#%d' % (k, i), x['t']))
R1 = """DRAFT is what an author wrote. ARTICLE was written from its points by somebody else. You are the editor who decides whether it could be published. Read it sentence by sentence and reply with these lines only:
clear: 1 to 10 (10: every sentence makes sense, the order is easy to follow, a reader learns what the draft wanted to say; 5: understandable, with muddled or pointless places; 1: a mess)
SENSELESS: then one line for each sentence that makes no sense, contradicts another or says nothing
UNSAFE: then one line for each piece of advice that could hurt somebody or cost money if followed as written, also where a word is the wrong way round
WRONG: then one line for each statement that contradicts DRAFT, with what DRAFT says
INVENTED: then one line for each person, byline, organization, quote, study, figure, place, event or own experience that DRAFT doesn't have
MISSING: then one line for each condition, warning, step or figure of DRAFT that a reader would miss
Write "- none" under a heading that has nothing.

DRAFT
%s

ARTICLE
%s"""
def read(t):
    t = fin(t); c = re.search(r'clear\W+(\d+)', t, re.I); Z = dict(clear=int(c[1]) if c else 0); cur = None
    for l in t.split('\n'):
        m = re.match(r'\W*(SENSELESS|UNSAFE|WRONG|INVENTED|MISSING)\b', l)
        if m: cur = m[1].lower(); Z.setdefault(cur, []); l = l.split(':', 1)[-1]
        l = l.strip(' -*\t')
        if cur and len(l) > 6 and l.lower().strip('.') not in ('none', 'nothing'): Z[cur].append(l)
    return Z
score = lambda z: z['clear'] - .7 * len(z.get('senseless', [])) - 2 * len(z.get('unsafe', [])) - .7 * len(z.get('wrong', [])) - .5 * len(z.get('invented', [])) - .15 * len(z.get('missing', []))
if __name__ == '__main__':
    import sys
    from vllm import LLM, SamplingParams
    m = LLM(sys.argv[1], gpu_memory_utilization=.92, max_model_len=16000, seed=18, max_num_seqs=64); J = [(d, k, t, s) for d, c in C.items() for s, k, t in sorted(c, reverse=True)[:10]]; ask = lambda L, n, t: m.chat([[dict(role='user', content=x)] for x in L], SamplingParams(n=n, temperature=t, top_p=.95, max_tokens=7000, seed=18), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'medium'})
    A = {k: dict(read(r.outputs[0].text), w16=s) for (d, k, t, s), r in zip(J, ask([R1 % (D[d], t) for d, k, t, s in J], 1, .3))}; json.dump(A, open('out/texts/judged18.json', 'w'), ensure_ascii=False); print('JUDGED', len(A), 'read', sum(z['clear'] > 0 for z in A.values()), flush=True)
    best = [x for d in C for x in sorted([x for x in J if x[0] == d], key=lambda x: -(score(A[x[1]]) + .5 * min(4, x[3])))[:2]]; li = lambda x: '\n'.join('- ' + z for z in x or []) or '- nothing'; num = lambda t: '\n'.join('[%d] %s' % (i, s[0]) for i, s in enumerate(split(t), 1)); M = {}
    for (d, k, t, s), r in zip(best, ask([MP % (MC, '', '\n'.join('- ' + z for z in NO[d]), num(t), li(A[k].get('wrong', []) + A[k].get('unsafe', []) + A[k].get('senseless', [])), li(A[k].get('invented')), '') for d, k, t, s in best], 4, .7)):
        for i, o in enumerate(r.outputs):
            q = re.search(r'\[\s*(\{.*\})?\s*\]', fin(o.text), re.S)
            try: E = json.loads(q.group(0)); assert isinstance(E, list)
            except Exception: continue
            n, log = apply(t, [e for e in E if isinstance(e, dict)]); M['fixed|%s~%d' % (k, i)] = dict(text=n, log=log)
    json.dump(M, open('out/texts/fixed18.json', 'w'), ensure_ascii=False); json.dump({k: x['text'] for k, x in M.items()}, open('fixed.json', 'w'), ensure_ascii=False); print('REPAIRED', len(M), 'of', len(best) * 4, flush=True)
