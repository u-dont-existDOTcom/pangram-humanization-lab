# rewrites with vLLM: python gen.py MODELDIR IN.json OUT.json N [seed]      IN {key:text}   OUT {key:[{"t":text,"ended":bool}]}
import json, sys
from vllm import LLM, SamplingParams
if __name__ == '__main__':
    mod, i, o, n = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]); seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    D = json.load(open(i)); K = list(D)
    pass
    m = LLM(mod, dtype='bfloat16', gpu_memory_utilization=.88, max_model_len=4096, seed=seed); tok = m.get_tokenizer()
    P = ['<source_text>\n%s\n</source_text>\n\n<target_text>\n' % D[k].strip() for k in K]
    S = [SamplingParams(n=n, temperature=float(__import__('os').environ.get('TEMP', '1.0')), top_p=float(__import__('os').environ.get('TOP_P', '.95')), max_tokens=int(len(tok(D[k])['input_ids']) * 1.7) + 60, stop=['</target_text>'], seed=seed) for k in K]
    R = m.generate(P, S, use_tqdm=False); json.dump({k: [dict(t=c.text.strip(), ended=c.finish_reason == 'stop') for c in r.outputs] for k, r in zip(K, R)}, open(o, 'w'), ensure_ascii=False); print('WRITTEN', o, len(K), 'x', n, flush=True)
