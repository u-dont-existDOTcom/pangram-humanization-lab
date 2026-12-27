# rows of three and more bare items are what a model's notes have twice as many of as a person's, and the writer's texts with few of them pass more often. An open model takes the rows apart.   python unlist12.py gen7ms.json OUT.json LOG.json
#   a: every item gets its own note, with what it is for      b: only the one or two items that matter stay, with why; the rest is logged as left out
import json, re, sys
from notes7 import MOD
A = """Below are the notes for an article. Many of them string things together: three or more items in a row, and nobody says what each one is for. Readers get nothing from such a row.

Rewrite the notes:
- Every note says one thing. A row of three or more items is taken apart: each item gets a note of its own, with what it does, how it works or why it matters to the reader, as far as the notes or common knowledge tell.
- Two notes that say nearly the same become one.
- Add no figures, names, dates, sources, quotes or experiences. Keep conditions and the degree of certainty (may, often, never), and the order.
- Telegram style, one note per line, each starting with "- ". Nothing else.

NOTES
%s"""
B = """Below are the notes for an article. Many of them string things together: three or more items in a row, and nobody says what each one is for. Readers get nothing from such a row.

Rewrite the notes:
- Of a row of three or more items keep the one or two that matter most to the reader, and say why they matter, as far as the notes or common knowledge tell. The other items are left out.
- Two notes that say nearly the same become one. General remarks that any reader could supply are left out.
- Add no figures, names, dates, sources, quotes or experiences. Keep figures, names, conditions, warnings and the degree of certainty (may, often, never) of what stays, and the order.
- Telegram style, one note per line, each starting with "- ".
Then a line "LEFT OUT:" and after it, one per line, each thing that was left out. Nothing else.

NOTES
%s"""
if __name__ == '__main__':
    from vllm import LLM, SamplingParams
    G = json.load(open(sys.argv[1])); K = [k for k in G if k.startswith('ms|') and '|person|' not in k]; N = {k: re.search(r'<notes>\n(.*?)\n</notes>', G[k], re.S)[1] for k in K}; m = LLM(MOD, gpu_memory_utilization=.88, max_model_len=12000, seed=5); J = [(k, v) for k in K for v in 'ab']
    R = m.chat([[dict(role='user', content=(A if v == 'a' else B) % N[k])] for k, v in J], SamplingParams(temperature=.4, top_p=.95, max_tokens=5000, seed=5), use_tqdm=False, chat_template_kwargs={'reasoning_effort': 'medium'}); Q = {}; L = {}
    for (k, v), r in zip(J, R):
        t = r.outputs[0].text.split('assistantfinal')[-1]; keep, _, out = t.partition('LEFT OUT'); new = [l.strip() for l in keep.split('\n') if l.strip().startswith('- ')]
        if len(new) < 6: print('SHORT', k, v, len(new)); continue
        words = int(re.search(r'words: about (\d+)', G[k])[1]); p = re.sub(r'explain: \w+; colour: \w+; words: about \d+', 'explain: %s; colour: some; words: about %d' % (('some', round(words * .95 / 50) * 50) if v == 'a' else ('many', round(words * .8 / 50) * 50)), G[k], count=1)
        Q['u%s|%s' % (v, k[3:])] = re.sub(r'<notes>\n.*?\n</notes>', lambda x: '<notes>\n%s\n</notes>' % '\n'.join(new), p, count=1, flags=re.S); L['u%s|%s' % (v, k[3:])] = dict(before=N[k].split('\n'), after=new, left_out=[l.strip(' :-') for l in out.split('\n') if l.strip(' :-')])
    json.dump(Q, open(sys.argv[2], 'w'), ensure_ascii=False); json.dump(L, open(sys.argv[3], 'w'), ensure_ascii=False); print('UNLISTED', len(Q), 'of', len(J), flush=True)
