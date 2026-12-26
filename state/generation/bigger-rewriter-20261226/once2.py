# a harder cut after Joel's reading of N4 ("the 1st, 2nd and 4th paragraphs are redundant"): one idea, one place. Test inputs only.
import concurrent.futures as cf, json, re, sys
import ccheck as c
nb = json.load(open('job/tests-nb.json'))
P = """Below is an article. Like most articles written by a language model it circles: several paragraphs make the same underlying point from slightly different angles, and general statements prepare or repeat what a concrete sentence already shows. A reader with little time noticed it.

Work in two steps. First list the distinct underlying points (usually far fewer than there are paragraphs) and under each the concrete things that support it: numbers, examples, names, conditions, reasons, consequences, advice. Then write the article with every point made once: paragraphs that serve the same point become one; the concrete things stay, every one of them, with the same certainty; general sentences that only announce, sum up, restate, soften or praise go. Add nothing, not even a transition that claims something. Keep the wording of what stays.

Reply with JSON only: {"points":["..."],"text":"the article, paragraphs separated by \\n\\n"}

"""
def cut(k):
    for _ in range(3):
        try: j = json.loads(re.search(r'\{.*\}', c.ask('claude-sonnet-5-6', P + nb[k]), re.S).group(0), strict=False); return k, j
        except Exception as e: print(k, str(e)[:80])
    return k, None
with cf.ThreadPoolExecutor(8) as ex: C = {k: v for k, v in ex.map(cut, nb) if v}
json.dump({k: v['text'] for k, v in C.items()}, open('tests-once2.json', 'w'), ensure_ascii=False, indent=1); json.dump({k: v['points'] for k, v in C.items()}, open('once2-points.json', 'w'), ensure_ascii=False, indent=1)
R = c.many('claude-haiku-5-5', {k: (nb[k], v['text']) for k, v in C.items()}, 2, 8)
for k, v in C.items(): print(k, 'paragraphs %d -> %d, points %d, words %d -> %d, claims different %s' % (len(nb[k].split('\n\n')), len(v['text'].split('\n\n')), len(v['points']), len(nb[k].split()), len(v['text'].split()), R.get(k)))
print(C['N4']['text']); print(C['N4']['points'])
