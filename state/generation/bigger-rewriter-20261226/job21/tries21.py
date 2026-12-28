# ten tries for each prompt, in portions; between two portions it serves beginnings that wait in q2/ (same form as cont14).   python tries21.py MODEL gen21.json OUT.jsonl N
import json, sys, os, glob, time
from vllm import LLM, SamplingParams
def serve(m):
    for f in sorted(glob.glob('q2/*.json')):
        n = os.path.basename(f)[:-5]
        if os.path.exists('q2/%s.done' % n): continue
        D = json.load(open(f)); K = list(D); R = m.generate([D[k]['prompt'] + D[k]['prefix'] for k in K], SamplingParams(n=48, temperature=1.0, top_p=.95, max_tokens=1800, stop=['</target_text>'], seed=7), use_tqdm=False)
        json.dump({k: [dict(t=(D[k]['prefix'] + c.text).strip(), ended=c.finish_reason == 'stop', added=len(c.text.split())) for c in r.outputs] for k, r in zip(K, R)}, open('out/texts/%s.json' % n, 'w'), ensure_ascii=False); open('q2/%s.done' % n, 'w').write('done'); print('WENT ON', n, len(K), flush=True)
if __name__ == '__main__':
    D = json.load(open(sys.argv[2])); out = sys.argv[3]; n = int(sys.argv[4]); have = {json.loads(l)['k'] for l in open(out)} if os.path.exists(out) else set(); K = [k for k in D if k not in have]; m = LLM(sys.argv[1], dtype='bfloat16', gpu_memory_utilization=.88, max_model_len=5000, seed=21); os.makedirs('q2', exist_ok=True)
    for i in range(0, len(K), 32):
        serve(m); B = K[i:i + 32]; R = m.generate([D[k] for k in B], SamplingParams(n=n, temperature=1.0, top_p=.95, max_tokens=2200, stop=['</target_text>'], seed=21 + i), use_tqdm=False)
        with open(out, 'a') as f: f.write(''.join(json.dumps(dict(k=k, tries=[dict(t=c.text.strip(), ended=c.finish_reason == 'stop') for c in r.outputs]), ensure_ascii=False) + '\n' for k, r in zip(B, R)))
        print(time.strftime('%T'), 'TRIES', min(i + 32, len(K)), 'of', len(K), flush=True)
    serve(m); print('TRIES DONE', flush=True)
