# PLAN-TASTE.md, part 2: does an opening that reads human carry GPT through the rest?   python3 ledt.py OUT.json
import concurrent.futures as cf, hashlib, json, re, sys
sys.argv, OUT = [sys.argv[0], 'x'], sys.argv[1]
src = open('loopt.py').read(); exec(src[:src.index("if sys.argv[1] == 'serious'")])
A, B, G = J('best280.json'), J('best260.json'), J('gc.json'); w = lambda t: len(t.split())
def opening(t, n=230):   # whole paragraphs until there are 230 words
    P = [p for p in re.split(r'\n\s*\n', t) if p.strip()]; O = []
    while P and w(' '.join(O)) < n: O.append(P.pop(0))
    return '\n\n'.join(O)
joel = G['joel']; i = joel.index('Even with the discounts'); S = {'joel%d|N13' % k: ('N13', joel[:i].strip()) for k in (1, 2, 3)}
for d in 'N02 N08 N22 N27 N33 N39 N44'.split(): assert A[d]['pct'] == 100; S['n24|' + d] = (d, opening(A[d]['text']))
for d in 'N14 N19'.split(): assert B[d]['pct'] == 100; S['n24|' + d] = (d, opening(B[d]['text']))
GO = HEAD + RULE + """

He has begun the next text himself. His beginning stays word for word. Go on from his last sentence to the end, with what is left of the draft that a reader still needs, in the way he talks there: as long or short as his sentences are, as plain, the same words for the same things, the same distance to the reader. Your first sentence answers what his last one leaves open. About %d words. Your part only, nothing before or after it.

DRAFT
%s

HIS BEGINNING
%s"""
def one(k):
    d, o = S[k]; D = F[d]['text']; ex = examples(k) if d != 'N13' else examples(k).split('\n\n--- 10, a whole text')[0]   # N13: his whole text may not be shown
    t = clean(cc.ask(GPT, GO % (ex, max(300, round(1.2 * w(D))) - w(o), D, o))); t = o + '\n\n' + t; s = serious(d, t); print(k, 'opening', w(o), 'whole', w(t), 'draft', w(D), 'serious', len(s), flush=True); return k, dict(text=t, opening=len(o), serious=s, sha256=hashlib.sha256(t.encode()).hexdigest())
with cf.ThreadPoolExecutor(5) as e: R = dict(e.map(one, S))
json.dump(R, open(OUT, 'w'), ensure_ascii=False, indent=0); print(sum(-(-w(x['text']) // 100) for x in R.values()), 'credits DONE')
