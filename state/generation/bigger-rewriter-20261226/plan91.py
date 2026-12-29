# twelve more drafts nothing was tuned on, other kinds of text than H01-H12, and the straight way to the writer's prompts: notes -> about one for 18 words -> commonplaces out -> sections when long -> 36 words for a point. No borrowed points.
# Drafts by GPT and Claude on Joel's plans are test inputs only, never training.   python3 plan91.py drafts | plan
import json, re, sys, concurrent.futures as cf
sys.path.insert(0, 'job12'); import ccheck as c
GPT = 'codex:gpt-6.2-sol'; w = lambda t: len(t.split())
A = {'K01': ('gpt', 'Write an essay of about 700 words on whether school uniforms should be compulsory.'),
 'K02': ('claude', 'Write a blog post of about 650 words on how to start composting in a small flat without a garden.'),
 'K03': ('gpt', 'Write an article of about 700 words on how coffee spread from Ethiopia and Yemen to the rest of the world.'),
 'K04': ('claude', 'Write a newsletter article of about 650 words for owners of small businesses on what to do when customers pay late.'),
 'K05': ('gpt', 'Write an article of about 650 words on why teenagers stay up late and what schools and parents can do about it.'),
 'K06': ('claude', 'Write an article of about 700 words comparing an e-reader with printed books for somebody who reads a lot.'),
 'K07': ('gpt', 'Write a guide of about 1,200 words on giving feedback to employees, for people who have just become managers.'),
 'K08': ('claude', 'Write an explainer of about 1,200 words on how a new vaccine is tested before it is approved, for a general audience.'),
 'K09': ('gpt', 'Write a college essay of about 1,200 words on how social media changes friendships between teenagers.'),
 'K10': ('claude', 'Write a travel guide of about 1,200 words for a weekend in Lisbon on a small budget.'),
 'K11': ('gpt', 'Write a guide of about 1,200 words on growing tomatoes on a balcony.'),
 'K12': ('claude', 'Write an explainer of about 1,200 words on how credit scores work in the United States and how to raise one.')}
def bare(t):   # clock lines and wrappers of the command line programs aren't part of the draft
    t = t.strip()
    if t.startswith('{'):
        try: d = json.loads(t, strict=False); t = max((str(v) for v in d.values()), key=len)
        except Exception: pass
    L = t.split('\n')
    while L and (not L[0].strip() or re.search(r'UTC|GMT|elapsed|\b\d{1,2}:\d\d:\d\d\b', L[0])): L.pop(0)
    while L and (not L[-1].strip() or re.search(r'GH handoff|elapsed|UTC', L[-1])): L.pop()
    return '\n'.join(L).strip()
def draft(k):
    who, q = A[k]
    for _ in range(3):
        t = bare(c.ask(GPT if who == 'gpt' else 'claude-sonnet-5-6', q + ' Reply with the article only.'))
        if w(t) > 400: break
    return k, dict(by=GPT if who == 'gpt' else 'claude-sonnet-5-6', request=q, text=t)
CUT = """Below are the numbered points of a draft. You are its editor and will tighten it before it is written out, as a good magazine editor would. Name the points that don't need room of their own, each with its kind:
known: every adult reader of such an article knows it before reading
repeats: another point says the same (give the number of that point)
frame: it only announces, sums up, closes, praises the subject or sets a scene that says nothing about it
example: one more example where others already show it
side: a true piece of information the reader may not know, but beside the main line; it can go along in one clause with the point before it
Everything else keeps its own room: what the author concludes or recommends, every step, condition, limit, warning, figure and name a reader needs, the reasons, and the examples that show something. Be strict with "known": a definition, a stage of a process, a consequence or a cause is only known if a teenager could have said it.
About four of every ten points usually don't need room of their own.

Reply with JSON only: {"cut": [{"n": number, "kind": "known, repeats, frame, example or side", "why": "at most six words"}]}

DRAFT
%s"""
if sys.argv[1] == 'drafts':
    with cf.ThreadPoolExecutor(6) as ex: R = dict(ex.map(draft, A))
    F = json.load(open('fresh60.json')); F.update(R); json.dump(F, open('fresh60.json', 'w'), ensure_ascii=False, indent=1)
    for k, x in R.items(): print(k, x['by'], w(x['text']), '|', x['text'][:80].replace('\n', ' / '), '...', x['text'][-80:].replace('\n', ' / '))
else:
    from notes7 import P, parse
    import prep24 as p, prep26 as q26, sect45 as s, coarse65 as z
    from build13 import hard
    room = lambda r, y: 36 * len(y['notes']) + 14 * sum(r['extra'][j - 1] for j in y['notes'])
    F = json.load(open('fresh60.json')); M = json.load(open('mix67.json')); H = json.load(open('mix63.json')); only = sys.argv[2:] or list(A)
    GO = """Below are the numbered points of a draft, in order. The article made from it has room for only %d of them; the others go along in one clause with the point before them, so that nothing gets lost. Name the %d points that need room of their own least: small additions, illustrations, a second figure or place in a row, a side remark, the reason that is clear in half a sentence. Never the first point.
Reply with JSON only: {"along": [numbers]}

DRAFT
%s"""
    def lay(k, q, L, cut, along):   # a point that goes along is put behind its neighbour in the same note
        N = []; extra = []; wait = []
        for i, t in enumerate(L, 1):
            if i in along:
                if N: N[-1] += '; ' + t; extra[-1] += 1
                else: wait.append(t)
            elif i not in cut: N.append('; '.join(wait + [t])); extra.append(len(wait)); wait = []
        r = dict(notes=N, extra=extra, src=['D'] * len(N), cut=[L[i - 1] for i in sorted(cut - along)]); p.G['s0|fresh|' + k] = '<request>\n%s\n</request>' % q; total = 36 * len(N) + 14 * sum(extra)
        r['sections'] = s.sections('fresh|' + k, r)[0] if total > 1050 else [dict(heading='', request=q, notes=list(range(1, len(N) + 1)))]; return r
    def one(k):
        for _ in range(4):
            q, N = parse(c.ask('claude-sonnet-5-6', P % F[k]['text']))
            if q and len(N) > 10: break
        W = w(F[k]['text']); n = round(W / 18); L = [t for _, t in N]
        if len(L) > 1.2 * n:
            for _ in range(3):
                R = p.js(z.P % (n, p.num(L))); R = [str(r) for r in R] if isinstance(R, list) else []
                if .7 * n < len(R) < 1.25 * n: L = R; break
        ok = lambda i: 0 < i <= len(L)
        # ho: cut hard, as for H01-H12, but never a figure, a name or a quotation
        old = {int(e['n']) for e in p.js(q26.CUT % p.num(L))['cut']}; old = {i for i in old if ok(i)}; ho = lay(k, q, L, old, {i for i in old if hard(L[i - 1])})
        # hb: only what everybody knows, repeats and frames go; what else is too much for 1.35 times the draft's length goes along with its neighbour
        kind = {int(e['n']): str(e.get('kind', '')).lower() for e in p.js(CUT % p.num(L))['cut']}; along = {i for i, e in kind.items() if ok(i) and (e.startswith('side') or hard(L[i - 1]) and not e.startswith('repeats'))}; cut = {i for i in kind if ok(i)} - along
        own = [i for i in range(1, len(L) + 1) if i not in cut | along]; much = 36 * len(own) + 14 * len(along) - 1.35 * W; y = round(much / 22)
        if y > 0:
            S = p.js(GO % (len(own) - y, y, '\n'.join('%d. %s' % (i, L[i - 1]) for i in own))); S = S['along'] if isinstance(S, dict) else S; along |= {int(i) for i in S if int(i) in own and int(i) != own[0]}
        return k, dict(ho=ho, hb=lay(k, q, L, cut, along)), len(L)
    with cf.ThreadPoolExecutor(6) as ex: R = list(ex.map(one, only))
    O = {}
    for k, X, n in R:
        for a, r in X.items():
            M['%s|fresh|%s' % (a, k)] = r
            for i, y in enumerate(r['sections'], 1): O['%s|fresh|%s|%d' % (a, k, i)] = p.head(y['request'], [r['notes'][j - 1] for j in y['notes']], 'many', 'many', 'none', room(r, y))
            print(a, k, 'draft', w(F[k]['text']), 'notes', n, 'cut', len(r['cut']), 'own room', len(r['notes']), 'along', sum(r['extra']), 'words', sum(room(r, y) for y in r['sections']), 'sections', [len(y['notes']) for y in r['sections']], r['cut'][:4])
    json.dump(M, open('mix67.json', 'w'), ensure_ascii=False, indent=1); json.dump(dict(O, _n=8), open('job80/gen91.json', 'w'), ensure_ascii=False); print(len(O), 'prompts')
