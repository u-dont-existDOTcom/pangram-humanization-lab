# editor and writer in a loop, now with a writer who has learned to revise from a note. The editor holds the text against the author's whole draft, screens for what is confusing, contradictory, under-, over- or badly explained, and asks the author only where his own draft leaves something open.
#   python3 loop90.py askall UNITS FIELD OUT.json | choose UNITS FIELD ANSWERS.json OUTANSWERS.json      first: of several first writings of a section the one the editor finds least wrong with
#   python3 loop90.py ask UNITS FIELD OUT.json | write UNITS FIELD ANSWERS.json OUT.json | check UNITS GEN.json OUT.json | put UNITS FIELD CHECKED.json NEWFIELD
import json, re, sys, os, collections, statistics as st
from source76 import M, F, cutof, src
from screen72 import made_up
sys.path.insert(0, 'job80')
E = """You are the editor of an article. ORIGINAL is the author's draft. LEFT OUT are points that were taken out on purpose. A writer has written the ARTICLE anew from the draft, on purpose in other words; %s. Its paragraphs are numbered. He writes well but is careless, and he revises himself: you quote the place and tell him in key words what is wrong and what has to be said there. You never write the sentence for him.

Object only to
- different: it says something else than the ORIGINAL (figure, name, cause, condition, who, order, how certain), or a condition, limit or warning of the ORIGINAL is missing from something it does say
- made up: a figure, name, study, quotation, event, rule or an experience of "I" or "we" that is neither in the ORIGINAL nor common knowledge
- confusing: a reader can't tell what is meant, or what a word points to
- contradictory: it doesn't agree with another place
- underexplained: a claim, term, figure or advice stands there without the reason, the how or what it means, so the reader can't use it
- overexplained: what everybody knows is explained, something is said again, or three sentences stand where one does (then say which has to go)
- badly explained: the reason isn't one, or the example shows something else

For each give the number of the paragraph, 3 to 10 words quoted exactly from the place, the kind, and what to do: what is wrong; what has to be said there, with every figure, name, condition and reason he needs, because he can't make those up; telegram style, 5 to 35 words. The article should be as long as the ORIGINAL: ask for half a sentence, never for more than the point. If something only has to go, say so.
Only when the ORIGINAL itself leaves open what is right or what is meant, and common knowledge doesn't settle it, put a question to the author instead, with two or three finished sentences he could choose from; never a made-up fact in them, use [brackets] for what only he knows.
Never object to tone, informal wording, plain explanations or everyday examples. If nothing is wrong, reply with [].

Reply with JSON only: [{"p": 2, "quote": "...", "kind": "...", "say": "..."}, {"p": 5, "quote": "...", "kind": "...", "ask": "...", "suggestions": ["...", "..."]}]

ORIGINAL
%s

LEFT OUT
%s

ARTICLE
%s"""
if os.environ.get('MISSING'): E = E.replace('- confusing: a reader', """- missing: a point, step, reason or example of the ORIGINAL that the ARTICLE doesn't say anywhere and that isn't under LEFT OUT. Quote the end of the paragraph where it belongs and tell him the point, with its figures, names and conditions
- confusing: a reader""", 1); assert 'missing: a point' in E
K = """ORIGINAL is an author's draft. A passage of an article made from it was revised, because the editor had written:
%s
FIRST is the passage as it was. Below are the writer's revisions. For each list its faults: a statement that says something else than the ORIGINAL; a fact that is neither in the ORIGINAL nor common knowledge; something the editor asked for that wasn't done; something that makes no sense, or contradicts or repeats BEFORE; something right in FIRST that got lost. Plain explanations, everyday examples and informal wording are no faults.
Reply with JSON only: {"1": ["fault", ...], "2": [], ...}, every revision by its number.

ORIGINAL
%s

BEFORE
%s

FIRST
%s

%s"""
par = lambda t: [x.strip() for x in re.split(r'\n\s*\n', t.strip()) if x.strip()]; w = lambda t: len(t.split()); norm = lambda t: re.sub(r'\W+', ' ', t.lower()).strip()
def js(s, a, b):
    try: return json.loads(re.search(a + r'.*' + b, s, re.S).group(0), strict=False)
    except Exception: return None
def sents(t): return re.split(r'(?<=[.!?:;])["”’)]*\s+', t)

REST = """REST OF THE ARTICLE (it stands and stays. What is said there isn't missing here: never ask for it. If the ARTICLE below says again what the REST says, that is a fault: said again, it has to go, unless it is only taken up in a few words)
%s"""
def rest(R, k, f, M):
    q, n = k.rsplit('|', 1); Z = M[q]['sections']; r = R[k][0].get('rest') or {}
    if 'around' in r: return r['around']
    L = []; some = False
    for i, z in enumerate(Z, 1):
        if str(i) == n: L.append('[HERE STANDS THE SECTION BELOW]'); continue
        t = (((R.get('%s|%d' % (q, i)) or [{}])[0].get(f)) if f != 'raw' else None) or r.get(str(i))
        if t: L.append((z['heading'] + '\n\n' if i > 1 and z['heading'] else '') + t); some = True
    return '\n\n'.join(L) if some else ''
def withrest(s, R, k, f, M):
    t = rest(R, k, f, M); return s.replace('\n\nARTICLE\n[1] ', '\n\n' + REST % t + '\n\nARTICLE\n[1] ', 1) if t else s
def partof(R, k, M):
    if 'around' in (R[k][0].get('rest') or {}): return 'this is one place in it, written anew, so what the REST says or what belongs elsewhere isn\'t missing'
if __name__ == '__main__':
    what, U = sys.argv[1:3]; R = json.load(open(U)); S0 = U.replace('.json', '.loop.json'); sec = lambda k: (k.rsplit('|', 1)[0], int(k.rsplit('|', 1)[1])); d = lambda k: k.split('|')[2]; zone = lambda k: M[sec(k)[0]]['sections'][sec(k)[1] - 1]
    if what in ('ask', 'askall'):
        A = {}
        for k, v, n in [(k, [x], n) for k, L in R.items() for n, x in enumerate(L) if what == 'askall' or n == 0]:
            Z = M[sec(k)[0]]['sections']; part = 'this is one section of it, called "%s", so what belongs to other sections isn\'t missing' % zone(k)['heading'] if len(Z) > 1 else 'this is all of it' + (', put together from parts he wrote separately. So look also for what is said twice, for places where the text jumps or starts as if nothing had come before, for a heading that doesn\'t fit, and whether the opening lets a reader know what the article is about' if 'parts' in M[sec(k)[0]] else ''); A[k + ('~%d' % n if what == 'askall' else '')] = withrest(E % (partof(R, k, M) or part, src(sec(k)[0]), cutof(sec(k)[0]), '\n\n'.join('[%d] %s' % (i, x) for i, x in enumerate(par(v[0][sys.argv[3]]), 1))), R, k, sys.argv[3], M)
        json.dump(A, open(sys.argv[4], 'w'), ensure_ascii=False); print(len(A), max(map(len, A.values())))
    elif what == 'choose':
        A = json.load(open(sys.argv[4])); B = {}; h = []; HARD = ('different', 'made', 'contradictory', 'confusing', 'badly')
        def weight(k, x):   # faults a reading finds, per 100 words; what misleads the reader counts double
            L = [js(s, r'\[', r'\]') for s in A.get(k, [])]; L = [l for l in L if l is not None]; return sum(2 if str(e.get('kind', '')).lower().startswith(HARD) else 1 for l in L for e in l if isinstance(e, dict)) / max(1, len(L)) / w(x) * 100 if L else 99
        for k, v in R.items():
            z = sorted((weight('%s~%d' % (k, n), x[sys.argv[3]]), n) for n, x in enumerate(v)); h.append([round(a, 1) for a, _ in z]); B[k] = A['%s~%d' % (k, z[0][1])]; R[k] = [v[n] for _, n in z]
        json.dump(R, open(U, 'w'), ensure_ascii=False); json.dump(B, open(sys.argv[5], 'w'), ensure_ascii=False); print('fault weight per 100 words: best %.1f, middle %.1f, worst %.1f' % tuple(sum(q) / len(q) for q in ([a[0] for a in h], [a[len(a) // 2] for a in h], [a[-1] for a in h])))
    elif what == 'write':
        from build80 import revise
        A = json.load(open(sys.argv[4])); need = int(os.environ.get('NEED', 2)); S = {}; G = {}; c = collections.Counter(); Q = {}
        for k, v in R.items():
            X = par(v[0][sys.argv[3]]); by = collections.defaultdict(list); askd = collections.defaultdict(list)
            for n, s in enumerate(A.get(k, [])):
                for e in js(s, r'\[', r'\]') or []:
                    if not isinstance(e, dict) or not str(e.get('p', '')).isdigit() or not 0 < int(e['p']) <= len(X): continue
                    p, q = int(e['p']), str(e.get('quote', '')).strip(' "“”.…'); T = [norm(z) for z in sents(X[p - 1])]; i = next((i for i, z in enumerate(T) if norm(q) and norm(q) in z), None)
                    if not q or norm(q) not in norm(X[p - 1]): c['quote not there'] += 1; continue
                    if i is None: i = next((i for i, z in enumerate(T) if ' '.join(norm(q).split()[:3]) in z), 0)   # the quote runs over two sentences
                    if e.get('ask'): askd[p, i].append((n, e))
                    elif e.get('say'): by[p, i].append((n, dict(quote=q, say=str(e['say']), kind=str(e.get('kind', '')))))
            for (p, i), L in askd.items():
                L2 = [e for _, e in L if len([z for z in e.get('suggestions') or [] if not made_up(str(z), src(sec(k)[0]))]) >= 2]
                if len({n for n, _ in L}) >= 2 and L2: e = max(L2, key=lambda e: len(e['suggestions'])); Q.setdefault(k, []).append(dict(place=sents(X[p - 1])[i], kind=e.get('kind'), question=e['ask'], suggestions=[z for z in e['suggestions'] if not made_up(str(z), src(sec(k)[0]))][:3])); c['questions'] += 1
            P = collections.defaultdict(list)
            for (p, i), L in sorted(by.items()):
                if len({n for n, _ in L}) >= need: e = max((e for _, e in L), key=lambda e: len(e['say'])); P[p].append(e); c[e['kind'].split()[0] if e['kind'] else '?'] += 1
            for p, N in P.items():
                j = '%s#%d' % (k, p); b = '\n\n'.join(X[:p - 1])[-1400:]; a = X[p][:500] if p < len(X) else ''; S[j] = dict(note=N, old=X[p - 1], before=b, after=a); G[j] = revise(zone(k)['request'], b, X[p - 1], a, N)
        json.dump(dict(S=S, Q=Q), open(S0, 'w'), ensure_ascii=False, indent=1); json.dump(dict(G, _n=8), open(sys.argv[5], 'w'), ensure_ascii=False); print(len(G), 'of', sum(len(par(v[0][sys.argv[3]])) for v in R.values()), 'passages go back', dict(c))
    elif what == 'check':
        O = json.load(open(sys.argv[3])); D = json.load(open(S0)); A = {}
        for j, v in O.items():
            s = D['S'][j]; T = []
            for x in v:
                t = '\n\n'.join(par(x['t'])[:3])
                if x['ended'] and t and .25 * w(s['old']) < w(t) < 2.2 * w(s['old']) + 25 and t not in T and norm(t) != norm(s['old']): T.append(t)
            s['tries'] = T[:7]; s['nr0'] = len(s['tries']) + 1   # the passage as it was stands among them, so that a revision has to be better than that, not perfect
            if T: A[j] = K % ('\n'.join('- “%s”: %s' % (n['quote'], n['say']) for n in s['note']), src('|'.join(j.split('|')[:3])), s['before'][-1200:] or '(nothing)', s['old'], '\n\n'.join('REVISION %d\n%s' % (i, t) for i, t in enumerate(s['tries'] + [s['old']], 1)))
        json.dump(D, open(S0, 'w'), ensure_ascii=False, indent=1); json.dump(A, open(sys.argv[4], 'w'), ensure_ascii=False); print(len(A), 'passages', sum(len(s.get('tries', [])) for s in D['S'].values()), 'revisions')
    else:
        A = json.load(open(sys.argv[4])); D = json.load(open(S0)); new = sys.argv[5]; c = collections.Counter()
        for k, v in R.items():
            X = par(v[0][sys.argv[3]]); log = []; left = []
            for p in range(len(X), 0, -1):
                s = D['S'].get('%s#%d' % (k, p))
                if not s: continue
                f = collections.defaultdict(list)
                for a in A.get('%s#%d' % (k, p), []):
                    for i, z in (js(a, r'\{', r'\}') or {}).items():
                        if str(i).isdigit() and isinstance(z, list): f[int(i)].append(len(z))
                good = sorted((sum(z) / len(z), i) for i, z in f.items() if len(z) >= 2 and 0 < i <= len(s.get('tries', []))); why = '; '.join('“%s”: %s' % (n['quote'], n['say']) for n in s['note'])
                first = st.mean(f[s['nr0']]) if f.get(s.get('nr0')) else 1.0
                if good and (good[0][0] < .34 or good[0][0] < first - .3): t = s['tries'][good[0][1] - 1]; log.append(dict(old=X[p - 1], new=t, why=why)); X[p - 1] = t; c['revised'] += 1
                else: left.append(dict(passage=X[p - 1], why=why, best=good[0][0] if good else None)); c['still open'] += 1
            v[0][new] = '\n\n'.join(X); v[0].setdefault('log_' + new, []).extend(log); v[0]['open_' + new] = left; v[0]['ask_' + new] = D['Q'].get(k, []); c['questions'] += len(D['Q'].get(k, []))
        json.dump(R, open(U, 'w'), ensure_ascii=False); print(dict(c), 'words', sum(w(v[0][sys.argv[3]]) for v in R.values()), '->', sum(w(v[0][new]) for v in R.values()))
