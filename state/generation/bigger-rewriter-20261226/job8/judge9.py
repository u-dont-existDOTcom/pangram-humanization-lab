# an open model holds an article against its notes: what is left out, said wrongly, made up, or makes no sense.   python judge9.py PROMPTS.json TEXTS.json OUT.json     PROMPTS {key: prompt with <notes>}   TEXTS {key: [{"t"}]}
import json, re, sys
MOD = 'openai/gpt-oss-20b'
P = """An article was written from the notes below. Check the article sentence by sentence against the notes. Be fair: other words, more explanation, an everyday example or a remark of the writer are fine.

Answer with exactly four lines:
left out: the numbers of the notes whose content is missing from the article, separated by commas, or none
wrong: how many statements in the article contradict a note or change its meaning (number only)
made up: how many figures, names, dates, studies, quotes, product claims, personal experiences or other checkable facts the article adds that the notes don't have (number only)
senseless: how many sentences make no sense, contradict each other, repeat what was just said, or are broken off (number only)

NOTES
%s

ARTICLE
%s"""
def notes(p): return [l.lstrip('- ').strip() for l in re.search(r'<notes>\n(.*?)\n</notes>', p, re.S)[1].split('\n') if l.strip()]
def parse(t, n):
    t = t.split('assistantfinal')[-1].lower(); g = lambda k: re.search(r'%s\W{0,4}:\W*([^\n]*)' % k, t); o = {}
    a = g('left out'); 
    if not a: return None
    o['left'] = len({int(x) for x in re.findall(r'\d+', a[1]) if 0 < int(x) <= n})
    for k in ('wrong', 'made up', 'senseless'):
        m = g(k); d = re.search(r'\d+', m[1]) if m else None
        if not m: return None
        o[k] = int(d[0]) if d else 0
    o['notes'] = n; return o
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    G = json.load(open(sys.argv[1])); O = json.load(open(sys.argv[2])); K = [(k, i) for k, v in O.items() if k in G for i, x in enumerate(v)]; m = LLM(MOD, gpu_memory_utilization=.88, max_model_len=8192, seed=5); N = {k: notes(G[k]) for k in G}
    X = m.chat([[dict(role='user', content=P % ('\n'.join('%d. %s' % (j + 1, s) for j, s in enumerate(N[k])), O[k][i]['t'][:14000]))] for k, i in K], SamplingParams(temperature=0, max_tokens=3000, seed=5), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'low'}); R = {}
    for (k, i), r in zip(K, X):
        p = parse(r.outputs[0].text, len(N[k]))
        if p: R['%s#%d' % (k, i)] = p
    json.dump(R, open(sys.argv[3], 'w')); print('JUDGED', len(R), 'of', len(K), flush=True)
