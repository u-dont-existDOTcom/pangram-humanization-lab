# PLAN-WALK.md: n24 writes on from the most faithful beginning. Every step: sixteen continuations a text, each cut after about 200 words; a reader (Claude Sonnet) says which notes a continuation covers and what it makes up, says differently or repeats; the best one is kept and he writes on from there. No Pangram in it.
#   python3 walk210.py start | ask STEP GEN.json | take STEP GEN-OUT.json | units UNITS.json | count
import collections, concurrent.futures as cf, json, os, re, statistics as st, sys
import ccheck as cc
sys.path.insert(0, 'job13'); from build13 import head
from pt190 import body, twice
IDS = ['N01', 'N07', 'N09', 'N15', 'N16', 'N18', 'N24', 'N26', 'N29', 'N32', 'N38', 'N40', 'N41', 'N47', 'N49']; S = 'state210.json'; J = lambda f: json.load(open(f)); w = lambda t: len(t.split())
R49 = 'Write a reflective first-person essay, for a general audience and openly framed as fiction, about a new community food pantry volunteer who learns to listen to people instead of only helping them quickly.'
P = """NOTES are the points of an article, in order. SO FAR is what has been written of it. Under CONTINUATIONS you find %d ways to go on, of which one will be kept. Judge content only, never tone, informal wording or style. For each continuation list:
covers: the numbers of the notes whose content it says, in whatever words; only notes of which nothing important is missing
partly: the numbers of notes it takes up but leaves something important of out
made_up: every statement of fact that is neither in the NOTES nor in SO FAR nor common knowledge: a name, figure, person, event, scene, study, quotation, rule, or an experience of "I" or "we"; each in at most eight words. Plain explanations, reasons anybody can check and examples that are clearly put as examples are not made up
different: every statement that says something else than the NOTES or SO FAR (who, figure, cause, condition, order, how certain); each in at most eight words
repeats: what it says again although SO FAR or the continuation itself has already said it; each in at most eight words
odd: what makes no sense, points to nothing, or doesn't follow from what stands before; each in at most eight words
Reply with JSON only: {"1": {"covers": [], "partly": [], "made_up": [], "different": [], "repeats": [], "odd": []}, "2": {...}}

NOTES
%s

SO FAR
%s

CONTINUATIONS
%s"""
def chunk(t, ended, first):
    t = body(t) if first else t.strip(); L = [x.strip() for x in t.split('\n') if x.strip()]
    if not ended: L = L[:-1]
    O = []
    while L and w(' '.join(O)) < 200: O.append(L.pop(0))
    if L and w(' '.join(L)) < 90 and ended: O += L; L = []
    if O and w(O[-1]) < 9 and L: O.append(L.pop(0))   # never stop after a heading
    return '\n\n'.join(O), ended and not L
what = sys.argv[1]
if what == 'start':
    M = J('mix67.json'); G = J('job144/gen190.json'); D = {}
    for d in IDS:
        m = M['hb|fresh|' + d]; q = R49 if d == 'N49' else re.search(r'<request>\n(.*?)\n</request>', G['hb|fresh|%s|1' % d], re.S)[1]; n = max(100, 36 * len(m['notes']) + 14 * sum(m['extra'])); M['wk|fresh|' + d] = dict(m, sections=[dict(heading='', request=q, notes=list(range(1, len(m['notes']) + 1)))]); D[d] = dict(prompt=head(q, m['notes'], 'many', 'many', 'none', n), notes=m['notes'], words=n, text='', done=False, covered=[], log=[])
    json.dump(M, open('mix67.json', 'w'), ensure_ascii=False, indent=1); json.dump(D, open(S, 'w'), ensure_ascii=False, indent=0); print(len(D), 'texts', {d: x['words'] for d, x in D.items()})
elif what == 'ask':
    D = J(S); O = {d: x['prompt'] + (x['text'] + '\n\n' if x['text'] else '') for d, x in D.items() if not x['done']}
    if not O: print('ALL DONE'); raise SystemExit
    json.dump(dict(O, _n=16), open(sys.argv[3], 'w'), ensure_ascii=False); print(len(O), 'texts go on')
elif what == 'take':
    D = J(S); X = J(sys.argv[3]); step = sys.argv[2]; C = {}; jobs = []
    for d, v in X.items():
        x = D[d]; L = []
        for c in v:
            t, fin = chunk(c['t'], c['ended'], not x['text'])
            if w(t) < 40 and not (fin and w(t) > 15) or twice(x['text'] + '\n\n' + t) or any(t == z[0] for z in L): continue
            L.append((t, fin))
        C[d] = L; jobs += [(d, list(range(i, min(i + 4, len(L))))) for i in range(0, len(L), 4)]
    def one(j):
        d, I = j; x = D[d]; a = P % (len(I), '\n'.join('%d. %s' % (i, n) for i, n in enumerate(x['notes'], 1)), x['text'] or '(nothing yet)', '\n\n'.join('[%d]%s\n%s' % (n, ' (the article ends with it)' if C[d][i][1] else '', C[d][i][0]) for n, i in enumerate(I, 1)))
        for _ in range(4):
            try: r = json.loads(re.search(r'\{.*\}', cc.ask('claude-sonnet-5-6', a), re.S)[0], strict=False); return [(d, i, r[str(n)]) for n, i in enumerate(I, 1)]
            except Exception as e: err = repr(e)[:100]
        print(d, I, err); return []
    with cf.ThreadPoolExecutor(10) as ex: A = [z for y in ex.map(one, jobs) for z in y]
    B = collections.defaultdict(list); num = lambda v: {int(n) for n in v or [] if str(n).isdigit()}
    for d, i, r in A:
        x = D[d]; t, fin = C[d][i]; N = len(x['notes']); old = set(x['covered']); half = num(r.get('partly')); cov = old | {n for n in num(r.get('covers')) if 0 < n <= N}; got = cov - old; far = max(cov or {0}); skip = len([n for n in range(1, far + 1) if n not in cov]) - len([n for n in range(1, max(old or {0}) + 1) if n not in old])
        f = {z: len(r.get(z) or []) for z in ('made_up', 'different', 'repeats', 'odd')}; pen = 2 * f['made_up'] + 2 * f['different'] + f['repeats'] + f['odd'] + skip + max(0, w(t) / 45 - len(got) - .5 * len(half - old)) + (len([n for n in range(far + 1, N + 1)]) if fin else 0)
        B[d].append((pen / (w(t) / 100 + .5), i, sorted(cov), f, skip, fin))
    for d, L in B.items():
        x = D[d]; L.sort(key=lambda z: (z[0], z[1])); p, i, cov, f, skip, fin = L[0]; r = next(r for e, k, r in A if (e, k) == (d, i)); x['text'] = (x['text'] + '\n\n' if x['text'] else '') + C[d][i][0]; x['covered'] = cov; x['log'].append(dict(step=step, score=round(p, 2), middle=round(L[len(L) // 2][0], 2), tries=len(L), made_up=r.get('made_up'), different=r.get('different'), repeats=r.get('repeats'), odd=r.get('odd')))
        if fin or w(x['text']) > 1.6 * x['words'] or max(cov or [0]) == len(x['notes']) and w(x['text']) > .9 * x['words']: x['done'] = True
        print(d, 'step', step, 'words', w(x['text']), 'covered %d of %d' % (len(cov), len(x['notes'])), 'score %.1f, middle %.1f' % (p, L[len(L) // 2][0]), f, 'skipped', skip, 'DONE' if x['done'] else '', flush=True)
    json.dump(D, open(S, 'w'), ensure_ascii=False, indent=0)
elif what == 'units':
    D = J(S); json.dump({'wk|fresh|%s|1' % d: [dict(i=0, raw=x['text'])] for d, x in D.items()}, open(sys.argv[2], 'w'), ensure_ascii=False)
if what in ('units', 'count'):
    D = J(S); print(len(D), 'texts; made up %.1f, different %.1f, repeats %.1f, odd %.1f, notes not covered %.1f of %.0f, words %.0f' % (*(st.mean(sum(len(l[z] or []) for l in x['log']) for x in D.values()) for z in ('made_up', 'different', 'repeats', 'odd')), st.mean(len(x['notes']) - len(x['covered']) for x in D.values()), st.mean(len(x['notes']) for x in D.values()), st.mean(w(x['text']) for x in D.values())))
