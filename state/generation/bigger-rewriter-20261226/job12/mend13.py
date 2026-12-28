# second way of repairing: the article's sentences are numbered, the model sees the draft's points as bare notes (not the draft's sentences, which it copied the first time), and changes as few words as it can.   python mend13.py MODELDIR mend-in13.json OUT.json [N]
import json, re, sys
P = """An article was written from the NOTES below. It reads well because of the way this writer writes, so it must stay his: odd, informal and uneven spots included. A checker found a few things that aren't right. Repair only those, and touch as few words as you can.

%s
How:
- If one word or half a sentence is wrong, change only that and leave the rest of the sentence exactly as it is.
- If something invented can be cut out of a sentence, cut it out. If a whole sentence, heading or byline is about it, cut the whole sentence.
- Listed things that are harmless, or that most readers would accept as common knowledge, stay.
- New words are plain, the way the sentences next to them sound. Don't tidy up, don't smooth, don't summarize, don't use the notes' wording as a sentence.
- Nothing that is neither in the NOTES nor in the ARTICLE.

Reply with JSON only: a list of changes, [{"s": number of the sentence, "new": "the whole sentence after the change, or an empty string to cut it", "why": "a few words"}%s].

NOTES
%s

ARTICLE
%s

WRONG
%s

INVENTED
%s
%s"""
C = """Repair:
1. What stands under WRONG: say it the way the NOTES have it.
2. What stands under INVENTED: people, bylines, biographies, quotes, books, studies, figures, places, events and experiences that the NOTES don't have.
3. Sentences that make no sense at all or say the opposite of the sentence before.
"""
D = C + """4. Of what stands under MISSING, at most five things a reader needs: a condition, a warning, a step, a figure, a name. One short everyday sentence each, put after the sentence where it belongs. General remarks stay out.
"""
plain = lambda t: re.sub('[\u2010\u2011]', '-', re.sub('[\u00a0\u202f\u2009]', ' ', t))
def split(t):   # sentences with what stands between them, so that the text comes back exactly
    out = []; i = 0
    for m in re.finditer(r'(?<=[.!?:”"’)])\s+(?=[A-Z“"‘(\d\-*•])|\n+', t): out.append([t[i:m.start()], m.group(0)]); i = m.end()
    out.append([t[i:], '']); return [x for x in out if x[0].strip() or x[1]]
def apply(t, E):
    S = split(t); log = []; curly = t.count('’') >= t.count("'"); fix = lambda x: plain(x).replace("'", '’') if curly else plain(x).replace('’', "'")
    for e in E:
        try: n = int(e.get('s', e.get('after'))) - 1; new = fix(str(e.get('new', '')).strip()); S[n]
        except Exception: continue
        if n < 0: continue
        if 'after' in e and 's' not in e:
            if new: S[n][0] = S[n][0].rstrip() + ' ' + new; log.append(dict(kind='put in', after=n + 1, old='', new=new, why=e.get('why', '')))
        elif new != S[n][0].strip(): log.append(dict(kind='changed' if new else 'cut', s=n + 1, old=S[n][0].strip(), new=new, why=e.get('why', ''))); S[n][0] = new
    r = ''.join(a + (b if a or '\n' in b else '') for a, b in S); return re.sub(r'\n{3,}', '\n\n', re.sub(r' {2,}', ' ', re.sub(r' +\n', '\n', r))).strip(), log
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    I = json.load(open(sys.argv[2])); n = int(sys.argv[4]) if len(sys.argv) > 4 else 6; J = [(k, v) for k in I for v in 'cd']; li = lambda x: '\n'.join('- ' + str(z) for z in x or []) or '- nothing'; num = lambda t: '\n'.join('[%d] %s' % (i, s[0]) for i, s in enumerate(split(t), 1))
    m = LLM(sys.argv[1], gpu_memory_utilization=.92, max_model_len=16000, seed=6, max_num_seqs=64); O = {}; bad = 0
    M = [[dict(role='user', content=P % (C if v == 'c' else D, '' if v == 'c' else ' or, to put something in, {"after": number of the sentence, "new": "the new sentence", "why": "a few words"}', I[k]['notes'], num(I[k]['text']), li(I[k]['lists'].get('wrong')), li(I[k]['lists'].get('facts added')), '\nMISSING\n' + li(I[k]['lists'].get('missing')) if v == 'd' else ''))] for k, v in J]
    for (k, v), r in zip(J, m.chat(M, SamplingParams(n=n, temperature=.7, top_p=.95, max_tokens=9000, seed=6), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'medium'})):
        for i, o in enumerate(r.outputs):
            s = re.search(r'\[\s*(\{.*\})?\s*\]', o.text.split('assistantfinal')[-1], re.S)
            try: E = json.loads(s.group(0)); assert isinstance(E, list)
            except Exception: bad += 1; continue
            new, log = apply(I[k]['text'], [e for e in E if isinstance(e, dict)]); O['mend%s|%s~%d' % (v, k, i)] = dict(text=new, log=log)
    json.dump(O, open(sys.argv[3], 'w'), ensure_ascii=False); json.dump({k: x['text'] for k, x in O.items()}, open('d13.json', 'w'), ensure_ascii=False); print('MENDED', len(O), 'of', len(J) * n, 'unreadable', bad, 'changes', sum(len(x['log']) for x in O.values()), flush=True)
