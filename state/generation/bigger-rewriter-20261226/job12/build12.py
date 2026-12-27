# notes of the fresh drafts become prompts: v0 as they come, v3 without the last general remarks, in another order, many asides
import json, re, random
D = json.load(open('drafts-all.json')); N = {x['id']: x for x in map(json.loads, open('notes12.jsonl'))}; g = random.Random(12); w = lambda t: len(t.split()); Q = {}
def mix(L):
    B = []; i = 0
    while i < len(L): k = g.randint(3, 6); B.append(L[i:i + k]); i += k
    g.shuffle(B); return [s for b in B for s in b]
def head(req, notes, co, n): return '<request>\n%s\n</request>\n<settings>explain: many; colour: %s; words: about %d</settings>\n<notes>\n%s\n</notes>\n\n<target_text>\n' % (req, co, n, '\n'.join('- ' + s for s in notes))
for k, t in D.items():
    if k not in N: print('NO NOTES', k); continue
    L = [s for _, s in N[k]['notes']]; n = max(300, round(w(t) / 50) * 50); Q['v0|fresh|' + k] = head(N[k]['request'], L, 'some', n); Q['v3|fresh|' + k] = head(N[k]['request'], mix(L[:-max(2, round(len(L) * .15))]), 'many', round(n * .9 / 50) * 50)
json.dump(Q, open('fresh12.json', 'w'), ensure_ascii=False); json.dump(Q, open('out/texts/fresh12-prompts.json', 'w'), ensure_ascii=False); print('PROMPTS', len(Q), flush=True)
