# the same with the hard fresh drafts: the points come from an article a person published on the subject before November 2022, found by a web search (web24.json, with source and date).   python3 prep25.py
import json, re, concurrent.futures as cf
import prep24 as p
W = json.load(open('web24.json'))
def one(i):
    A = p.NO['fresh|' + i]; B = W[i]['points']; P = p.js(p.PICK % (p.num(A), p.num(B))); U = [(B[int(x['b']) - 1], x['after']) for x in P['use'] if 0 < int(x['b']) <= len(B)]; return i, dict(A=A, use=U, drop=sorted({int(x) for x in P['commonplace']}))
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(6) as ex: R = dict(ex.map(one, sorted(W)))
    json.dump(R, open('mix25.json', 'w'), ensure_ascii=False, indent=1); O = {}
    for i, x in R.items():
        q = p.G['s0|fresh|' + i]; req = re.search(r'<request>\n(.*?)\n</request>', q, re.S)[1]; n = int(re.search(r'words: about (\d+)', q)[1]); per = n / len(x['A'])
        for arm, L in (('all', p.put(x['A'], x['use'])), ('swap', p.put(x['A'], x['use'], x['drop']))): O['%s|%s' % (arm, i)] = p.head(req, L, 'none', 'none', 'none', min(1700, per * len(L)))
        print(i, 'draft', len(x['A']), 'usable', len(x['use']), 'commonplace', len(x['drop']))
    json.dump(O, open('job24/gen25.json', 'w'), ensure_ascii=False); print(len(O), 'prompts')
