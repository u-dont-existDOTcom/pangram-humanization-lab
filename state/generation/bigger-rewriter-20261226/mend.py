# Gemma mends its own AI versions from Claude's list of differences (Claude writes nothing into a training text)
import json, sys
_a = sys.argv; sys.argv = ['x', 'none', '0']; import genlocal; sys.argv = _a
from vllm import LLM, SamplingParams
mod = 'unsloth/gemma-3-12b-it'; genlocal.mod = mod; m = LLM(mod, gpu_memory_utilization=.92, max_model_len=8192, seed=5, limit_mm_per_prompt={'image': 0}); R = [json.loads(l) for l in open(sys.argv[1])]
def P(r):
    s = ''
    if r['missing']: s += 'These claims are missing. Put each one, exactly in this sense, into the sentence or paragraph where it belongs:\n' + ''.join('- %s\n' % x for x in r['missing']) + '\n'
    if r['changed']: s += 'These claims came out differently. A is how it must be, B is what the article says now. Change the article to A:\n' + ''.join('- %s\n' % x for x in r['changed']) + '\n'
    if r['added']: s += 'These things were invented. Take them out:\n' + ''.join('- %s\n' % x for x in r['added']) + '\n'
    return 'Below is an article and a list of corrections.\n\n' + s + 'Make only these corrections. Everything else stays word for word, with the same paragraphs, repetitions included; add nothing of your own. Reply with the corrected article only.\n\nARTICLE\n' + r['ai']
X = m.chat([[dict(role='user', content=P(r))] for r in R], SamplingParams(temperature=.3, top_p=.95, max_tokens=3500, seed=5), use_tqdm=False); n = 0
with open(sys.argv[2], 'w') as f:
    for r, x in zip(R, X):
        t = genlocal.tidy(x.outputs[0].text); q = len(t.split()) / len(r['ai'].split())
        if x.outputs[0].finish_reason == 'stop' and .7 < q < 1.5: f.write(json.dumps(dict(id=r['id'], human=r['human'], ai=t, way='flow', writer='gemma', turned=r['turned'], rep=r['rep']), ensure_ascii=False) + '\n'); n += 1
print('MENDED', n, 'of', len(R), flush=True)
