# the stricter judge: it has to name what is wrong or made up before it counts.   python judge10.py PROMPTS.json TEXTS.json OUT.json [low|medium]
import json, re, sys
from judge9 import notes, MOD
P = """An article was written from the notes below. Compare them closely, sentence by sentence, like a strict fact checker. More explanation in other words is fine. Not fine: a statement that says something else than its note (stronger, weaker, reversed, another condition, another person or thing), a figure, name, date, study, quote, place, product claim or personal experience that the notes don't have, and a sentence that makes no sense or contradicts another one.

Answer in exactly this form, each item in a few words, nothing else:
LEFT OUT
- number of the note
WRONG
- what the article says / what the note says
MADE UP
- what
SENSELESS
- which sentence
END
Write "- none" under a heading that has nothing.

NOTES
%s

ARTICLE
%s"""
def parse(t, n):
    t = t.split('assistantfinal')[-1]; o = {}; S = re.split(r'(?m)^\W*(LEFT OUT|WRONG|MADE UP|SENSELESS|END)\b\W*$', t); d = dict(zip(S[1::2], S[2::2]))
    if not all(k in d for k in ('LEFT OUT', 'WRONG', 'MADE UP', 'SENSELESS')): return None
    it = lambda k: [l.strip(' -*\u2022') for l in d[k].split('\n') if l.strip(' -*\u2022') and not re.match(r'\W*none\b', l.strip(' -*\u2022'), re.I)]
    o['left'] = len({int(x) for l in it('LEFT OUT') for x in re.findall(r'\d+', l)[:1] if 0 < int(x) <= n}); o['wrong'] = len(it('WRONG')); o['made up'] = len(it('MADE UP')); o['senseless'] = len(it('SENSELESS')); o['notes'] = n; o['said'] = {k: it(k) for k in ('WRONG', 'MADE UP', 'SENSELESS')}; return o
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    G = json.load(open(sys.argv[1])); O = json.load(open(sys.argv[2])); e = sys.argv[4] if len(sys.argv) > 4 else 'medium'; K = [(k, i) for k, v in O.items() if k in G for i, x in enumerate(v)]; m = LLM(MOD, gpu_memory_utilization=.88, max_model_len=12000, seed=5); N = {k: notes(G[k]) for k in G}
    X = m.chat([[dict(role='user', content=P % ('\n'.join('%d. %s' % (j + 1, s) for j, s in enumerate(N[k])), O[k][i]['t'][:14000]))] for k, i in K], SamplingParams(temperature=0, max_tokens=6000, seed=5), use_tqdm=False, chat_template_kwargs={'reasoning_effort': e}); R = {}
    for (k, i), r in zip(K, X):
        p = parse(r.outputs[0].text, len(N[k]))
        if p: R['%s#%d' % (k, i)] = p
    json.dump(R, open(sys.argv[3], 'w'), ensure_ascii=False); print('JUDGED', len(R), 'of', len(K), e, flush=True)
