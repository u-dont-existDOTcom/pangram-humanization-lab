# general articles by people (nobody's own story, no one place or firm), never used in training: does a person's content still pass when it is as general as what a model makes up?
#   python3 genhum.py list        python3 genhum.py write REPO/ccheck-dir ID...
import json, random, re, sys
sys.path.insert(0, '/home/joel/claude-work/hip-test/repo/state/generation/bigger-rewriter-20261226'); P = '/mnt/hdd/home/joel/claude-train/people-src/'
K = {x['id']: x for x in map(json.loads, open(P + 'kinds.jsonl'))}; T = {}
for f in ('pool.jsonl', 'poollong.jsonl'):
    for x in map(json.loads, open(P + f)): T[x['id']] = x
used = {json.loads(l)['id'] for f in ('job/train5.jsonl', 'job/train2.jsonl') for l in open(f)}
def cand():
    L = [k for k, x in K.items() if k in T and k not in used and (x['general'] or 0) >= 8 and x['prose'] >= 8 and x['whole'] and 330 <= len(T[k]['human'].split()) <= 620 and T[k]['date'] < '2022-11']; random.Random(9).shuffle(L); site = set(); O = {}
    for k in L:
        s = re.sub(r'^www\.', '', T[k]['url'].split('/')[0]); q = K[k]['kind']
        if s in site or q not in ('how-to or advice', 'essay or opinion', 'business or workplace', 'explainer'): continue
        t = T[k]['human']; me = len(re.findall(r"\b(?:I|I'm|I've|my|we|our|us)\b", t)) / len(t.split())
        if me > .012: continue
        site.add(s); O.setdefault(q, []).append((k, s, t))
    return O
if sys.argv[1] == 'list':
    for q, L in cand().items():
        print('##', q, len(L))
        for k, s, t in L[:11]: print(k, s, len(t.split()), '|', ' '.join(t.split()[:45]), '[...]', ' '.join(t.split()[-14:]))

WRITE = """Below is an article. Write your own article for the same readers that makes exactly the same points: your own outline (thesis first, points grouped by theme, in the order you find best), your own sentences, the way you normally write. Every claim, number, condition, reason, example and opinion of the article must be in it, with the same certainty; add none. Leave out adverts, contact details, notes about the author and remarks about the website. About %d words, plain paragraphs, no headings, no lists. Reply with JSON only: {"request": "what a user would type to an assistant to get such an article, one everyday sentence naming subject and readers, without any of its points", "article": "..."}

"""
FRESH = """%s About %d words, plain paragraphs, no headings, no lists. Reply with JSON only: {"article": "..."}"""
def js(t): return json.loads(re.search(r'\{.*\}', t, re.S).group(0), strict=False)
if sys.argv[1] == 'write':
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
    with cf.ThreadPoolExecutor(6) as ex: O = {k: v for k, v in ex.map(one, sys.argv[2:]) if v}
    json.dump(O, open('genhum.json', 'w'), ensure_ascii=False, indent=1); json.dump({'%s|%s' % (q, k): v[q + ' edited'] for k, v in O.items() for q in ('person', 'model')}, open('t-gh.json', 'w'), ensure_ascii=False); print('DONE', len(O))
