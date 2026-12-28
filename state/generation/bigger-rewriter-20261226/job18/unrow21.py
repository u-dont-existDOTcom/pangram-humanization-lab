# Joel, 27 Dec: AI texts name things without saying what they are good for. Here only the bare rows ("a, b and c") of finished texts are worked over: what matters stays and gets a reason, the rest goes; every change is logged.   python unrow21.py MODELDIR in21.json OUT.json
import json, re, sys
from mend13 import split, apply
P = """The ARTICLE below is good and stays as it is, except for one thing: its rows. A row is three or more things named one after the other while nobody says what each of them is good for ("planning, budgeting and communication"). Readers get nothing from a row.

Go through the article's sentences and work over every sentence with a row:
- Keep the one or two things that matter most to the reader at that place and say in a few plain words why, or what happens without them. The others are left out.
- If the reader really needs all of them (ingredients, steps, documents to bring), leave the row.
- Never put a new row in the place of the old one, no colons with lists, no dashes.
- Say only what a well-informed reader would accept as true. No new figures, names, studies or experiences.
- The new words sound like the sentences around them: the same person, the same tone, not smoother. Leave all sentences without a row exactly as they are.

Reply with JSON only: [{"s": number of the sentence, "new": "the whole sentence after the change (it may become two)", "why": "a few words"}].

ARTICLE
%s"""
three = re.compile(r"[\w’'()-]+(?: [\w’'()-]+){0,6}, [\w’'()-]+(?: [\w’'()-]+){0,6},? (?:and|or) [\w’'-]+"); rows = lambda t: len(three.findall(t))
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    I = json.load(open(sys.argv[2])); K = list(I); m = LLM(sys.argv[1], gpu_memory_utilization=.9, max_model_len=14000, seed=21, max_num_seqs=64); num = lambda t: '\n'.join('[%d] %s' % (i, s[0]) for i, s in enumerate(split(t), 1)); O = {}
    for k, r in zip(K, m.chat([[dict(role='user', content=P.replace('%s', num(I[k])))] for k in K], SamplingParams(n=4, temperature=.8, top_p=.95, max_tokens=9000, seed=21), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'medium'})):
        for i, o in enumerate(r.outputs):
            q = re.search(r'\[\s*(\{.*\})?\s*\]', o.text.split('assistantfinal')[-1], re.S)
            try: E = json.loads(q.group(0)); assert isinstance(E, list)
            except Exception: continue
            n, log = apply(I[k], [e for e in E if isinstance(e, dict) and 's' in e]); O['unrow|%s~%d' % (k, i)] = dict(text=n, log=log, before=rows(I[k]), after=rows(n))
    json.dump(O, open(sys.argv[3], 'w'), ensure_ascii=False); json.dump({k: x['text'] for k, x in O.items()}, open('unrow.json', 'w'), ensure_ascii=False); print('ROWS WORKED OVER', len(O), 'of', 4 * len(K), 'rows before', sum(x['before'] for x in O.values()), 'after', sum(x['after'] for x in O.values()), flush=True)
