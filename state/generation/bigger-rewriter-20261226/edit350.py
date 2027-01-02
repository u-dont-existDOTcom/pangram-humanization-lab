# PLAN-TASTE.md, part 10: which of GPT's edited versions goes to the writer, and what an editor may not do is taken back.   python3 edit350.py
#   the last version the readers kept that is at most half as long again as the draft, otherwise the first; then what `serious` finds is mended by GPT, smallest change, and looked for again, at most four times
import concurrent.futures as cf, json, re, sys
sys.argv = ['x', 'x']; src = open('loopt.py').read(); exec(src[:src.index("if sys.argv[1] == 'serious'")])
MEND = """An editor turned DRAFT into EDITED. In the places listed he did what he may not do: he made something up, turned a statement round or dropped a warning. Put only these places right, with the smallest change; everything else stays word for word. Nothing new. If a made-up thing can simply go, let it go. Reply with the whole corrected text only.

DRAFT
%s

EDITED
%s

PLACES
%s"""
def one(d):
    L = J('lp350/%s.json' % d); n = w(F[d]['text']); K = [x for x in L if x['kept'] and w(x['text']) <= 1.5 * n]; x = K[-1] if K else L[0]; t = x['text']; log = []
    for r in range(4):
        s = [y for y in serious(d, t)]; log.append(len(s))
        if not s or s == ['no answer']: break
        v = clean(cc.ask(GPT, MEND % (F[d]['text'], t, '\n'.join('- ' + y for y in s)))); v = re.sub(r'^\S*\d{4}[^\n]*UTC[^\n]*\n+', '', v)
        if .7 * w(t) < w(v) < 1.2 * w(t): t = v
    return d, t, x['r'], log
with cf.ThreadPoolExecutor(4) as e: A = list(e.map(one, J('ids350.json')))
for d, t, r, log in A: print(d, 'round', r, 'words', w(t), 'of', w(F[d]['text']), '%.2f' % (w(t) / w(F[d]['text'])), 'serious', log, '|', t[:90].replace('\n', ' / '))
json.dump({d: t for d, t, _, _ in A}, open('plain350.json', 'w'), ensure_ascii=False, indent=0); print('READY plain350')
