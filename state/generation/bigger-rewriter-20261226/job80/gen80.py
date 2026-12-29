# by the open model: (1) one passage of each article damaged in a known way, with the editor's note that would lead back to it; (2) the notes of every clear article held against the article once more, by the bigger model this time, so that the writer has nothing to invent.   python gen80.py MODELDIR
import json, random, re, sys
JL = lambda f: [json.loads(l) for l in open(f)]; final = lambda t: t.split('assistantfinal')[-1]; w = lambda t: len(t.split())
C1 = """NOTES were taken from the ARTICLE, so that somebody who never sees it could write an article with the same content. They have gaps and mistakes. Find them.

Go through the ARTICLE sentence by sentence. Every figure, name, place, date, title, quote, event, condition, limit, exception, cause and personal experience in it must stand in the notes, with the same degree of certainty. Write one line for each thing that doesn't:
after NUMBER: kind: note        (something is missing; NUMBER is the note it belongs behind, 0 for the very beginning)
fix NUMBER: kind: note          (note NUMBER says something else than the article, or can be misunderstood; give the whole note as it has to be)
Kind is one of: fact, own (something the writer tells about himself or herself), point, step, reason, example, aside.

Telegram style, key words, none of the article's phrasings; only names, figures, titles and quotes stay as they are. Nothing the notes already say in other words. If nothing is missing or wrong, reply NONE. Reply with these lines only.

NOTES
%s

ARTICLE
%s"""
KINDS = {
 'wrong': 'change one fact: another figure, name, time, cause, person or order of steps, so that it sounds just as natural',
 'condition': 'take out a condition, limit, exception or warning, so that the sentence says more than is true',
 'certain': 'make something more certain or more general than it is (a "may", "often", "some" or "in my view" becomes a plain fact or "all")',
 'invented': 'put in a made-up detail that sounds as if it belonged there: a figure, study, name, quotation, event or an experience of the writer (one sentence or half of one)',
 'muddled': 'make one sentence hard to follow, the way a hasty writer does: a word that doesn\'t fit, a "this" or "they" that points at nothing, two thoughts run together',
 'reason': 'replace a reason or explanation by one that isn\'t a reason for it, or that is beside the point',
 'unexplained': 'take out the reason, the how or the example, so that a claim, term or piece of advice stands there and the reader can\'t use it',
 'overexplained': 'put in one or two needless sentences: explain what everybody knows, or say again in other words what was just said',
 'contradiction': 'turn one statement round so that it contradicts BEFORE or another sentence of the passage'}
DM = """BEFORE and PASSAGE are from an article by a person. You prepare an exercise in which a writer learns to revise a passage from his editor's note.

1. Damage the PASSAGE in this way: %s. Touch only what the damage needs. Every other sentence stays word for word, in the same order.
2. Write the editor's note that leads from the damaged passage back to the right content. The editor quotes a few words of the damaged place and says in key words what is wrong and what has to be said there, with every figure, name, condition and reason the writer needs for it; he can't make those up. He never gives the finished sentence and doesn't use the wording of the PASSAGE. If something only has to go, he says so.

Reply with JSON only: {"damaged": "the whole passage after the damage", "note": [{"quote": "3 to 10 words from the damaged passage", "say": "what is wrong; what has to be said there, telegram style, 5 to 35 words"}]}
If the passage doesn't allow this damage, reply {}.

BEFORE
%s

PASSAGE
%s"""
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    X = [x for x in JL('notes13.jsonl') if (x['clear'] or 0) >= 8 and 150 <= w(x['text']) <= 1800]; print('ARTICLES', len(X), flush=True)
    m = LLM(sys.argv[1], gpu_memory_utilization=.93, max_model_len=12000, seed=80, max_num_seqs=160); num = lambda L: '\n'.join('%d %s' % (i, s) for i, s in enumerate(L, 1)); eff = lambda e: dict(use_tqdm=False, chat_template_kwargs={'reasoning_effort': e})
    J = []; g = random.Random(80); names = list(KINDS)
    for x in X:
        P = [p.strip() for p in re.split(r'\n\s*\n|\n', x['text']) if p.strip()]; I = [i for i, p in enumerate(P) if 40 <= w(p) <= 170 and re.search(r'[.!?]["”’)]?$', p)]
        for i in g.sample(I, min(len(I), 2 if len(I) > 5 else 1)): k = g.choice(names if i else [n for n in names if n != 'contradiction']); J.append(dict(id=x['id'], i=i, kind=k, before='\n\n'.join(P[:i])[-1400:], passage=P[i], after=(P[i + 1][:500] if i + 1 < len(P) else ''), request=x['request']))
    print('PASSAGES', len(J), flush=True)
    R = m.chat([[dict(role='user', content=DM % (KINDS[j['kind']], j['before'] or '(nothing, the passage opens the article)', j['passage']))] for j in J], SamplingParams(temperature=.8, top_p=.95, max_tokens=2500, seed=80), **eff('low'))
    open('out/texts/rev80.jsonl', 'w').write(''.join(json.dumps(dict(j, out=final(r.outputs[0].text)), ensure_ascii=False) + '\n' for j, r in zip(J, R))); print('DAMAGED', len(J), flush=True)
    B = m.chat([[dict(role='user', content=C1 % (num(['%s: %s' % (k, s) for k, s in x['notes']]), x['text']))] for x in X], SamplingParams(temperature=.3, max_tokens=5000, seed=80), **eff('medium')); O = []; put = fixed = none = 0
    for x, b in zip(X, B):
        b = final(b.outputs[0].text); K = [[k, s] for k, s in x['notes']]; add = {}; none += 'NONE' in b
        for l in b.split('\n'):
            q = re.match(r'[\s\-*]*(after|fix)\s+(\d+)\W+(fact|own|point|step|reason|example|aside)\W{1,3}(.+)', l.strip(), re.I)
            if not q: continue
            n = int(q[2])
            if q[1].lower() == 'fix' and 0 < n <= len(K): K[n - 1] = [q[3].lower(), q[4].strip()]; fixed += 1
            elif q[1].lower() == 'after': add.setdefault(min(n, len(K)), []).append([q[3].lower(), q[4].strip()]); put += 1
        F = list(add.get(0, []))
        for i, q in enumerate(K, 1): F.append(q); F += add.get(i, [])
        O.append(dict(x, notes=F, was80=len(x['notes'])))
    open('out/texts/notes80.jsonl', 'w').write(''.join(json.dumps(o, ensure_ascii=False) + '\n' for o in O)); print('FILLED', len(O), 'put in %.1f' % (put / len(O)), 'put right %.1f' % (fixed / len(O)), 'nothing to do', none, flush=True)
