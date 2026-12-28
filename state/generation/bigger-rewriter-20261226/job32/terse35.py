# the plan's notes were whole sentences and the writer copied them (83% of its words): the same plan as jottings, so that the wording has to be the writer's own.   python3 terse35.py
import json, re, concurrent.futures as cf
import prep24 as p
M = json.load(open('mix33.json'))
T = """Below are the notes of a plan for an article, whole sentences. Turn each into a jotting, as in a writer's notebook: 3 to 11 words, no full sentence, no articles where they can go, catchwords instead of phrases, other words than the note's where a plain one does. Keep every figure, name, condition and warning, and the word that shows how it hangs together with the one before (because, so, but, e.g., unlike). Same number of notes, same order.

Examples of the manner:
- wide trousers need height or slim toe, else fabric swallows foot
- suede fine on dry day, not in downpour
- yelping often fails, may make biting worse
- 10 extra years = half of final balance

Reply with a JSON list of strings only.

NOTES
%s"""
def one(i):
    L = [r['note'] for r in M[i]['plan']]
    for _ in range(3):
        R = [str(x).lstrip('- ').strip() for x in p.js(T % p.num(L))]
        if len(R) == len(L): return i, R
    raise RuntimeError('count %s' % i)
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(9) as ex: R = dict(ex.map(one, M))
    json.dump(R, open('mix35.json', 'w'), ensure_ascii=False, indent=1); O = {}
    for i, L in R.items():
        d = i if '|' in i else 'model|' + i; q = p.G['s0|' + d]; req = re.search(r'<request>\n(.*?)\n</request>', q, re.S)[1]; n = max(350, min(1100, sum(len(r['note'].split()) for r in M[i]['plan']) * 1.55))
        for a, st in (('t0', ('none', 'none', 'none')), ('t2', ('many', 'many', 'none'))): O['%s|%s' % (a, i)] = p.head(req, L, *st, n)
    json.dump(dict(O, _n=12), open('job32/gen35.json', 'w'), ensure_ascii=False); print(len(O)); print('\n'.join(R['fresh|F08'][:16]))
