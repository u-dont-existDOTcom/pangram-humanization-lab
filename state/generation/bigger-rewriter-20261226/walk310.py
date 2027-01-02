# PLAN-TASTE.md, part 5: fuller notes of the edited text; the writer in one go, or step by step, each step held against the EDITED TEXT itself. No Pangram in it.
#   python3 walk310.py prompts | pick | start | ask STEP GEN.json | take STEP GEN-OUT.json | end
import collections, concurrent.futures as cf, hashlib, json, os, re, statistics as st, sys
import ccheck as cc
from prep24 import head
J = lambda f: json.load(open(f)); w = lambda t: len(t.split()); S = 'state310.json'; RUN = '/mnt/hdd/home/joel/claude-train/run310/out/texts/'; SON = 'claude-sonnet-5-6'
O = J('plain297.json'); E = {'N25a': O['ta5|N25'], 'N25g': O['tg3|N25'], 'N50g': O['tg3|N50'], 'N50a': O['ta4|N50'], 'N19g': O['tg0|N19'], 'N13j': J('gc.json')['joel']}
NOTE = """Make notes of this text for a writer who will write it anew and never sees it. One note for each step of the thought, in the order of the text, 8 to 20 words each. Jot them down in your own words: no full sentence, no phrase taken over from the text. But somebody who reads only the note has to get the point exactly right: who does it, to what, under which condition, what follows from it, and whether it is so, might be so, or is only an example or a question. Where a point follows from the one before, begin with so / but / because / example / question. Keep every name, figure, condition and example. No abbreviations the text doesn't have, no = or → where words would be clearer. Nothing new, no remark about the text.
Reply with JSON only: {"request": "what the text is and for whom, one sentence, beginning with Write", "notes": ["...", "..."]}

TEXT
%s"""
JU = re.search(r'JU = """(.*?)"""', open('speak301.py').read(), re.S)[1]
P = """EDITED is a text its author has approved, sentence by sentence with numbers. Another writer writes it anew from notes, without seeing it. SO FAR is what he has written up to now. Under CONTINUATIONS you find %d ways to go on, of which one will be kept. Judge what they say, never tone, loose wording or style. For each continuation list:
says: the numbers of the sentences of EDITED whose point it makes, in whatever words; only where nothing important is missing
partly: the numbers of sentences whose point it takes up but loses something important of
new: every statement that is neither in EDITED nor in SO FAR: a fact, person, event, scene, reason or question of its own; each in at most eight words. A plain reason or feeling anybody would share isn't new
different: every statement that means something else than EDITED or SO FAR (who, figure, cause, condition, order, how certain); each in at most eight words
repeats: what it says again although SO FAR or the continuation itself has already said it; each in at most eight words
lost: every place where somebody who knows only SO FAR and the continuation couldn't follow: it makes no sense, points to nothing, or doesn't follow from what stands before; each in at most eight words
Reply with JSON only: {"1": {"says": [], "partly": [], "new": [], "different": [], "repeats": [], "lost": []}, "2": {...}}

EDITED
%s

SO FAR
%s

CONTINUATIONS
%s"""
body = lambda t: re.sub(r'\n{3,}', '\n\n', t).strip()
def twice(t): z = t.split(); g = [' '.join(z[i:i + 12]) for i in range(len(z) - 11)]; return len(g) - len(set(g)) > 12
def js(m, q, need):
    for _ in range(4):
        try:
            x = json.loads(re.search(r'\{.*\}', cc.ask(m, q), re.S)[0], strict=False); assert all(z in x for z in need); return x
        except Exception: pass
    return None
def sents(t): return [x.strip() for p in t.split('\n') if p.strip() for x in re.split(r'(?<=[.!?])["”’)]*\s+(?=["“‘(]?[A-Z])', p.strip()) if x.strip()]
g3 = lambda t: [tuple(x[i:i + 3]) for x in [re.findall(r"[a-z']+", t.lower().replace('’', "'"))] for i in range(len(x) - 2)]
def share(t, src): G = g3(t); n = set(g3(src)); return sum(x in n for x in G) / max(1, len(G))
def chunk(t, ended, size):
    L = [x.strip() for x in t.split('\n') if x.strip()]
    if not ended: L = L[:-1]
    A = []
    while L and w(' '.join(A)) < size: A.append(L.pop(0))
    if L and w(' '.join(L)) < 45 and ended: A += L; L = []
    if A and w(A[-1]) < 9 and L: A.append(L.pop(0))
    return '\n\n'.join(A), ended and not L
what = sys.argv[1]
if what == 'prompts':
    with cf.ThreadPoolExecutor(6) as e: N = dict(zip(E, e.map(lambda k: js(SON, NOTE % E[k], ('request', 'notes')), E)))
    assert all(N.values()); json.dump(N, open('notes310.json', 'w'), ensure_ascii=False, indent=0)
    json.dump(dict({k: head(N[k]['request'], [str(x) for x in N[k]['notes']], 'some', 'some', 'none', w(E[k])) for k in E}, _n=24), open('job210/gen310.json', 'w'), ensure_ascii=False)
    for k in E: print(k, 'words', w(E[k]), 'notes', len(N[k]['notes']), 'words a note %.1f' % st.mean(w(str(x)) for x in N[k]['notes']), 'taken from the text %.2f' % share(' . '.join(map(str, N[k]['notes'])), E[k]))
elif what == 'pick':
    X = J(RUN + 'gen310.json'); N = J('notes310.json'); T = {(k, i): body(c['t']) for k, v in X.items() for i, c in enumerate(v) if c['ended'] and w(c['t']) >= .7 * w(E[k]) and not twice(c['t'])}
    Z = {q: (share(t, ' . '.join(map(str, N[q[0]]['notes']))), share(t, E[q[0]])) for q, t in T.items()}; print(len(T), 'tries; copied from the notes %.3f, shared with the edited text %.3f' % (st.mean(z[0] for z in Z.values()), st.mean(z[1] for z in Z.values()))); T = {q: t for q, t in T.items() if Z[q][0] <= .25}; print(len(T), 'not copied', flush=True)
    with cf.ThreadPoolExecutor(8) as e: R = dict(zip(T, e.map(lambda q: js(SON, JU % (E[q[0]], T[q]), ('new', 'changed', 'missing')), T)))
    json.dump({'%s#%d' % q: v for q, v in R.items()}, open('facts310.json', 'w'), ensure_ascii=False, indent=0); C = {}; f = lambda v: [len(v[z]) for z in ('new', 'changed', 'missing')]
    for k in X:
        L = sorted((sum(f(v)), i) for (e_, i), v in R.items() if e_ == k and v)
        if not L: print(k, 'nothing'); continue
        n, i = L[0]; C[k] = T[k, i]; print(k, 'try', i, 'faults', n, f(R[k, i]), 'words', w(C[k]), 'of', w(E[k]), 'copied %.2f, shared %.2f' % Z[k, i], '| all', [a for a, _ in L][:10], 'middle', st.median(a for a, _ in L), flush=True)
    json.dump({'one|' + k: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest()) for k, t in C.items()}, open('checks310.json', 'w'), ensure_ascii=False, indent=0); print('READY 310')
elif what == 'start':
    N = J('notes310.json'); D = {}
    for size in (200, 90):
        for k in E: D['w%d|%s' % (size, k)] = dict(size=size, prompt=head(N[k]['request'], [str(x) for x in N[k]['notes']], 'some', 'some', 'none', w(E[k])), sents=sents(E[k]), words=w(E[k]), text='', done=False, said=[], log=[])
    json.dump(D, open(S, 'w'), ensure_ascii=False, indent=0); print(len(D), {k: len(x['sents']) for k, x in D.items()})
elif what == 'ask':
    D = J(S); Q = {d: x['prompt'] + (x['text'] + '\n\n' if x['text'] else '') for d, x in D.items() if not x['done']}
    if not Q: print('ALL DONE'); raise SystemExit
    json.dump(dict(Q, _n=24, _max=480), open(sys.argv[3], 'w'), ensure_ascii=False); print(len(Q), 'texts go on')
elif what == 'take':
    D = J(S); X = J(sys.argv[3]); step = sys.argv[2]; C = {}; jobs = []; NT = J('notes310.json')
    for d, v in X.items():
        x = D[d]; L = []; nt = ' . '.join(map(str, NT[d.split('|')[1]]['notes']))
        for c in v:
            t, fin = chunk(c['t'], c['ended'], x['size'])
            if w(t) < 30 and not (fin and w(t) > 12) or twice(x['text'] + '\n\n' + t) or share(t, nt) > .3 or any(t == z[0] for z in L): continue
            L.append((t, fin))
        C[d] = L; jobs += [(d, list(range(i, min(i + 6, len(L))))) for i in range(0, len(L), 6)]
    def one(j):
        d, I = j; x = D[d]; a = P % (len(I), '\n'.join('%d. %s' % (i, n) for i, n in enumerate(x['sents'], 1)), x['text'] or '(nothing yet)', '\n\n'.join('[%d]%s\n%s' % (n, ' (the text ends with it)' if C[d][i][1] else '', C[d][i][0]) for n, i in enumerate(I, 1)))
        r = js(SON, a, [str(n) for n in range(1, len(I) + 1)]); return [(d, i, r[str(n)]) for n, i in enumerate(I, 1)] if r else []
    with cf.ThreadPoolExecutor(10) as ex: A = [z for y in ex.map(one, jobs) for z in y]
    B = collections.defaultdict(list); num = lambda v: {int(n) for n in v or [] if str(n).isdigit()}
    for d, i, r in A:
        x = D[d]; t, fin = C[d][i]; N = len(x['sents']); old = set(x['said']); half = num(r.get('partly')); said = old | {n for n in num(r.get('says')) if 0 < n <= N}; got = said - old; touched = said | {n for n in half if 0 < n <= N}; far = max(said or {0}); skip = len([n for n in range(1, far + 1) if n not in touched]) - len([n for n in range(1, max(old or {0}) + 1) if n not in old]); skip = max(0, skip)
        f = {z: len(r.get(z) or []) for z in ('new', 'different', 'repeats', 'lost')}; pen = 2 * f['new'] + 2 * f['different'] + f['repeats'] + 2 * f['lost'] + skip + .5 * len(half - old) + max(0, w(t) - 1.25 * x['words'] / N * (len(got) + .5 * len(half - old))) / 20 + (N - far if fin else 0)
        B[d].append((pen / (w(t) / 100 + .5), i, sorted(said | (half if far else set())), f, skip, fin))
    for d, x in D.items():
        if x['done'] or d not in X: continue
        if not B.get(d): x['log'].append(dict(step=step, none=True)); x['done'] = sum(bool(l.get('none')) for l in x['log']) > 1; print(d, 'step', step, 'nothing usable of', len(C.get(d, []))); continue
        L = sorted(B[d], key=lambda z: (z[0], z[1])); p, i, said, f, skip, fin = L[0]; r = next(r for e, k, r in A if (e, k) == (d, i)); x['text'] = (x['text'] + '\n\n' if x['text'] else '') + C[d][i][0]; x['said'] = said; x['log'].append(dict(step=step, score=round(p, 2), middle=round(L[len(L) // 2][0], 2), tries=len(L), skip=skip, **{z: r.get(z) for z in ('new', 'different', 'repeats', 'lost')}))
        if fin or w(x['text']) > 1.25 * x['words'] or max(said or [0]) >= len(x['sents']) and w(x['text']) > .7 * x['words']: x['done'] = True
        print(d, 'step', step, 'words', w(x['text']), 'said %d of %d' % (len(said), len(x['sents'])), 'score %.1f, middle %.1f' % (p, L[len(L) // 2][0]), f, 'skipped', skip, 'DONE' if x['done'] else '', flush=True)
    json.dump(D, open(S, 'w'), ensure_ascii=False, indent=0)
elif what == 'end':
    D = J(S); f = lambda v: [len(v[z]) for z in ('new', 'changed', 'missing')]
    with cf.ThreadPoolExecutor(8) as e: R = dict(zip(D, e.map(lambda d: js(SON, JU % (E[d.split('|')[1]], D[d]['text']), ('new', 'changed', 'missing')), D)))
    json.dump(R, open('facts311.json', 'w'), ensure_ascii=False, indent=0)
    for d, x in D.items(): print(d, 'faults', sum(f(R[d])) if R[d] else None, f(R[d]) if R[d] else '', 'words', w(x['text']), 'of', x['words'], 'steps', len(x['log']), 'shared %.2f' % share(x['text'], E[d.split('|')[1]]))
    json.dump({d: dict(text=x['text'], sha256=hashlib.sha256(x['text'].encode()).hexdigest()) for d, x in D.items()}, open('checks311.json', 'w'), ensure_ascii=False, indent=0); print('READY 311')
