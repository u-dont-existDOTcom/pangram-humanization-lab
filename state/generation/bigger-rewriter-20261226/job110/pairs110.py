# In training the notes came from people's texts, in use they come from a machine's draft. That is the gap: with the points of people's texts the writer passes 22 of 22, with those of AI drafts about 6 of 10.
# So here the open model first writes the article a user would bring, from the notes of a person's article, and the notes are taken from that draft. The target stays the person's text.   python pairs110.py MODELDIR
import collections, json, random, re, sys
from notes7 import P, parse
JL = lambda f: [json.loads(l) for l in open(f)]; final = lambda t: t.split('assistantfinal')[-1]; w = lambda t: len(t.split()); fig = lambda t: set(re.findall(r'\d[\d.,]*\d|\d', t)); nam = lambda t: set(re.findall(r'(?<![.!?:“"•\n] )(?<!^)\b[A-Z][a-z]{2,}', t, re.M))
WAY = ['', 'Use a few headings.', 'Write it as running text without headings.', 'Give it a title and an introduction and a conclusion.', 'Keep it friendly and practical.', 'Use headings and short lists where they help.', 'Make it clear and well organised for busy readers.', '']
D = """%s

It should have about %d words. %s Use exactly these points, leave none out, and add no other facts, figures, names or experiences. Reply with the article only.

%s"""
C = """Below are notes taken from a text, in its order. They are too fine. Put together what belongs together (a claim with its reason, a step with its figure, examples of the same thing in one line), so that about %d notes are left. Keep every figure, name, condition, limit, warning and reason; keep the degree of certainty. Telegram style, key words, 5 to 22 words a line, the same order. Reply with the notes only, one a line, each starting with "- ".

%s"""
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    g = random.Random(110); A = JL('notes100.jsonl'); B = JL('notes80.jsonl'); g.shuffle(B); B = [x for x in B if (x['self'] or 0) <= 2 and 200 <= w(x['text']) <= 1500][:2600]; X = [x for x in A if w(x['text']) >= 180] + B
    m = LLM(sys.argv[1], gpu_memory_utilization=.93, max_model_len=9000, seed=110, max_num_seqs=200); low = dict(use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'low'}); print('ARTICLES', len(A), len(X), flush=True)
    R = m.chat([[dict(role='user', content=D % (x['request'], max(300, round(w(x['text']) * g.uniform(.8, 1.25) / 50) * 50), g.choice(WAY), '\n'.join('- ' + s for _, s in x['notes'])))] for x in X], SamplingParams(temperature=1.0, top_p=.95, max_tokens=4000, seed=1), **low); Y = []
    for x, r in zip(X, R):
        t = final(r.outputs[0].text).strip()
        if r.outputs[0].finish_reason == 'stop' and w(t) > 150: Y.append(dict(x, draft=re.sub(r'\*\*|^#+ ', '', t, flags=re.M)))
    print('DRAFTS', len(Y), 'words %.0f' % (sum(w(y['draft']) for y in Y) / len(Y)), flush=True)
    R = m.chat([[dict(role='user', content=P % y['draft'])] for y in Y], SamplingParams(temperature=.3, top_p=.95, max_tokens=4500, seed=5), **low); Z = []; c = collections.Counter()
    for y, r in zip(Y, R):
        q, N = parse(r.outputs[0].text)
        if r.outputs[0].finish_reason != 'stop' or not q or len(N) < 5: c['no notes'] += 1; continue
        Z.append(dict(y, rq=q, N=N))
    R = m.chat([[dict(role='user', content=C % (max(8, round(w(z['draft']) / 18)), '\n'.join('- ' + s for _, s in z['N'])))] for z in Z], SamplingParams(temperature=.3, top_p=.95, max_tokens=3000, seed=5), **low); O = []
    for z, r in zip(Z, R):
        L = [l.strip()[2:].strip() for l in final(r.outputs[0].text).split('\n') if l.strip().startswith('- ')]; k = [s for _, s in z['N']]
        if not (r.outputs[0].finish_reason == 'stop' and .6 * w(z['draft']) / 18 < len(L) < 1.4 * w(z['draft']) / 18): L = k; c['fine notes kept'] += 1
        s = ' '.join(L) + ' ' + z['request'] + ' ' + z['rq']; lost = [d for d in fig(z['text']) if d not in s] + [n for n in nam(z['text']) if n.lower() not in s.lower()]
        if len(lost) > max(2, .12 * (len(fig(z['text'])) + len(nam(z['text'])))): c['figures or names lost'] += 1; continue   # the writer must not learn to make things up
        O.append(dict(id=z['id'], request=z['rq'] if g.random() < .5 else z['request'], notes=L, self=z['self'], text=z['text'], draft=z['draft'], advice=z.get('advice'))); c['good'] += 1; c['good advice'] += bool(z.get('advice'))
    open('out/texts/pairs110.jsonl', 'w').write(''.join(json.dumps(o, ensure_ascii=False) + '\n' for o in O)); print('PAIRED', len(O), dict(c), 'notes %.1f' % (sum(len(o['notes']) for o in O) / len(O)), flush=True)
