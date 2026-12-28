# keeps the writer loaded and writes whatever lies in q/.   python desk.py MODEL
import json, os, glob, sys, time
from vllm import LLM, SamplingParams
if __name__ == '__main__':
    m = LLM(sys.argv[1], dtype='bfloat16', gpu_memory_utilization=.9, max_model_len=6000, seed=24); print('DESK OPEN', flush=True); open('job.log', 'a').write('JOB READY\n')
    while not os.path.exists('q/STOP'):
        for f in sorted(glob.glob('q/*.json')):
            n = os.path.basename(f)[:-5]
            if os.path.exists('q/%s.done' % n): continue
            D = json.load(open(f)); N = D.pop('_n', 8); TP, TT, MP = D.pop('_top_p', .95), D.pop('_t', 1.0), D.pop('_min_p', 0.0); K = list(D); R = m.generate([D[k] for k in K], SamplingParams(n=N, temperature=TT, top_p=TP, min_p=MP, max_tokens=2600, stop=['</target_text>'], seed=24), use_tqdm=False)
            json.dump({k: [dict(t=c.text.strip(), ended=c.finish_reason == 'stop') for c in r.outputs] for k, r in zip(K, R)}, open('out/texts/x.part', 'w'), ensure_ascii=False); os.rename('out/texts/x.part', 'out/texts/%s.json' % n); open('q/%s.done' % n, 'w').write('done'); print('WRITTEN', n, len(K), 'x', N, flush=True)
        time.sleep(2)
