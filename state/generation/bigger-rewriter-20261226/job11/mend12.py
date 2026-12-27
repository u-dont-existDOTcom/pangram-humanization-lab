# repairs a text that reads Human: only the sentences a fact checker listed are changed, every change is logged with its reason and can be undone one by one.   python mend12.py mend-in.json OUT.json [N]
#   a: what is wrong or invented, and sentences that make no sense      b: the same, and the missing points a reader needs are put in
import json, os, re, sys
P = """DRAFT is what an author wrote. ARTICLE is another writer's version of it. It is good to read and stays as it is, but a checker found the things listed below. You are the editor who repairs them with as few and as small changes as possible.

%s
Rules:
- Leave every other word alone, also odd, informal or uneven spots. Don't polish.
- New words sound like the sentences next to them: the same person, the same tone, about the same length, plain words. No stock phrases, no summing up, no rows of three, no dashes that the article doesn't use itself.
- Never add anything that is neither in DRAFT nor in ARTICLE. If something invented can go without leaving a hole, cut it. Otherwise put what DRAFT says there.
- A listed thing that is harmless or not really wrong stays as it is.

Reply with JSON only, a list of changes: [{"find": "the passage exactly as it stands in ARTICLE, one or a few whole sentences, or a whole heading or byline", "replace": "the new passage, or an empty string to cut it", "why": "a few words"}]

DRAFT
%s

ARTICLE
%s

WRONG
%s

INVENTED
%s
%s"""
A = """Repair:
1. Everything under WRONG: say what DRAFT says.
2. Everything under INVENTED: people, bylines, biographies, quotes, books, studies, figures, events and experiences that DRAFT doesn't have.
3. Sentences that make no sense, contradict each other or say the same thing twice: put them in plain words that make sense, or cut them.
"""
B = A + """4. Of what stands under MISSING, only what a reader would miss: conditions, warnings, steps, figures and names. Work each one in where it belongs, in few words. Leave out general remarks.
"""
def apply(text, edits):
    done = []; t = text
    for e in edits:
        f, r = str(e.get('find') or '').strip(), str(e.get('replace') or '').strip()
        if len(f) < 3 or f == r: continue
        q = r'\s+'.join(re.escape(w) for w in f.split()); q = re.sub(r"['’‘]", "['’‘]", q); q = re.sub(r'["“”]', '["“”]', q); m = list(re.finditer(q, t))
        if len(m) != 1: done.append(dict(e, applied=False)); continue
        t = t[:m[0].start()] + r + t[m[0].end():]; done.append(dict(e, applied=True))
    return re.sub(r'\n{3,}', '\n\n', re.sub(r'[ \t]+\n', '\n', re.sub(r'(?<=\S) {2,}', ' ', t))).strip(), done
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    I = json.load(open(sys.argv[1])); n = int(sys.argv[3]) if len(sys.argv) > 3 else 4; K = [k for k in I if I[k].get('lists')]; J = [(k, v) for k in K for v in 'ab']; li = lambda x: '\n'.join('- ' + str(z) for z in x or []) or '- nothing'
    m = LLM(os.environ.get('MMOD', 'openai/gpt-oss-120b'), gpu_memory_utilization=float(os.environ.get('MEM', '.92')), max_model_len=16000, seed=5, max_num_seqs=48)
    M = [[dict(role='user', content=P % (A if v == 'a' else B, I[k]['draft'], I[k]['text'], li(I[k]['lists'].get('wrong')), li(I[k]['lists'].get('facts added')), '\nMISSING\n' + li(I[k]['lists'].get('missing')) if v == 'b' else ''))] for k, v in J]
    R = m.chat(M, SamplingParams(n=n, temperature=.7, top_p=.95, max_tokens=9000, seed=5), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'medium'}); O = {}; bad = 0
    for (k, v), r in zip(J, R):
        for i, o in enumerate(r.outputs):
            t = o.text.split('assistantfinal')[-1]; s = re.search(r'\[.*\]', t, re.S)
            try: E = json.loads(s.group(0)); assert isinstance(E, list)
            except Exception: bad += 1; continue
            new, log = apply(I[k]['text'], [e for e in E if isinstance(e, dict)]); O['mend%s|%s~%d' % (v, k, i)] = dict(text=new, log=log)
    json.dump(O, open(sys.argv[2], 'w'), ensure_ascii=False); print('MENDED', len(O), 'of', len(J) * n, 'unreadable', bad, 'changes', sum(len(x['log']) for x in O.values()), 'not found', sum(not e['applied'] for x in O.values() for e in x['log']), flush=True)
