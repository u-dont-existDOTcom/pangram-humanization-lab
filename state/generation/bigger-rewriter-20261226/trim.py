# PLAN-LENGTH.md, part A: an editor shortens a text by cutting only (whole sentences, or words inside a sentence); a reader and the strict judge say what came apart, and sentences come back.
#   python3 trim.py IN.json OUT.json LOG.json [TIMES]      IN/OUT: {id: text}; TIMES: how long at most, against the draft (1.1)
import concurrent.futures as cf, json, re, statistics as st, sys
A = sys.argv; sys.argv = [A[0], 'x', 'x']
import ccheck as cc
from factmend import js, judge
from source76 import F
GPT, SON = 'codex:gpt-6.2-sol', 'claude-sonnet-5-6'; w = lambda t: len(t.split()); TIMES = float(A[4]) if len(A) > 4 else 1.1
toks = lambda t: re.findall(r'[^\n]+?(?:[.!?]["”’)]*(?=\s)|(?=\n)|$)\s*|\n+', t); words = lambda t: re.findall(r"[\w’'%$.,-]*\w", t.lower())
P = """ARTICLE was written from an author's draft (ORIGINAL) and came out too long: %d words, the author wants about %d. Shorten it by cutting only. Its sentences are numbered. You may take out whole sentences, or words inside a sentence. You may not write, change or move a word (only the capital letter and the punctuation where a cut makes it necessary).

Take out first: what is said again although another place says it; sentences that only announce, sum up, comment or say that something matters; explanations, examples and asides that the ORIGINAL doesn't have; then the weaker of two sentences that do the same job.
Keep: every point, figure, name, condition, reason and warning of the ORIGINAL, each said once; the statement that something is fictional, if it is there; whatever a later sentence points back to with "that", "this", "it", "also", "but". Headings stay unless their whole part goes.
What is left has to read on without a gap, from sentence to sentence and from paragraph to paragraph. Leave the sentences that sound like somebody talking rather than the smooth ones, where both would do.

Reply with JSON only: {"cut": [numbers of the sentences that go], "shorten": [{"n": number, "new": "the sentence with words taken out"}]}

ORIGINAL
%s

ARTICLE
%s"""
R = """Read this ARTICLE as somebody who sees it for the first time. Sentences have been taken out of it. Name every place where one notices: a "this", "that", "it", "also", "but", "so" without what it belongs to; a person or thing that nobody has introduced; a jump that leaves the reader behind; an answer without its question. Nothing else, no matters of style. If there is none, reply {"gaps": []}.
Reply with JSON only: {"gaps": [{"n": number of the sentence that doesn't connect, "why": "at most twelve words"}]}

ARTICLE
%s"""
B = """An ARTICLE was shortened by cutting sentences; some of it came apart. Under WHAT IS LEFT are the sentences that still stand, under TAKEN OUT the ones that were cut, all with their old numbers. Decide what comes back, or what else has to go, so that every item of the LIST is settled. As little as possible comes back: one sentence for one item, the shortest that does it; if the sentence that doesn't connect says nothing the ORIGINAL needs, take it out instead. You may not write a word.
Reply with JSON only: {"back": [numbers], "cut": [numbers]}

ORIGINAL
%s

WHAT IS LEFT
%s

TAKEN OUT
%s

LIST
%s"""
def sub(a, b):   # b is a with words taken out
    i = 0
    for x in b:
        while i < len(a) and a[i] != x: i += 1
        if i == len(a): return False
        i += 1
    return True
def cap(s): return re.sub(r'^(\W*)(\w)', lambda m: m[1] + m[2].upper(), s, count=1)
def build(T, N, gone, short):
    O = []
    for i, x in enumerate(T):
        n = N.get(i)
        if n is None: O.append(x)
        elif n in gone: continue
        else: O.append(short.get(n, x))
    t = ''.join(O); return re.sub(r'\n{3,}', '\n\n', re.sub(r'[ \t]+\n', '\n', t)).strip()
def one(j):
    d, t = j; src = F[d]['text']; T = toks(t); N = {}; [N.__setitem__(i, len(N) + 1) for i, x in enumerate(T) if x.strip()]; S = {n: T[i] for i, n in N.items()}; aim = round(TIMES * w(src)); log = dict(words=[w(src), w(t)], refused=0)
    num = lambda L: {int(x) for x in L or [] if str(x).isdigit() and int(x) in S}
    show = lambda gone, short: ''.join(x if N.get(i) is None else '' if N[i] in gone else '[%d] %s' % (N[i], short.get(N[i], x)) for i, x in enumerate(T))
    best = None
    for _ in range(2):   # two proposals, the one nearer to the length without going under the draft by a tenth
        x = js(GPT, P % (w(t), round(w(src) * min(TIMES, 1.05)), src, show(set(), {})), r'\{', r'\}') or {}; gone = num(x.get('cut')); short = {}
        for y in x.get('shorten') or []:
            if not isinstance(y, dict) or not str(y.get('n', '')).isdigit() or int(y['n']) not in S or int(y['n']) in gone: continue
            n = int(y['n']); new = str(y.get('new', '')).strip()
            if new and sub(words(S[n]), words(new)): short[n] = cap(new) + (re.search(r'\s*$', S[n])[0] or '')
            else: log['refused'] += 1
        k = w(build(T, N, gone, short)); off = abs(k - w(src)) + (200 if k < .9 * w(src) else 0)
        if best is None or off < best[0]: best = (off, gone, short)
    _, gone, short = best; log['first'] = w(build(T, N, gone, short)); log['rounds'] = []
    for r in range(3):
        u = build(T, N, gone, short); g = (js(SON, R % show(gone, short), r'\{', r'\}') or {}).get('gaps') or []; m = judge(d, u)
        I = ['sentence %s doesn\'t connect: %s' % (z.get('n'), z.get('why')) for z in g if isinstance(z, dict)] + ['missing now, a point of the ORIGINAL: ' + z for z in m['missing']] + ['says something else than the ORIGINAL: ' + z for z in m['changed'] if r == 0]
        log['rounds'].append(dict(words=w(u), gaps=len(g), new=len(m['new']), changed=len(m['changed']), missing=len(m['missing']), items=I))
        if not I or r == 2: break
        x = js(GPT, B % (src, show(gone, short), '\n'.join('[%d] %s' % (n, S[n].strip()) for n in sorted(gone)) or '(nothing)', '\n'.join('- ' + z for z in I)), r'\{', r'\}') or {}
        back = num(x.get('back')) & gone; more = num(x.get('cut')) - gone
        if not back and not more: break
        gone = (gone - back) | more
    return d, build(T, N, gone, short), log
if __name__ == '__main__':
    D = json.load(open(A[1]))
    with cf.ThreadPoolExecutor(6) as ex: X = list(ex.map(one, D.items()))
    json.dump({d: t for d, t, _ in X}, open(A[2], 'w'), ensure_ascii=False); json.dump({d: l for d, _, l in X}, open(A[3], 'w'), ensure_ascii=False, indent=1)
    for d, t, l in X: print(d, 'draft %d, was %d, first cut %d, now %d = %.2f times | refused %d | gaps, made up, different, missing' % (*l['words'], l['first'], w(t), w(t) / l['words'][0], l['refused']), ' -> '.join('%d %d %d %d' % (z['gaps'], z['new'], z['changed'], z['missing']) for z in l['rounds']))
    print('mean %.2f times' % st.mean(w(t) / l['words'][0] for _, t, l in X)); print('DONE')
