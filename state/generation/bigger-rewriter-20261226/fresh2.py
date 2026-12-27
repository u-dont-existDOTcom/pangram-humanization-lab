# the same test with articles from the last weeks by known human writers (fresh/all.json; their texts stay on the laptop)
import json, re, sys
A = json.load(open('fresh/all.json')); w = lambda s: len(s.split()); T = {}
for n in (0, 1, 5, 10, 39, 66, 67, 68):
    out = []; c0 = 0
    for p in A[n]['text'].split('\n\n'):
        if c0 >= 520: break
        out.append(p); c0 += w(p)
    T['f%d' % n] = dict(human='\n\n'.join(out)); print(n, A[n]['title'][:60], c0)
WRITE = """Below is an article. Write your own article for the same readers that makes exactly the same points: your own outline (thesis first, points grouped by theme, in the order you find best), your own sentences, the way you normally write. Every claim, number, condition, reason, example and opinion of the article must be in it, with the same certainty; add none. Leave out adverts, contact details, notes about the author and remarks about the website. About %d words, plain paragraphs, no headings, no lists. Reply with JSON only: {"request": "what a user would type to an assistant to get such an article, one everyday sentence naming subject and readers, without any of its points", "article": "..."}

"""
FRESH = """%s About %d words, plain paragraphs, no headings, no lists. Reply with JSON only: {"article": "..."}"""
def js(t): return json.loads(re.search(r'\{.*\}', t, re.S).group(0), strict=False)
if 1:
    import concurrent.futures as cf, ccheck as c
    src = open('/home/joel/claude-work/hip-test/repo/state/generation/bigger-rewriter-20261226/editor.py').read().split("R = {**json.load")[0]; ns = {}; exec(src, ns); ED = ns['T']
    def un(t):
        try: return max((v for v in js(t).values() if isinstance(v, str)), key=len).strip()
        except Exception: return t.strip()
    def again(f, n=3):
        for i in range(n):
            try: return f()
            except Exception as e: err = e
        print('lost', repr(err)[:200], flush=True)
    def one(k):
        h = T[k]['human']; n = round(len(h.split()) / 10) * 10; a = again(lambda: js(c.ask('claude-sonnet-5-6', WRITE % n + h)))
        if not a: return k, None
        b = again(lambda: js(c.ask('claude-sonnet-5-6', FRESH % (a['request'], n)))); r = dict(human=h, request=a['request'], person=a['article'], model=b['article'])
        for q in ('person', 'model'): r[q + ' edited'] = un(again(lambda: c.ask('claude-opus-5-6', ED + r[q])))
        print(k, {q: len(v.split()) for q, v in r.items()}, r['request'][:110], flush=True); return k, r
    with cf.ThreadPoolExecutor(6) as ex: O = {k: v for k, v in ex.map(one, list(T)) if v}
    json.dump(O, open('fresh.json', 'w'), ensure_ascii=False, indent=1); json.dump({'%s|%s' % (q, k): v[q + ' edited'] for k, v in O.items() for q in ('person', 'model')}, open('t-fresh0.json', 'w'), ensure_ascii=False); print('DONE', len(O))
