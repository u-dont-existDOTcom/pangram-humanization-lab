# the bare notes of finished tries, for the detector that reads notes.   python notes9.py OUT.json FILE.json ...   (FILE: {key:[{"t":..}]})
import json, sys
from notes7 import P, parse, MOD
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    T = {'%s#%d' % (k, i): x['t'] for f in sys.argv[2:] for k, v in json.load(open(f)).items() for i, x in enumerate(v)}; K = list(T); m = LLM(MOD, gpu_memory_utilization=.88, max_model_len=8192, seed=5)
    X = m.chat([[dict(role='user', content=P % T[k][:16000])] for k in K], SamplingParams(temperature=.3, top_p=.95, max_tokens=3500, seed=5), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'low'}); O = {}; F = {}
    for k, r in zip(K, X):
        q, N = parse(r.outputs[0].text)
        if len(N) >= 5: O[k] = '\n'.join(s for _, s in N); F[k] = N
    json.dump(O, open(sys.argv[1], 'w'), ensure_ascii=False); json.dump(F, open('out/texts/kinds-' + sys.argv[1], 'w'), ensure_ascii=False); print('NOTES', len(O), 'of', len(K), flush=True)
