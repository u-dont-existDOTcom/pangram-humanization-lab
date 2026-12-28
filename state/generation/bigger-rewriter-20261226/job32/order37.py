# is it the person's order or the person's points? The very same notes as b2, put in a model's order instead (notes shuffled first; only numbers are chosen).   python3 order37.py
import json, re, random, concurrent.futures as cf
import prep24 as p
M = json.load(open('mix36.json')); G = json.load(open('job32/gen36.json'))
Q = """These are the notes for an article, in no order. Put them into the best order for the article: a sensible beginning, points that belong together next to each other, each thing where the reader needs it, a good end. Use every note exactly once. Reply with a JSON list of the note numbers only.

THE ARTICLE THAT WAS ASKED FOR
%s

NOTES
%s"""
def one(i):
    N = M[i]['notes']; I = list(range(len(N))); random.Random(i).shuffle(I); req = re.search(r'<request>\n(.*?)\n</request>', G['b2|' + i], re.S)[1]
    for _ in range(3):
        R = [int(x) for x in p.js(Q % (req, p.num([N[j] for j in I])))]; R = list(dict.fromkeys(x for x in R if 0 < x <= len(I)))
        if len(R) >= len(I) - 1: break
    return i, [I[x - 1] for x in R], len(I)
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(9) as ex: R = list(ex.map(one, M))
    O = {}; K = {}
    for i, L, n in R:
        n2 = int(re.search(r'words: about (\d+)', G['b2|' + i])[1]); req = re.search(r'<request>\n(.*?)\n</request>', G['b2|' + i], re.S)[1]; O['s2|' + i] = p.head(req, [M[i]['notes'][j] for j in L], 'many', 'many', 'none', n2); S = [M[i]['src'][j] for j in L]; K[i] = dict(notes=[M[i]['notes'][j] for j in L], src=S)
        E = [int(s[1:]) for s in S if s[0] == 'E']; inv = sum(a > b for x, a in enumerate(E) for b in E[x + 1:]) / max(1, len(E) * (len(E) - 1) / 2); print(i, len(L), 'of', n, 'pairs of the person\'s points turned round %.0f%%' % (100 * inv))
    json.dump(dict(O, _n=8), open('job32/gen37.json', 'w'), ensure_ascii=False); json.dump(K, open('mix37.json', 'w'), ensure_ascii=False, indent=1)
