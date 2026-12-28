# Do points out of a person's article carry a model's draft on the same subject? Twelve subjects of 27 Dec 04:20 (a person's article and a model's own on the same subject).
# Test inputs only (Claude Sonnet on the plan notes, chooses and places the points; it writes no text for training).   python3 prep24.py
import json, re, sys, os, random, concurrent.futures as cf
import ccheck as c
sys.path.insert(0, 'job13'); from build13 import head
M = os.environ.get('M', 'claude-sonnet-5-6'); T = json.load(open('t-gh.json')); NO = json.load(open('job18/notes18.json')); G = json.load(open('job18/gen18.json')); w = lambda t: len(t.split())
S = sorted(k.split('|')[1] for k in NO if k.startswith('model|cc-')); text = lambda x: x if isinstance(x, str) else x.get('text') or x.get('t') or x.get('article')
def js(p, tries=3):
    for _ in range(tries):
        try: return json.loads(re.search(r'[\[{].*[\]}]', c.ask(M, p), re.S).group(0), strict=False)
        except Exception as e: err = e
    raise RuntimeError(repr(err)[:200])
NOTE = """Take notes of the article below, the way somebody does who will write his own article from them: every claim, reason, condition, example, aside, comparison and turn of thought that says something, in the article's order, one per line, each in 4 to 18 words of your own, no sentence copied. Leave out greetings, adverts and remarks about the website. Reply with a JSON list of strings only.

ARTICLE
%s"""
PICK = """Two writers took notes for an article on the same subject. The article will be made from A. B holds points of somebody else on the subject.

Which points of B could stand in the article too? A point can stand when it fits what A says, contradicts nothing in A, isn't in A already (not even in other words) and isn't an experience, a job, a firm or a place of B's own author. Order them: first those a reader would remember, because they are concrete, unexpected, or say why something is so; last the ordinary ones. Give for each the number of the A point after which it belongs.
Then name the points of A that every reader knows before reading, most commonplace first, at most as many as there are usable B points. Never a figure, name, condition, warning or step that is needed.
Reply with JSON only: {"use": [{"b": number, "after": number}], "commonplace": [numbers of A]}

A
%s

B
%s"""
MORE = """Below are somebody's notes for an article. Add %d further points that aren't in them yet and that a reader would remember: concrete, unexpected, or saying why something is so; asides, comparisons and rarer references too. Nothing that contradicts the notes, no invented studies or figures, no experiences of your own. Each in 4 to 18 words, in the manner of the notes. Give for each the number of the note after which it belongs. Reply with JSON only: [{"point": "...", "after": number}]

NOTES
%s"""
num = lambda L: '\n'.join('%d. %s' % (i, s) for i, s in enumerate(L, 1))
def put(A, X, drop=()):   # X: [(text, after)]
    O = []
    for i, a in enumerate([None] + A):
        if a is not None and i not in drop: O.append(a)
        O += [t for t, k in X if max(0, min(len(A), int(k))) == i]
    return O
def one(i):
    A = NO['model|' + i]; B = [str(x) for x in js(NOTE % text(T['person|' + i]))]; P = js(PICK % (num(A), num(B))); U = [(B[int(x['b']) - 1], x['after']) for x in P['use'] if 0 < int(x['b']) <= len(B)]; n = len(U); drop = {int(x) for x in P['commonplace']}; Q = [(x['point'], x['after']) for x in js(MORE % (n, num(A)))][:n]; k = max(1, round(len(A) / 4)); return i, dict(A=A, B=B, use=U, drop=sorted(drop), more=Q, k=k)
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(6) as ex: R = dict(ex.map(one, S))
    json.dump(R, open('mix24.json', 'w'), ensure_ascii=False, indent=1); O = {}
    for i, x in R.items():
        p = G['s0|model|' + i]; req = re.search(r'<request>\n(.*?)\n</request>', p, re.S)[1]; n = int(re.search(r'words: about (\d+)', p)[1]); a = len(x['A']); per = n / a
        for arm, L in (('model', x['A']), ('few', put(x['A'], x['use'][:x['k']])), ('all', put(x['A'], x['use'])), ('swap', put(x['A'], x['use'], x['drop'])), ('own', put(x['A'], x['more'])), ('person', x['B'])): O['%s|%s' % (arm, i)] = head(req, L, 'none', 'none', 'none', min(1400, per * len(L)))
        print(i, 'model', a, 'person', len(x['B']), 'usable', len(x['use']), 'commonplace', len(x['drop']), '| first:', '; '.join(t for t, _ in x['use'][:3])[:200])
    os.makedirs('job24', exist_ok=True); json.dump(O, open('job24/gen24.json', 'w'), ensure_ascii=False); print(len(O), 'prompts')
