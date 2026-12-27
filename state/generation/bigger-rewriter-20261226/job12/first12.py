# the big open model, loaded once: writes six drafts the way an assistant does, and repairs the texts that read Human, change by change
import json, os, re, sys
from mend12 import P, A, B, apply
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    m = LLM(sys.argv[1], gpu_memory_utilization=.92, max_model_len=16000, seed=5, max_num_seqs=64); R = json.load(open('requests.json')); K = list(R)
    X = m.chat([[dict(role='user', content=R[k])] for k in K], SamplingParams(temperature=1.0, top_p=1.0, max_tokens=5000, seed=5), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'low'}); json.dump({k: x.outputs[0].text.split('assistantfinal')[-1].strip() for k, x in zip(K, X)}, open('out/texts/drafts12.json', 'w'), ensure_ascii=False); print('DRAFTS', len(K), [len(x.outputs[0].text.split()) for x in X], flush=True)
    I = json.load(open('mend-in.json')); J = [(k, v) for k in I if I[k].get('lists') for v in 'ab']; li = lambda x: '\n'.join('- ' + str(z) for z in x or []) or '- nothing'; n = 4; O = {}; bad = 0
    M = [[dict(role='user', content=P % (A if v == 'a' else B, I[k]['draft'], I[k]['text'], li(I[k]['lists'].get('wrong')), li(I[k]['lists'].get('facts added')), '\nMISSING\n' + li(I[k]['lists'].get('missing')) if v == 'b' else ''))] for k, v in J]
    for (k, v), r in zip(J, m.chat(M, SamplingParams(n=n, temperature=.7, top_p=.95, max_tokens=9000, seed=5), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'medium'})):
        for i, o in enumerate(r.outputs):
            s = re.search(r'\[.*\]', o.text.split('assistantfinal')[-1], re.S)
            try: E = json.loads(s.group(0)); assert isinstance(E, list)
            except Exception: bad += 1; continue
            new, log = apply(I[k]['text'], [e for e in E if isinstance(e, dict)]); O['mend%s|%s~%d' % (v, k, i)] = dict(text=new, log=log)
    json.dump(O, open('out/texts/mend12.json', 'w'), ensure_ascii=False); json.dump({k: x['text'] for k, x in O.items()}, open('d12.json', 'w'), ensure_ascii=False); print('MENDED', len(O), 'of', len(J) * n, 'unreadable', bad, 'changes', sum(len(x['log']) for x in O.values()), 'not found', sum(not e['applied'] for x in O.values() for e in x['log']), flush=True)
