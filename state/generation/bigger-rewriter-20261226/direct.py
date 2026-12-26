# the AI side straight from the person's text, without notes in between.   python direct.py MODEL OUT N WAYS...      ways: d1 the whole text at once, d2 piece by piece (at most about 200 words a piece)
import json, os, random, re, sys
_a = sys.argv; sys.argv = ['x', 'none', '0']; import genlocal; sys.argv = _a
D = """Below is {what}. Write your own version of it for the same readers, the way you normally write: your own sentences, your own wording and transitions, the points in whatever order within a paragraph reads best to you.
Every claim, number, name, date, condition, reason, example and opinion of the original must be in it, with the same degree of certainty and from the same point of view (if the writer says I or we, keep that). Quotations stay word for word. Add nothing: no explanations, examples, conclusions or remarks of your own.
About {w} words, plain paragraphs, no headings, no lists. Reply with the text only.

{t}"""
w = lambda s: len(s.split()); mod, out, N, ways = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4:]; H = [json.loads(l) for l in open('people2.jsonl')]; random.Random(77).shuffle(H); H = H[:N] if N else H
def pieces(t):
    P = [p for p in t.split('\n\n') if p.strip()]; c = []; L = []
    for p in P:
        if c and sum(map(w, c)) + w(p) > 200: L.append('\n\n'.join(c)); c = []
        c.append(p)
    if c: L.append('\n\n'.join(c)) if not L or sum(map(w, c)) >= 50 else L.__setitem__(-1, L[-1] + '\n\n' + '\n\n'.join(c))
    return L
from vllm import LLM, SamplingParams
genlocal.mod = mod; kw = {'enable_thinking': False} if 'Qwen3' in mod else {'reasoning_effort': os.environ.get('EFF', 'low')} if 'gpt-oss' in mod else None
m = LLM(mod, gpu_memory_utilization=float(os.environ.get('GPU', '.65')), max_model_len=8192, seed=5, **({'limit_mm_per_prompt': {'image': 0}} if 'gemma' in mod else {})); O = []
for way in ways:
    Q = [(x['id'], i, t) for x in H for i, t in enumerate([x['human']] if way == 'd1' else pieces(x['human']))]
    X = m.chat([[dict(role='user', content=D.format(what='a text' if way == 'd1' else 'a part of a longer text', w=max(20, round(w(t) / 10) * 10), t=t))] for _, _, t in Q], SamplingParams(temperature=.7, top_p=.95, max_tokens=4000, seed=5), use_tqdm=False, **({'chat_template_kwargs': kw} if kw else {})); R = {}
    for (i, k, _), x in zip(Q, X): R.setdefault(i, []).append(genlocal.tidy(x.outputs[0].text) if x.outputs[0].finish_reason == 'stop' else '')
    O += [dict(id=x['id'], human=x['human'], ai='\n\n'.join(R[x['id']]), way=way, writer=mod) for x in H if all(R[x['id']])]
open(out, 'w').write(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in O)); print('WROTE', out, len(O), flush=True)
