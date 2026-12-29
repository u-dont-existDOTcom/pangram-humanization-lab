# by the open model: which of the gathered texts are good advice by a person, their notes, and one or two damaged passages of each with the editor's note.   python make100.py MODELDIR WANTED
import collections, json, random, re, sys
from notes7 import P, parse
from gen80 import DM, KINDS
JL = lambda f: [json.loads(l) for l in open(f)]; final = lambda t: t.split('assistantfinal')[-1]; w = lambda t: len(t.split())
C = """The lines of the ARTICLE below are numbered. Read it as a careful editor would and reply with exactly six lines:
clear: a number from 1 to 10. 10: every sentence makes sense, the order is easy to follow, well written. 7: clear, with a few weak places. 5: understandable, with muddled or pointless places. 1: a mess.
self: 0, 1, 2 or 3. 0: the writer never appears. 1: an "I think" or "in my view" here and there. 2: the writer tells of his or her own experiences. 3: it is mainly about the writer's own life.
cut: the numbers of the lines that don't belong to the article itself, or none. That is: byline, date, biography of the author, credits, captions, advertising, links, "read more", invitations to comment or subscribe, navigation.
alone: yes or no. no: it answers somebody's question or situation in a way a reader who doesn't know that question can't follow, or breaks off.
advice: 0, 1, 2 or 3. 3: the whole text tells a reader how to do something or what to do (guide, tips, how-to, advice). 2: more than half of it does. 1: a little. 0: news, report, essay, story, advertising for one product or firm, rules of an authority.
field: one word out of home, garden, food, money, health, family, travel, work, study, business, writing, hobby, sport, technology, people, public, religion, other

ARTICLE
%s"""
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    import os, time
    while not os.path.exists('se.jsonl'): time.sleep(3)
    had = {x['id'] for x in JL('out/texts/notes100.jsonl')}; g0 = random.Random(9); X = [x for x in JL('g100.jsonl') if x['id'] not in had and not re.search(r'cloud|develop|gitlab|opensource|seroundtable|destructoid', x['url'])]; Y = [x for x in JL('se.jsonl') if x['id'] not in had]; g0.shuffle(Y); X.sort(key=lambda x: (-x['how'], -x['do'])); X = X[:1500]; Y = Y[:5500]; m = LLM(sys.argv[1], gpu_memory_utilization=.93, max_model_len=9000, seed=100, max_num_seqs=200); want = int(sys.argv[2]); low = dict(use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'low'})
    lines = lambda t: [p.strip() for p in t.split('\n') if p.strip()]; X.sort(key=lambda x: (-x['how'], -x['do'])); X = X + Y; print('TO JUDGE', len(X), flush=True)
    A = m.chat([[dict(role='user', content=C % '\n'.join('%d %s' % (i, s) for i, s in enumerate(lines(x['text']), 1)))] for x in X], SamplingParams(temperature=.2, max_tokens=1200, seed=5), **low); K = []; c = collections.Counter()
    for x, a in zip(X, A):
        a = final(a.outputs[0].text); g = lambda k: (re.search(r'^\W*%s\W+([^\n]*)' % k, a, re.I | re.M) or [None, ''])[1]
        try: x.update(clear=int(re.search(r'\d+', g('clear'))[0]), self=int(re.search(r'[0-3]', g('self'))[0]), advice=int(re.search(r'[0-3]', g('advice'))[0]), field=re.search(r'[a-z]+', g('field').lower())[0], cut=[int(q) for q in re.findall(r'\d+', g('cut'))])
        except Exception: c['unread'] += 1; continue
        c['clear %d' % x['clear']] += 1; c['advice %d' % x['advice']] += 1; L = lines(x['text']); x['text'] = '\n\n'.join(p for i, p in enumerate(L, 1) if i not in x['cut'])
        if x['clear'] >= 7 and x['advice'] >= 2 and x['self'] <= 2 and w(x['text']) >= 220 and x['field'] not in ('religion',) and not re.match(r'\W*no', g('alone'), re.I): K.append(x)
    open('out/texts/judged100b.jsonl', 'w').write(''.join(json.dumps(dict(id=x['id'], clear=x.get('clear'), advice=x.get('advice'), field=x.get('field'), self=x.get('self')), ensure_ascii=False) + '\n' for x in X)); print('JUDGED', len(X), dict(c), 'good', len(K), flush=True); random.Random(100).shuffle(K); f = collections.Counter(); Z = []; cap = {'technology': .05, 'public': .06, 'business': .14, 'other': .08}
    se = 0
    for x in K:   # no field may crowd out the others, and no more than 2,600 from Stack Exchange
        if x['id'].startswith('se-'):
            if se >= 2900: continue
        if f[x['field']] < want * cap.get(x['field'], .16) and len(Z) < want: Z.append(x); f[x['field']] += 1; se += x['id'].startswith('se-')
    print('CHOSEN', len(Z), 'from Stack Exchange', se, dict(f), 'words %.0f' % (sum(w(x['text']) for x in Z) / max(1, len(Z))), flush=True)
    R = m.chat([[dict(role='user', content=P % x['text'])] for x in Z], SamplingParams(temperature=.3, top_p=.95, max_tokens=4500, seed=5), **low); O = []
    for x, r in zip(Z, R):
        q, N = parse(r.outputs[0].text)
        if r.outputs[0].finish_reason == 'stop' and q and len(N) >= 5: O.append(dict(id=x['id'], request=q, notes=N, clear=x['clear'], self=x['self'], field=x['field'], text=x['text'], url=x['url'], licence=x['licence'], date=x['date'], advice=x['advice']))
    open('out/texts/notes100b.jsonl', 'w').write(''.join(json.dumps(o, ensure_ascii=False) + '\n' for o in O)); print('NOTES', len(O), 'notes a text %.1f' % (sum(len(o['notes']) for o in O) / len(O)), flush=True)
    J = []; g = random.Random(100); names = list(KINDS)
    for x in O:
        Q = [p.strip() for p in re.split(r'\n\s*\n|\n', x['text']) if p.strip()]; I = [i for i, p in enumerate(Q) if 30 <= w(p) <= 170 and re.search(r'[.!?]["”’)]?$', p)]
        for i in g.sample(I, min(len(I), 1)): k = g.choice(names if i else [n for n in names if n != 'contradiction']); J.append(dict(id=x['id'], i=i, kind=k, before='\n\n'.join(Q[:i])[-1400:], passage=Q[i], after=(Q[i + 1][:500] if i + 1 < len(Q) else ''), request=x['request']))
    R = m.chat([[dict(role='user', content=DM % (KINDS[j['kind']], j['before'] or '(nothing, the passage opens the article)', j['passage']))] for j in J], SamplingParams(temperature=.8, top_p=.95, max_tokens=2500, seed=80), **low)
    open('out/texts/rev100b.jsonl', 'w').write(''.join(json.dumps(dict(j, out=final(r.outputs[0].text)), ensure_ascii=False) + '\n' for j, r in zip(J, R))); print('DAMAGED', len(J), flush=True)
