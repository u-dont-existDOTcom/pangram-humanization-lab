# texts that begin Human and turn: keep the beginning, let the writer go on from there.   python3 contprep.py OUT.json
import json, re, sys
F = '../repo/state/generation/bigger-rewriter-20261226/checks%s.json'; G = json.load(open('job8/gen7ms.json')); V = json.load(open('job11/shapes11.json'))
S = '''47 pick|ms|nb|B003#5 1743
48 ms|nb|B014#14 2617
53 shape|v3|nb|B014#8 1526
54 shape|v3|nb|B014#27 4220
47 random|ms|nb|B041#10 923
52 half10|h1|nb|B041#42 805
51 half|nb|B045#43 4657
54 shape|v3|nb|B045#23 4584
50 ms|model|cc-b6845469d93f7e#114 1302
54 shape|v1|model|cc-b6845469d93f7e#8 3382
53 shape|v3|nb|B031#24 2296
53 shape|v3|nb|B020#19 804
54 shape|v2|nb|B020#19 2221
47 pick|ms|model|cc-69394d8774760a#7 1101'''.split('\n'); O = {}
for l in S:
    n, rest = l.split(' ', 1); k, e = rest.rsplit(' ', 1); t = json.load(open(F % n))[k]['text']; h = t[:int(e)]; ends = [m.end() for m in re.finditer(r'[.!?:”"’)]*[.!?][”"’)]*(?=\s)', t) if m.end() <= int(e) + 3]; para = [m.start() for m in re.finditer(r'\n+', h)]
    c = max(ends); q = [p for p in para if p >= .75 * int(e)]; c = max(q) if q else c
    b = k.split('#')[0]; p = V[b.split('|', 1)[1]] if b.startswith('shape|') else G['ms|' + '|'.join(b.split('|')[-2:])]; pre = t[:c].rstrip(); O['c14|%s~%s' % (b, k.split('#')[1])] = dict(prompt=p, prefix=pre, was=len(t.split()))
    print(k, e, '->', len(pre), 'of', len(t), '|', pre[-70:].replace('\n', ' / '), '||', t[c:c + 60].replace('\n', ' / '))
json.dump(O, open(sys.argv[1], 'w'), ensure_ascii=False); print(len(O), [x['prompt'][-40:] for x in O.values()][:2])
