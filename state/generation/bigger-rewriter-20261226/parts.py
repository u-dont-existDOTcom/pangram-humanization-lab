# a text that passes and its repaired version that doesn't: which repairs can stay? The differences are cut into single places; versions with a part of them are read.
#   python3 parts.py cut BASE.json REPAIRED.json STATE.json                     {id: text} twice -> places of difference
#   python3 parts.py ask STATE.json OUT_CHECKS.json                              next versions to read (halves of what is still open, each on top of what has been accepted)
#   python3 parts.py take STATE.json READ.json                                   READ: {key: percent}; accepts parts that stay at 100, splits the others
#   python3 parts.py now STATE.json OUT.json                                     the best versions, with everything that has been accepted
import difflib, hashlib, json, re, sys
J = lambda f: json.load(open(f)); h = lambda t: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest())
def toks(t): return re.findall(r'[^\n]+?(?:[.!?]["”’)]*(?=\s)|(?=\n)|$)\s*|\n+', t)
def build(x, keep):
    O = []
    for z in x['seq']:
        if z[0] == '=': O.append(z[1])
        else: O.append(z[2] if z[3] in keep else z[1])
    return re.sub(r'\n{3,}', '\n\n', ''.join(O)).strip()
what = sys.argv[1]
if what == 'cut':
    A, B = J(sys.argv[2]), J(sys.argv[3]); S = {}
    for d in B:
        a, b = toks(A[d]), toks(B[d]); assert ''.join(a) == A[d] and ''.join(b) == B[d], d; seq = []; n = 0
        for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op == 'equal': seq.append(['=', ''.join(a[i:j])])
            else: seq.append(['x', ''.join(a[i:j]), ''.join(b[k:l]), n]); n += 1
        if n: S[d] = dict(seq=seq, n=n, yes=[], no=[], open=[list(range(n))] if n == 1 else [list(range(0, n // 2)), list(range(n // 2, n))], log=[]); assert build(S[d], []) == A[d].strip() and build(S[d], range(n)) == re.sub(r'\n{3,}', '\n\n', B[d]).strip(), d; print(d, n, 'places')
    json.dump(S, open(sys.argv[4], 'w'), ensure_ascii=False, indent=1)
elif what == 'ask':
    S = J(sys.argv[2]); O = {}
    for d, x in S.items():
        for g in x['open'][:3]: O['q%s|%s' % ('.'.join(map(str, g)), d)] = h(build(x, x['yes'] + g))
    json.dump(O, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); print(list(O), sum(-(-len(v['text'].split()) // 100) for v in O.values()), 'credits')
elif what == 'take':
    S = J(sys.argv[2]); R = J(sys.argv[3])
    for d, x in S.items():
        got = {tuple(map(int, k.split('|')[0][1:].split('.'))): p for k, p in R.items() if k.split('|')[1] == d}
        if not got: continue
        x['log'].append({'.'.join(map(str, g)): p for g, p in got.items()}); ok = sorted([g for g, p in got.items() if p == 100], key=len, reverse=True); rest = [g for g in x['open'] if tuple(g) not in got]
        if ok: x['yes'] += list(ok[0]); rest = [list(g) for g in ok[1:]] + rest   # one part is accepted at a time; the others are read again on top of it
        for g, p in got.items():
            if p == 100: continue
            if len(g) == 1: x['no'] += list(g)
            else: rest += [list(g[:len(g) // 2]), list(g[len(g) // 2:])]
        x['open'] = rest; print(d, 'accepted', len(x['yes']), 'refused', len(x['no']), 'open', sum(map(len, rest)), 'of', x['n'])
    json.dump(S, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
else:
    S = J(sys.argv[2]); json.dump({d: build(x, x['yes']) for d, x in S.items()}, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); print({d: '%d of %d' % (len(x['yes']), x['n']) for d, x in S.items()})
