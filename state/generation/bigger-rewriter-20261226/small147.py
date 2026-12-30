# Joel's way as he did it tonight (his history of 30 December, 01:09 to 02:12): take a passage of 100 to 250 words, change one thing, look, change the next; most words stay. Here: the marked passages of a text; the editor names three single places after his fixes; our writer does each by itself; the small variants are read alone.
#   python3 small147.py ask CHECKS.json WINDOWS.json OUT.json | write ANSWERS.json GEN.json | pick GEN-OUT.json OUT.json | take ANSWERS.json CHECKS_OUT.json
import collections, difflib, hashlib, json, re, sys
sys.path.insert(0, 'job80')
from build80 import revise
F = json.load(open('fresh60.json')); M = json.load(open('mix67.json')); w = lambda t: len(t.split()); norm = lambda t: re.sub(r'\W+', ' ', t.lower()).strip(); ST = 'c90/small147-state.json'
EX = """1. BEFORE: "Some families prefer to fly during the child's usual nap time, while others prefer early in the morning ... You should also pick your seats early. Typically, the window seat allows you to keep a wanderer contained on your lap (or for a nap to unfold) with the view as a side benefit. On the other hand, an aisle seat allows you to step out for a diaper change or a walk in the aisle without bothering anyone."
   AFTER: "... Either way, pick your seats early. Typically, the window seat allows you to keep a wandering little one contained on your lap, and the window view itself can help induce naps. On the other hand, an aisle seat allows you to step out for a diaper change or just take a walk in the aisle to stretch your legs without bothering anyone."
   He tied the advice to what stood before, and said what the view and the walk are good for.
2. BEFORE: "And if you are taking your child out of the country without the other parent, some countries may require a consent letter signed by them. And then there are the dreaded transfers. The simplest way to travel is always a nonstop flight, but if you need to transfer, there are a couple of considerations. A connection with very little time can be a frantic rush with a toddler, so pick a longer stopover so that the child can get out of the seat and move around."
   AFTER: "Keep in mind that if you are taking your child out of the country without their other parent, some countries require a consent letter to ensure no foul play. And then there are the dreaded transfers. We all want to get a convenient nonstop flight, but if you need to transfer, pick a longer stopover so your toddler has some time to get out of the seat and move around."
   He said what the letter is for, dropped the announcement ("there are a couple of considerations") and said the wish everybody has.
3. BEFORE: "Ask: Do we have several months' expenses socked away in reserve, even after we've taken the down payment and various associated fees out of the kitty? Ask: Do we have any particularly costly debts that we need to pay off before spending such a big amount on a property?"
   AFTER: "Would both of you still be counting on a reserve of several months' expenses, even after paying the down payment and various associated fees from the kitty? What about any particularly costly debts that you may need to pay off before spending such a big amount on a property?"
   He speaks to the same people all the way and lets one question lead to the next."""
E = """A passage of an article reads as if a machine had written it, though the words are plain. One writer, Joel, fixes such passages by changing very little: a word or a sentence in one place, and the passage reads like a person's. Three of his fixes:

%s

Look at the PASSAGE below the way he does. Name the three single places where one small change would do most: where something stands without what it is good for, where the next thing doesn't follow from the last, where an announcement stands in for the thing, where it stops speaking to the same reader, where a list marches. Different places, each a change of at most one sentence. No new figures, names, sources or experiences; every fact, condition and warning stays.

For each quote 4 to 12 words exactly from the place and tell the writer in key words what has to be said there or what has to go, 5 to 25 words. You don't write the sentence for him.

Reply with JSON only: [{"p": 1, "quote": "...", "say": "..."}, {...}, {...}]      ("p": number of the paragraph)

PASSAGE
%s"""
K = """PASSAGE is part of an article. Below are versions of it in which one place was changed. For each version: does it still say the same (no figure, condition, name or warning lost or changed, nothing made up; a plain reason that everybody accepts is allowed), is it correct English, and does the changed place read like one person telling another? Put the versions that are all three in order, the best first; leave out the others.

Reply with JSON only: {"ok": [2, 5, 1]}

PASSAGE
%s

%s"""
par = lambda t: [x for x in re.split(r'\n\s*\n', t.strip()) if x.strip()]; num = lambda X: '\n\n'.join('[%d] %s' % (i, x) for i, x in enumerate(X, 1)); h = lambda t: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest())
what = sys.argv[1]
if what == 'none': pass
elif what == 'ask':
    C = json.load(open(sys.argv[2])); W = json.load(open(sys.argv[3])); S = {}; Q = {}
    for d, win in W.items():
        if 'A' not in re.sub(r'[^HA]', '', re.sub(r'(\d+)([HA])\w*', r'\2', win)): continue
        k = next(x for x in C if x.split('#')[0].split('|')[2] == d); t = C[k]['text']; mp = []; prev = ''
        for i, ch in enumerate(t):
            if ch.isspace() and prev.isspace(): continue
            mp.append(i); prev = ch
        mp.append(len(t)); b = 0; mk = []
        for x in win.split(): m = re.match(r'(\d+)([HA])', x); e = int(m[1]); mk += [(mp[min(b, len(mp) - 1)], mp[min(e, len(mp) - 1)])] if m[2] == 'A' else []; b = e
        X = par(t); pos = 0; bad = []
        for x in X: a = t.index(x, pos); e = a + len(x); pos = e; bad.append(sum(max(0, min(e, y) - max(a, z)) for z, y in mk) / len(x) > .4)
        G = []; cur = []
        for i, x in enumerate(X):
            if bad[i]:
                if cur and sum(w(X[j]) for j in cur) + w(x) > 260 and sum(w(X[j]) for j in cur) >= 90: G.append(cur); cur = []
                cur.append(i)
            elif cur: G.append(cur); cur = []
        if cur: G.append(cur)
        G = [g for g in G]
        for n, g in enumerate(G):
            while sum(w(X[j]) for j in g) < 90 and (g[0] > 0 or g[-1] < len(X) - 1): g = ([g[0] - 1] if g[0] > 0 and (g[-1] == len(X) - 1 or w(X[g[0] - 1]) >= w(X[min(len(X) - 1, g[-1] + 1)])) else []) + g + ([] if g[0] > 0 and (g[-1] == len(X) - 1 or w(X[g[0] - 1]) >= w(X[g[-1] + 1])) else [g[-1] + 1])
            j = '%s|%d' % (d, n + 1); S[j] = dict(key=k, first=g[0], paras=[X[i] for i in g]); Q[j] = E % (EX, num(S[j]['paras']))
    json.dump(S, open(ST, 'w'), ensure_ascii=False, indent=1); json.dump(Q, open(sys.argv[4], 'w'), ensure_ascii=False); print(len(Q), 'passages', {j: sum(map(w, s['paras'])) for j, s in S.items()})
elif what == 'write':
    A = json.load(open(sys.argv[2])); S = json.load(open(ST)); O = {}
    for j, s in S.items():
        s['notes'] = []; X = s['paras']
        for e in json.loads(re.search(r'\[.*\]', A[j][0], re.S)[0], strict=False)[:3]:
            p = int(e['p'])
            if not 0 < p <= len(X) or norm(e['quote']) not in norm(X[p - 1]): p = next((i for i, x in enumerate(X, 1) if norm(e['quote']) in norm(x)), 0)
            if not p: continue
            s['notes'].append(dict(p=p, quote=e['quote'].strip(' "“”.…'), say=e['say'])); O['%s#%d' % (j, len(s['notes']))] = revise(F[j.split('|')[0]]['request'], '\n\n'.join(X[:p - 1]), X[p - 1], X[p] if p < len(X) else '', [s['notes'][-1]])
    json.dump(S, open(ST, 'w'), ensure_ascii=False, indent=1); json.dump(dict(O, _n=10), open(sys.argv[3], 'w'), ensure_ascii=False); print(len(O), 'single changes')
elif what == 'pick':
    O = json.load(open(sys.argv[2])); S = json.load(open(ST)); Q = {}; fig = lambda t: sorted(re.findall(r'\d+', t))
    for k, v in O.items():
        j, n = k.split('#'); s = S[j]; N = s['notes'][int(n) - 1]; old = s['paras'][N['p'] - 1]; L = []
        for x in v:
            t = x['t'].strip()
            if x['ended'] and t and .6 * w(old) < w(t) < 1.5 * w(old) + 12 and norm(t) != norm(old) and fig(t) == fig(old) and t not in L and difflib.SequenceMatcher(None, old.split(), t.split(), autojunk=False).ratio() > .55: L.append(t)
        N['tries'] = L[:8]
        if L: Q[k] = K % (old, '\n\n'.join('VERSION %d\n%s' % (i, t) for i, t in enumerate(N['tries'], 1)))
    json.dump(S, open(ST, 'w'), ensure_ascii=False, indent=1); json.dump(Q, open(sys.argv[3], 'w'), ensure_ascii=False); print(len(Q), 'to choose from', sum(len(n.get('tries', [])) for s in S.values() for n in s['notes']))
else:
    A = json.load(open(sys.argv[2])); S = json.load(open(ST)); R = {}
    for j, s in S.items():
        best = []; X = s['paras']
        for n, N in enumerate(s['notes'], 1):
            ok = json.loads(re.search(r'\{.*\}', A['%s#%d' % (j, n)][0], re.S)[0])['ok'] if '%s#%d' % (j, n) in A else []; N['ok'] = [i for i in ok if 0 < i <= len(N['tries'])]
            if N['ok']: best.append((N['p'], N['tries'][N['ok'][0] - 1], n))
            for r, i in enumerate(N['ok'][:2], 1): Y = list(X); Y[N['p'] - 1] = N['tries'][i - 1]; R['%s#%d.%d' % (j, n, r)] = h('\n\n'.join(Y))
        ps = [p for p, _, _ in best]
        if len(best) > 1:   # all changes together, where they stand in different paragraphs
            Y = list(X); used = set()
            for p, t, n in best:
                if p not in used: Y[p - 1] = t; used.add(p)
            if len(used) > 1: R[j + '#all'] = h('\n\n'.join(Y))
    json.dump(S, open(ST, 'w'), ensure_ascii=False, indent=1); json.dump(R, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0); print(len(R), 'variants, credits about', sum(-(-w(x['text']) * 1.04 // 100) for x in R.values()))
