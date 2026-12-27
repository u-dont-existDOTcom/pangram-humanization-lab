# one load of gpt-oss-20b: articles from the requests alone (a model's own points), then the notes of every text.   python aino8.py req8.jsonl texts8.jsonl notes8.jsonl
#   req8: {"id","request","words"}    texts8: {"id","text"}, ids "p|.." a person's article, "m|.." a model's, "L|.." a text that has a reading
import json, random, re, sys
from notes7 import P, parse, MOD
W = ['%s About %d words, plain paragraphs, no headings or lists.', '%s Around %d words of running text.', '%s Please keep it to roughly %d words, in paragraphs.', '%s (%d words, no bullet points)']
JL = lambda f: [json.loads(l) for l in open(f)]
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    R = JL(sys.argv[1]); L = JL(sys.argv[2]); g = random.Random(8); m = LLM(MOD, gpu_memory_utilization=.88, max_model_len=8192, seed=5); kw = dict(use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'low'}); n = 0
    X = m.chat([[dict(role='user', content=g.choice(W) % (x['request'].strip('"'), round(x['words'] / 50) * 50))] for x in R], SamplingParams(temperature=.8, top_p=.95, max_tokens=3500, seed=5), **kw)
    with open('out/texts/ai9a.jsonl', 'w') as f:
        for x, r in zip(R, X):
            t = r.outputs[0].text.split('assistantfinal')[-1]; t = re.sub(r'\*\*|^#+ ', '', t, flags=re.M).strip()
            if r.outputs[0].finish_reason == 'stop' and len(t.split()) > 120: L.append(dict(id='m|' + x['id'], text=t)); f.write(json.dumps(L[-1], ensure_ascii=False) + '\n'); n += 1
    print('ARTICLES', n, 'of', len(R), flush=True); n = 0
    X = m.chat([[dict(role='user', content=P % x['text'][:16000])] for x in L], SamplingParams(temperature=.3, top_p=.95, max_tokens=3500, seed=5), **kw)
    with open(sys.argv[3], 'w') as f:
        for x, r in zip(L, X):
            q, N = parse(r.outputs[0].text)
            if r.outputs[0].finish_reason == 'stop' and q and len(N) >= 5: f.write(json.dumps(dict(id=x['id'], request=q, notes=N, words=len(x['text'].split())), ensure_ascii=False) + '\n'); n += 1
    print('NOTES', n, 'of', len(L), flush=True)
