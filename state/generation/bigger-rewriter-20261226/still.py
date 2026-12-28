# does each listed problem still stand in the repaired text? One question per problem, so that a new list of other trifles doesn't blur it (Claude Haiku).   python3 still.py PICKS.json OUT.json
import concurrent.futures as cf, json, re, sys, ccheck as c
P13 = json.load(open(sys.argv[1])); I = json.load(open('job12/mend-in13.json')); K = list(P13)
P = """A is a draft. B is an article written from it. Below is a numbered list of problems a checker had found in an earlier version of B (it may call the article "B" and the draft "A"). For every problem say whether it still stands in B as it is now: "gone", "still" or "never" (it isn't really a problem, or too small for a reader to mind).
Then list "new": sentences of B that make no sense or that contradict A and aren't covered by the list, the serious ones only.
Reply with JSON only: {"1":"gone","2":"still",...,"new":["..."]}

A
%s

B
%s

PROBLEMS
%s
"""
def one(k):
    x = I[k.split('mend', 1)[1].split('|', 1)[1]]; L = ['contradicts: ' + str(z) for z in x['lists'].get('wrong') or []] + ['invented: ' + str(z) for z in x['lists'].get('facts added') or []]; n = {}
    for v, t in (('before', x['text']), ('after', P13[k]['text'])):
        for _ in range(3):
            try: n[v] = json.loads(re.search(r'\{.*\}', c.ask('claude-haiku-5-5', P % (x['draft'], t, '\n'.join('%d. %s' % (i, z) for i, z in enumerate(L, 1)))), re.S).group(0)); break
            except Exception as e: err = e
    return k, dict(n=len(L), **n)
with cf.ThreadPoolExecutor(8) as ex: R = dict(ex.map(one, K))
json.dump(R, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1); cnt = lambda v, a: sum(sum(z == a for q, z in r[v].items() if q != 'new') for r in R.values() if v in r)
for v in ('before', 'after'): print(v, {a: cnt(v, a) for a in ('still', 'gone', 'never')}, 'new', sum(len(r[v].get('new') or []) for r in R.values() if v in r), 'texts', sum(v in r for r in R.values()), 'texts with nothing left', sum(not any(z == 'still' for q, z in r[v].items() if q != 'new') and not r[v].get('new') for r in R.values() if v in r))
