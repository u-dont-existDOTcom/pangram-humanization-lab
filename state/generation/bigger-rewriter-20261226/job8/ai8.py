# articles a model makes up from the request alone (the same requests the persons' articles would answer).   python ai8.py MODEL IN.jsonl OUT.jsonl      IN: {"id","request","words"}
import json, random, re, sys
from vllm import LLM, SamplingParams
W = ['%s About %d words, plain paragraphs, no headings or lists.', '%s Around %d words of running text.', '%s Please keep it to roughly %d words, in paragraphs.', '%s (%d words, no bullet points)']
if __name__ == '__main__':
    mod = sys.argv[1]; L = [json.loads(l) for l in open(sys.argv[2])]; g = random.Random(8)
    m = LLM(mod, gpu_memory_utilization=.88, max_model_len=6000, seed=5, **({'limit_mm_per_prompt': {'image': 0}} if 'gemma' in mod else {})); kw = {'chat_template_kwargs': {'reasoning_effort': 'low'}} if 'gpt-oss' in mod else {}
    X = m.chat([[dict(role='user', content=g.choice(W) % (x['request'].strip('"'), round(x['words'] / 50) * 50))] for x in L], SamplingParams(temperature=.8, top_p=.95, max_tokens=3500, seed=5), use_tqdm=False, **kw); n = 0
    with open(sys.argv[3], 'w') as f:
        for x, r in zip(L, X):
            t = r.outputs[0].text.split('assistantfinal')[-1]; t = re.sub(r'\*\*|^#+ ', '', t, flags=re.M).strip()
            if r.outputs[0].finish_reason == 'stop' and len(t.split()) > 120: f.write(json.dumps(dict(id=x['id'], text=t), ensure_ascii=False) + '\n'); n += 1
    print('ARTICLES', sys.argv[3], n, 'of', len(L), flush=True)
