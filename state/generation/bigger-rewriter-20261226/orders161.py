# orders in a row told in another form (PLAN-ORDERS-IN-A-ROW.md): the marked places of seven texts, their notes in a new form (oa) and as they are (ob), and GPT's own writing in the new form (oc).
#   python3 orders161.py plan        -> orders161.json, mix67.json (arms oa, ob), job144/gen161.json
import concurrent.futures as cf, json, re
import ccheck as c, prep24 as p
GPT = 'codex:gpt-6.2-sol'; J = lambda f: json.load(open(f)); d = lambda k: k.split('|')[2].split('#')[0]; w = lambda t: len(t.split()); F = J('fresh60.json')
BEST = {'L03': ('base158.json', 'basewin158.json'), 'H06': ('base158.json', 'basewin158.json'), 'H09': ('base158.json', 'basewin158.json'), 'L02': ('checks158.json', 'win158.json'), 'L10': ('checks159.json', 'win159.json'), 'K10': ('checks160.json', 'win160.json')}
A = """This is a place in an article where orders follow one another, each complete in itself, without what they are for. It reads like a machine's list. Make notes for a writer who will tell the same thing as somebody who does it himself would tell a friend.

Rules for the notes:
- Every step, figure, name, condition and warning of the place stays. Nothing new but a plain reason that everybody accepts, or one that stands in the DRAFT.
- Two or three steps that belong together go into one note, with what they have in common (what they save, prevent or make easier).
- The problem or the reason comes first, the step after it.
- At most every third note is an order. The others say what happens, what one notices, what it saves, what goes wrong otherwise, or ask what the reader would ask.
- One line of thought: each note follows from the one before; say in the note how ("because of that", "which leaves ...").
- Telegram style, 8 to 35 words a note, no finished sentences.

Reply with JSON only: {"notes": ["...", "..."]}

DRAFT (the author's own text, for the facts)
%s

WHAT STANDS BEFORE THE PLACE
%s

THE PLACE
%s"""
B = """Make notes of this place in an article, in its order: one note for each step or statement, telegram style, 8 to 25 words, with every figure, name, condition, reason and warning. Nothing new.

Reply with JSON only: {"notes": ["...", "..."]}

%s"""
C = """Write this place in an article anew, from the notes, as somebody who does it himself would tell a friend. Plain words, no list, no heading, no announcement. Every step, figure, condition and warning of the notes stays, nothing new. About %d words. It follows directly on what stands before it. Reply inside square brackets: [the text].

WHAT STANDS BEFORE IT
%s

NOTES
%s"""
def places():
    O = []
    for x, (f, wf) in BEST.items():
        k, v = next((k, v) for k, v in J(f).items() if d(k) == x); t = v['text']; mp = []; prev = ''
        for i, ch in enumerate(t):
            if ch.isspace() and prev.isspace(): continue
            mp.append(i); prev = ch
        mp.append(len(t)); q = 0; mk = []
        for s in J(wf)[x].split():
            m = re.match(r'(\d+)([HA])', s); e = int(m[1])
            if m[2] == 'A': mk.append((mp[min(q, len(mp) - 1)], mp[min(e, len(mp) - 1)]))
            q = e
        X = [(m.start(), m.end()) for m in re.finditer(r'[^\n]+(?:\n(?!\s*\n)[^\n]+)*', t)]
        bad = [sum(max(0, min(e, b) - max(a, s)) for a, b in mk) > .35 * (e - s) for s, e in X]; run = []
        for i, b in enumerate(bad + [False]):
            if b: run.append(i)
            elif run:
                while sum(w(t[X[j][0]:X[j][1]]) for j in run) < 70 and run[-1] + 1 < len(X): run.append(run[-1] + 1)
                O.append(dict(id=x, file=f, key=k, start=X[run[0]][0], end=X[run[-1]][1])); run = []
        for o in O:
            if o['id'] == x: o['place'] = t[o['start']:o['end']]; o['before'] = t[max(0, o['start'] - 900):o['start']].strip() or '(this is the beginning)'
    return O
def js(q):
    for _ in range(4):
        try: r = json.loads(re.search(r'\{.*\}', c.ask(GPT, q), re.S)[0], strict=False)['notes']; assert len(r) > 2; return [str(x) for x in r]
        except Exception as e: err = e
    raise err
def one(o):
    a = js(A % (F[o['id']]['text'], o['before'], o['place'])); b = js(B % o['place']); n = w(o['place'])
    for _ in range(3):
        t = c.ask(GPT, C % (n, o['before'], '\n'.join('- ' + x for x in a)))
        if '[' in t: t = t[t.index('[') + 1:t.rindex(']')].strip()
        if .6 * n < w(t) < 1.6 * n + 20: break
    return dict(o, oa=a, ob=b, oc=t)
O = places(); print([(o['id'], w(o['place'])) for o in O], flush=True)
with cf.ThreadPoolExecutor(6) as ex: O = list(ex.map(one, O))
json.dump(O, open('orders161.json', 'w'), ensure_ascii=False, indent=1); M = J('mix67.json'); G = {}
for arm in ('oa', 'ob'):
    for x in BEST:
        L = [o for o in O if o['id'] == x]; N = []; Z = []
        for o in L: Z.append(dict(heading='', request=F[x]['request'].rstrip('.') + '. This is one part of it, in the middle of the text: no introduction and no ending.', notes=list(range(len(N) + 1, len(N) + 1 + len(o[arm]))))); N += o[arm]
        M['%s|fresh|%s' % (arm, x)] = dict(notes=N, src=['D'] * len(N), extra=[0] * len(N), cut=[], sections=Z)
        for i, (o, z) in enumerate(zip(L, Z), 1): G['%s|fresh|%s|%d' % (arm, x, i)] = p.head(z['request'], o[arm], 'many', 'many', 'none', max(80, round(1.1 * w(o['place']))))
json.dump(M, open('mix67.json', 'w'), ensure_ascii=False, indent=1); json.dump(dict(G, _n=8), open('job144/gen161.json', 'w'), ensure_ascii=False)
for o in O: print('\n##', o['id'], w(o['place']), 'words | notes', len(o['oa']), len(o['ob']), '| GPT', w(o['oc'])); print('  A:', ' / '.join(o['oa'][:4])[:600]); print('  C:', o['oc'][:300])
print(len(G), 'prompts FERTIG')
