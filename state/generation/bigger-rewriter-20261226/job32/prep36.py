# the other way round: the person's article gives the backbone (its points in its order), and what the draft has beyond it is put in where it belongs. Only numbers are chosen, no note is worded anew.   python3 prep36.py
import json, re, concurrent.futures as cf
import prep24 as p
M = json.load(open('mix33.json')); W = json.load(open('web33.json')); X = json.load(open('mix24.json'))
Q = """Two writers took notes on the same subject. The article will follow E: its points, in its order. D is the draft of the author whose article it will be: whatever D has that E lacks must come in too.

1. For each E point: "drop" it only if it contradicts D, tells of E's own author, firm or place, or has nothing to do with D's subject; otherwise it stays.
2. For each D point that isn't marked (out): if a remaining E point already says it with the same figures, names and conditions, give {"d": n, "same_as": e}. Otherwise give {"d": n, "after": e}, the E point after which it fits best (0 = before the first). Several D points after the same E point come in the order you list them.

Reply with JSON only: {"drop": [{"e": number, "why": "at most six words"}], "d": [...]}

E
%s

D
%s"""
def one(i):
    d = i if '|' in i else 'model|' + i; k = i.split('|')[-1]; A = p.NO[d]; B = W[k]['points'] if k in W else X[k]['B']; C = set(M[i]['cut'])
    for _ in range(3):
        R = p.js(Q % (p.num(B), '\n'.join('%d%s. %s' % (n, ' (out)' if n in C else '', a) for n, a in enumerate(A, 1)))); R = dict(drop=[x for x in R.get('drop', []) if 'e' in x], d=[x for x in R.get('d', []) if 'd' in x and ('after' in x or 'same_as' in x)]); drop = {int(x['e']) for x in R['drop']}; seen = {int(x['d']) for x in R['d']}; miss = [n for n in range(1, len(A) + 1) if n not in C and n not in seen]
        if len(miss) <= 1: break
    N = []; src = []
    for e in range(0, len(B) + 1):
        if e and e not in drop: N.append(B[e - 1]); src.append('E%d' % e)
        for x in R['d']:
            if 'after' in x and int(x['after']) == e and int(x['d']) not in C: N.append(A[int(x['d']) - 1]); src.append('D%d' % int(x['d']))
    return i, dict(notes=N, src=src, drop=R['drop'], same={x['d']: x['same_as'] for x in R['d'] if 'same_as' in x}, missing=miss, share=sum(s[0] == 'E' for s in src) / len(src))
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(9) as ex: R = dict(ex.map(one, M))
    json.dump(R, open('mix36.json', 'w'), ensure_ascii=False, indent=1); O = {}
    for i, x in R.items():
        q = p.G['s0|' + (i if '|' in i else 'model|' + i)]; req = re.search(r'<request>\n(.*?)\n</request>', q, re.S)[1]; per = 20; n = max(400, min(1100, len(x['notes']) * per))
        for a, st in (('b0', ('none', 'none', 'none')), ('b2', ('many', 'many', 'none'))): O['%s|%s' % (a, i)] = p.head(req, x['notes'], *st, n)
        print(i, 'notes', len(x['notes']), 'share of the person %.0f%%' % (100 * x['share']), 'said by both', len(x['same']), 'missing', x['missing'], 'words', n)
    json.dump(dict(O, _n=8), open('job32/gen36.json', 'w'), ensure_ascii=False); print('\n'.join('%s %s' % z for z in zip(R['cc-9f7e9b65a1be6a']['src'], R['cc-9f7e9b65a1be6a']['notes'])))
