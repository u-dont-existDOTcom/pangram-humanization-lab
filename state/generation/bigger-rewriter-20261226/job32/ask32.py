# questions to the open model.   python ask32.py MODELDIR IN.json OUT.json N [effort]     IN: {key: prompt}
import json, sys
from vllm import LLM, SamplingParams
if __name__ == '__main__':
    D = json.load(open(sys.argv[2])); K = list(D); n = int(sys.argv[4]); m = LLM(sys.argv[1], gpu_memory_utilization=.92, max_model_len=16000, seed=32, max_num_seqs=64)
    R = m.chat([[dict(role='user', content=D[k])] for k in K], SamplingParams(n=n, temperature=.7, top_p=.95, max_tokens=9000, seed=32), use_tqdm=False, chat_template_kwargs={'reasoning_effort': sys.argv[5] if len(sys.argv) > 5 else 'medium'})
    json.dump({k: [o.text.split('assistantfinal')[-1] for o in r.outputs] for k, r in zip(K, R)}, open(sys.argv[3], 'w'), ensure_ascii=False); print('ANSWERED', len(K), 'x', n, flush=True)
