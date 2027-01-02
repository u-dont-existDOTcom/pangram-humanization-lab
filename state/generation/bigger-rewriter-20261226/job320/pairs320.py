# PLAN-TASTE.md, part 7: a person's text, and in front of it the same thing complete and exact in OTHER words, by the open model: fuller notes (A) or a full retelling (B). A second pass lists what differs; pairs that differ or keep the wording go.   python pairs320.py MODELDIR [FIRST N]
import collections, json, random, re, statistics as st, sys
JL = lambda f: [json.loads(l) for l in open(f)]; final = lambda t: t.split('assistantfinal')[-1].strip(); w = lambda t: len(t.split()); fig = lambda t: set(re.findall(r'\d[\d.,]*\d|\d', t)); nam = lambda t: set(re.findall(r'(?<![.!?:“"•\n] )(?<!^)\b[A-Z][a-z]{2,}', t, re.M))
wd = lambda t: re.findall(r"[a-z']+", t.lower().replace('’', "'")); g3 = lambda t: [tuple(x[i:i + 3]) for x in [wd(t)] for i in range(len(x) - 2)]
STOP = set('a an the and or but so if of to in on at by for from with as is are was were be been it its this that these those i me my we us our you your he him his she her they them their not no do does did have has had will would can could may might should what which who when where how why then than there here also very more most just some any all one out up about into over after before because'.split())
def kept(t, s): G = g3(t); q = set(g3(s)); return sum(x in q for x in G) / max(1, len(G))          # share of the text's three-word runs that stand in what lies in front
def con(t, s): W = [x for x in wd(t) if x not in STOP]; q = set(wd(s)); return sum(x in q for x in W) / max(1, len(W))
RATE = """An editor who is hard to please decides what goes out. What is merely complete, correct and smooth he turns down. He wants to be told, at every place, what a curious reader wants to know there: the reason before or right after the claim, who does what, what it is good for, what follows; an example where one is needed; nothing that only stands there to sound complete; no slogans, no empty praise, no advertising; sentences one can say aloud. Plain and a little rough is fine, muddled isn't.
Read the TEXT as he would and reply with exactly two lines:
mark: a number from 1 to 10 (10: he prints it as it is; 7: good, one or two weak places; 5: he would have to rewrite half; 1: he throws it away)
weak: what he dislikes most, in at most ten words

TEXT
%s"""
OTHER = "Use OTHER words than the text wherever another word says the same: other verbs, other adjectives, other nouns, other sentence patterns; never more than three words in a row as they stand in the text. Only names, figures, quotations and technical terms that have no other word stay. But the meaning stays exactly: who does it, to what, under which condition, what follows from it, and whether it is so, often so, might be so, or is only an example, a joke or a question. Who speaks stays too (I, we, you)."
PA = """Make notes of this text for a writer who will write it anew and never sees it. One note for each step of the thought, in the order of the text, 8 to 20 words each, no full sentences. Somebody who reads only the notes has to get every point exactly right. """ + OTHER + """ Where a point follows from the one before, begin with so / but / because / example / question. Keep every point, name, figure, condition, example and aside. Nothing new, no remark about the text. Reply with the notes only, one a line, each starting with "- ".

TEXT
%s"""
PB = """Tell completely and exactly what this text says, in full sentences, the way a careful assistant would write it up: clear, smooth and well organised, in the order of the text, every point, reason, example, condition and aside, nothing left out, nothing added, no remark about the text. """ + OTHER + """ About as long as the text. Reply with the retelling only.

TEXT
%s"""
CHECK = """ORIGINAL is a text. ANEW says the same in other words (it may be notes). Compare point by point.
Reply with JSON only: {"new": [what ANEW says and ORIGINAL doesn't], "changed": [what ANEW says differently, so that it means something else: who, figure, cause, condition, order, how certain], "missing": [points of ORIGINAL that ANEW lacks]}, each entry in at most ten words, empty lists where there is nothing. Other words, shorter wording and another tone are no faults.

ORIGINAL
%s

ANEW
%s"""
def judge(x):
    t, s = x['text'], x['told']; x['k3'], x['kc'] = kept(t, s), con(t, s); every = fig(t) | nam(t); lost = [d for d in every if d.lower() not in (s + ' ' + x['request']).lower()]; more = [d for d in fig(s) if d not in t and len(d) > 1]
    return 'unread' if not x['f'] else 'length' if not (.35 if x['form'] == 'A' else .65) * w(t) < w(s) < 1.4 * w(t) else 'differs' if sum(x['f']) > 4 else 'wording kept' if x['k3'] > .10 else 'figures or names' if len(lost) > max(1, .1 * len(every)) or len(more) > 1 else 'good'
def tidy(form, a): return '\n'.join('- ' + re.sub(r'^[-•*]\s*', '', l.strip()) for l in a.split('\n') if re.match(r'\s*[-•*]\s', l)) if form == 'A' else re.sub(r'\*\*|^#+ ', '', a, flags=re.M).strip()
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    X = [x for x in JL('notes80.jsonl') + JL('notes100.jsonl') if 250 <= w(x['text']) <= 1000 and x['self'] is not None]; seen = set(); X = [x for x in X if not (x['text'][:200] in seen or seen.add(x['text'][:200]))]; g = random.Random(320); g.shuffle(X)
    if len(sys.argv) > 2: X = X[:int(sys.argv[2])]
    m = LLM(sys.argv[1], gpu_memory_utilization=.93, max_model_len=9000, seed=320, max_num_seqs=200); low = dict(use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'low'})
    def ask(L, **k): return [final(r.outputs[0].text) if r.outputs[0].finish_reason == 'stop' else '' for r in m.chat([[dict(role='user', content=q)] for q in L], SamplingParams(top_p=.95, **k), **low)]
    for x, a in zip(X, ask([RATE % x['text'] for x in X], temperature=.2, max_tokens=900, seed=1)): z = re.search(r'mark\W+(\d+)', a, re.I); x['mark'] = int(z[1]) if z else 0; x['weak'] = (re.search(r'weak\W+(.*)', a, re.I) or ['', ''])[1]
    print('RATED', len(X), sorted(collections.Counter(x['mark'] for x in X).items()), flush=True); X.sort(key=lambda x: -x['mark']); Y = X[:round(len(X) * .67)]; print('KEPT mark', Y[-1]['mark'], 'and up,', len(Y), flush=True); g.shuffle(Y)
    for i, x in enumerate(Y): x['form'] = 'AB'[i % 2]
    left = Y; good = []; c = collections.Counter(); S = collections.defaultdict(list)
    for r in (1, 2):   # what fails is told once more
        for x, a in zip(left, ask([(PA if x['form'] == 'A' else PB) % x['text'] for x in left], temperature=.7 if r == 1 else .9, max_tokens=3500, seed=r)): x['told'] = tidy(x['form'], a)
        for x, a in zip(left, ask([CHECK % (x['text'], x['told'] or '-') for x in left], temperature=.2, max_tokens=2500, seed=5)):
            try: j = json.loads(re.search(r'\{.*\}', a, re.S)[0], strict=False); x['f'] = [len(j[z]) for z in ('new', 'changed', 'missing')]
            except Exception: x['f'] = None
        again = []
        for x in left: why = judge(x); c['%d %s %s' % (r, x['form'], why)] += 1; S[x['form']].append((sum(x['f'] or [9]), x['k3'], x['kc'])); (good if why == 'good' else again).append(x)
        left = again; print('ROUND', r, dict(c), {f: 'differ %.1f, three in a row kept %.3f, content words kept %.2f' % tuple(st.mean(z[i] for z in L) for i in (0, 1, 2)) for f, L in S.items()}, flush=True)
    open('out/texts/pairs320.jsonl', 'w').write(''.join(json.dumps({z: x[z] for z in ('id', 'request', 'form', 'told', 'text', 'self', 'mark', 'weak', 'f', 'k3', 'kc')}, ensure_ascii=False) + '\n' for x in good))
    for f in 'AB':
        L = [(sum(x['f']), x['k3'], x['kc'], w(x['text'])) for x in good if x['form'] == f]
        if L: print('PAIRED', f, len(L), 'differ %.1f, three in a row kept %.3f, content words kept %.2f, words %.0f' % tuple(st.mean(z) for z in zip(*L)), flush=True)
