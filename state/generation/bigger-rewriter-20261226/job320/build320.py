# the training file for n25: exact in other words -> the person's text; and old pairs, so that nothing is unlearned.   python build320.py
import json, random, statistics as st
from build13 import head, VO
JL = lambda f: [json.loads(l) for l in open(f)]; w = lambda t: len(t.split())
def told(request, text, voice, words): return '<request>\n%s\n</request>\n<settings>explain: none; colour: none; voice: %s; words: about %d</settings>\n<told>\n%s\n</told>\n\n<target_text>\n' % (request, voice, max(100, round(words / 50) * 50), text.strip())
if __name__ == '__main__':
    from build100 import article, passages
    A = []
    for x in JL('out/texts/pairs320.jsonl'):
        W = w(x['text']); v = VO[x['self'] or 0]; n = [l[2:].strip() for l in x['told'].split('\n') if l.startswith('- ')]
        A.append(dict(prompt=head(x['request'], n, 'none', 'none', v, W) if x['form'] == 'A' else told(x['request'], x['told'], v, W), human=x['text']))
    own = JL('notes100.jsonl') + JL('notes80.jsonl'); random.Random(7).shuffle(own); own = [a for a in (article(x, 'o320') for x in own[:700]) if a][:600]
    V = passages(JL('rev100.jsonl'), 'new', 150) + passages(JL('rev80.jsonl'), 'old', 150); T = A + own + V; random.Random(320).shuffle(T)
    open('train320.jsonl', 'w').write(''.join(json.dumps(o, ensure_ascii=False) + '\n' for o in T)); print('PAIRS', len(T), 'exact in other words', len(A), 'from own notes', len(own), 'passages', len(V), 'words %.0f' % st.mean(w(x['human']) for x in A), flush=True); [print('EXAMPLE', x['prompt'], '=>', x['human'][:600], '\n') for x in A[:3]]
