# takes an article apart into telegram-style notes, each with its kind, with an open model.   python notes7.py IN.jsonl OUT.jsonl      IN: {"id","text"}
import json, os, re, sys
MOD = os.environ.get('NMOD', 'openai/gpt-oss-20b')
P = """Take notes on the text below, so that somebody who never sees it could write an article with the same content.

First line: "request: " and what a user would type to an assistant to get such an article: kind of text, subject, for whom, in one everyday sentence, without any of the points.
Then one note per line, in the text's order, each starting with its kind:
point: a claim, an opinion, a piece of advice
step: something to do, in a how-to
fact: a figure, name, date, definition, event, condition, limit or warning
reason: why something is so, why it matters, what follows from it
example: an example, a case, a comparison
aside: a joke, an image, a personal remark, a reference the content doesn't need

Every point, step, fact, reason, example and aside of the text gets its note, nothing that isn't in the text. Telegram style: key words, no full sentences, none of the text's phrasings; only names, figures and technical terms stay as they are. Keep the degree of certainty (may, often, never) and who says or does it (I, we, the writer's friend). Reply with these lines only.

TEXT
%s"""
def parse(t):
    t = t.split('assistantfinal')[-1]; q = ''; N = []
    for l in t.split('\n'):
        m = re.match(r'[\s\-*\u2022\d.]*(request|point|step|fact|reason|example|aside)\W{0,3}:\s*(.+)', l.strip(), re.I)
        if not m: continue
        if m[1].lower() == 'request': q = q or m[2].strip()
        else: N.append([m[1].lower(), m[2].strip()])
    return q, N
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    L = [json.loads(l) for l in open(sys.argv[1])]; m = LLM(MOD, gpu_memory_utilization=.88, max_model_len=8192, seed=5)
    X = m.chat([[dict(role='user', content=P % x['text'])] for x in L], SamplingParams(temperature=.3, top_p=.95, max_tokens=4000, seed=5), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'low'}); n = 0
    with open(sys.argv[2], 'w') as f:
        for x, r in zip(L, X):
            q, N = parse(r.outputs[0].text)
            if r.outputs[0].finish_reason == 'stop' and q and len(N) >= 5: f.write(json.dumps(dict(id=x['id'], request=q, notes=N), ensure_ascii=False) + '\n'); n += 1
    print('NOTES', sys.argv[2], n, 'of', len(L), flush=True)
