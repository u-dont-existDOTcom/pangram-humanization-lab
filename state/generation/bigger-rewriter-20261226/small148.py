# the same places as small147.py, but GPT makes the one change itself (our writer hardly carries such notes out). Nothing of it is training data.   python3 small148.py ask OUT.json | take ANSWERS.json CHECKS_OUT.json
import difflib, hashlib, json, re, sys
import small147 as s7   # needs argv[1] == 'none'
S = json.load(open('c90/small147-state.json')); w = lambda t: len(t.split()); h = lambda t: dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest())
P = """One place in this passage needs a small change, the way Joel makes them. Three of his:

%s

THE PLACE: "%s"
WHAT IT NEEDS: %s

Change only this place, one sentence or part of one (if something has to go, it goes; if a sentence is missing, write it). Everything else stays word for word, also where you would say it otherwise. Say it the way one person says it to another, in ordinary words, no dash, no colon trick, no contrast ("not X but Y"), no slogan. No new figures, names or facts beyond what everybody knows; no condition or warning gets lost.

Reply with the changed paragraph only, complete.

PARAGRAPH
%s

WHAT STANDS BEFORE IT
%s"""
if sys.argv[2] == 'ask':
    Q = {}
    for j, s in S.items():
        for n, N in enumerate(s['notes'], 1): Q['%s#%d' % (j, n)] = 'Reply inside square brackets: [the paragraph].\n\n' + P % (s7.EX, N['quote'], N['say'], s['paras'][N['p'] - 1], '\n\n'.join(s['paras'][:N['p'] - 1])[-900:] or '(this is the beginning)')
    json.dump(Q, open(sys.argv[3], 'w'), ensure_ascii=False); print(len(Q))
else:
    A = json.load(open(sys.argv[3])); R = {}; T = json.load(open('checks147.json')); fig = lambda t: sorted(re.findall(r'\d+', t)); bad = 0
    for j, s in S.items():
        X = s['paras']; R[j + '#base'] = h('\n\n'.join(X)); Y = list(X); used = {}
        for n, N in enumerate(s['notes'], 1):
            t = A['%s#%d' % (j, n)][0].strip(); t = re.sub(r'^\d{4}-\d\d-\d\d[^\n]*\n+', '', t); t = t[t.index('[') + 1:t.rindex(']')].strip() if '[' in t else t; old = X[N['p'] - 1]
            if fig(t) != fig(old) or not .5 * w(old) < w(t) < 1.6 * w(old) + 15: bad += 1; print('left out', j, n, w(old), w(t), fig(old)[:6], fig(t)[:6]); continue
            N['gpt'] = t; Z = list(X); Z[N['p'] - 1] = t; R['%s#g%d' % (j, n)] = h('\n\n'.join(Z))
            if N['p'] not in used: used[N['p']] = t
            else:   # two changes in one paragraph: the second one's changed stretch goes into the first
                a, b = old.split(), t.split(); o = [z for z in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if z[0] != 'equal']; i1, i2, j1, j2 = o[0][1], o[-1][2], o[0][3], o[-1][4]; seg = ' '.join(a[i1:i2])
                if seg and used[N['p']].count(seg) == 1: used[N['p']] = used[N['p']].replace(seg, ' '.join(b[j1:j2]))
        for p, t in used.items(): Y[p - 1] = t
        if len(s['notes']) > 1: R[j + '#gall'] = h('\n\n'.join(Y))
        if j + '#all' in T: R[j + '#wall'] = T[j + '#all']
    json.dump(S, open('c90/small148-state.json', 'w'), ensure_ascii=False, indent=1); json.dump(R, open(sys.argv[4], 'w'), ensure_ascii=False, indent=0); print(len(R), 'variants, credits about', sum(-(-w(x['text']) * 1.04 // 100) for x in R.values()), 'left out', bad)
