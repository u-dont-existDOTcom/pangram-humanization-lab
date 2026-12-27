# goes on writing from a beginning that reads Human.   python cont14.py MODEL cont-in.json OUT.json N
import json, sys
from vllm import LLM, SamplingParams
if __name__ == '__main__':
    D = json.load(open(sys.argv[2])); K = list(D); n = int(sys.argv[4]); m = LLM(sys.argv[1], dtype='bfloat16', gpu_memory_utilization=.88, max_model_len=5000, seed=7)
    R = m.generate([D[k]['prompt'] + D[k]['prefix'] for k in K], SamplingParams(n=n, temperature=1.0, top_p=.95, max_tokens=1800, stop=['</target_text>'], seed=7), use_tqdm=False)
    json.dump({k: [dict(t=(D[k]['prefix'] + c.text).strip(), ended=c.finish_reason == 'stop', added=len(c.text.split())) for c in r.outputs] for k, r in zip(K, R)}, open(sys.argv[3], 'w'), ensure_ascii=False); print('WENT ON', sys.argv[3], len(K), 'x', n, flush=True)
