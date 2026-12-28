# the notes a person's article was written from in training left things out (3.5 facts, 1.1 own experiences, 2.9 others a text), so the writer learned to invent. An open model puts them in, says how clear the article is and which lines don't belong to it.   python fill13.py MODEL
import json, re, sys
JL = lambda f: [json.loads(l) for l in open(f)]
C1 = """NOTES were taken from the ARTICLE, so that somebody who never sees it could write an article with the same content. Some things were left out. Find them.

Go through the ARTICLE sentence by sentence. Everything it says must stand in the notes. For each thing that doesn't, write one line:
after NUMBER: kind: note
NUMBER is the number of the note it belongs behind (0 for the very beginning). Kind is one of:
fact: a figure, name, person, organization, place, date, title, event, condition, or a quote (who said it and the words)
own: something the writer tells about himself or herself, about his or her work, family or experiences
point, step, reason, example, aside

Telegram style, key words, none of the article's phrasings; only names, figures, titles and quotes stay as they are. Nothing the notes already say in other words. If nothing was left out, reply NONE. Reply with these lines only.

NOTES
%s

ARTICLE
%s"""
C2 = """The lines of the ARTICLE below are numbered. Read it as a careful editor would and reply with exactly three lines:
clear: a number from 1 to 10. 10: every sentence makes sense, the order is easy to follow, well written. 7: clear, with a few weak places. 5: understandable, with muddled or pointless places. 1: a mess.
self: 0, 1, 2 or 3. 0: the writer never appears. 1: an "I think" or "in my view" here and there. 2: the writer tells of his or her own experiences. 3: it is mainly about the writer's own life.
cut: the numbers of the lines that don't belong to the article itself, or none. That is: byline, date, biography of the author, credits, captions, advertising, links, "read more", invitations to comment or subscribe, navigation.

ARTICLE
%s"""
final = lambda t: t.split('assistantfinal')[-1]
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    T = {x['id']: x['text'] for x in JL('src7.jsonl')}; N = JL('notes7.jsonl'); m = LLM(sys.argv[1], gpu_memory_utilization=.9, max_model_len=10000, seed=5)
    num = lambda L, a=1: '\n'.join('%d %s' % (i, s) for i, s in enumerate(L, a)); lines = lambda t: [p.strip() for p in t.split('\n') if p.strip()]
    A = m.chat([[dict(role='user', content=C2 % num(lines(T[x['id']])))] for x in N], SamplingParams(temperature=.2, max_tokens=1500, seed=5), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'low'}); print('JUDGED', len(A), flush=True)
    B = m.chat([[dict(role='user', content=C1 % (num(['%s: %s' % (k, s) for k, s in x['notes']]), T[x['id']]))] for x in N], SamplingParams(temperature=.3, max_tokens=5000, seed=5), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'medium'}); O = []; put = 0
    for x, a, b in zip(N, A, B):
        a, b = final(a.outputs[0].text), final(b.outputs[0].text); g = lambda k: re.search(r'%s\W+([^\n]*)' % k, a, re.I); c = re.search(r'\d+', g('clear')[1]) if g('clear') else None; s = re.search(r'[0-3]', g('self')[1]) if g('self') else None; L = lines(T[x['id']]); cut = [int(q) for q in re.findall(r'\d+', g('cut')[1])] if g('cut') else []
        new = [(int(q[1]), q[2].lower(), q[3].strip()) for q in (re.match(r'[\s\-*]*after\s+(\d+)\W+(fact|own|point|step|reason|example|aside)\W{1,3}(.+)', l.strip(), re.I) for l in b.split('\n')) if q]
        K = [[k, s2] for k, s2 in x['notes']]; F = [[k, t] for n, k, t in new if n == 0]
        for i, q in enumerate(K, 1): F.append(q); F += [[k, t] for n, k, t in new if n == i or (n > len(K) and i == len(K))]
        put += len(new); O.append(dict(id=x['id'], request=x['request'], notes=F, was=len(K), clear=int(c[0]) if c else None, self=int(s[0]) if s else None, text='\n\n'.join(p for i, p in enumerate(L, 1) if i not in cut), cut=len(cut)))
    open('notes13.jsonl', 'w').write(''.join(json.dumps(o, ensure_ascii=False) + '\n' for o in O)); print('FILLED', len(O), 'put in', put, flush=True)
