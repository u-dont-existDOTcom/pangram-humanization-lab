# the last reader as before (mend190.py), but every change is held against the draft before it stays.   python3 lastread.py IN.json OUT.json LOG.json [ROUNDS]        IN/OUT: {id: text}
import collections, concurrent.futures as cf, json, re, statistics as st, sys
import ccheck as cc
from source76 import F
pick = lambda f, n: re.search(n + r' = """(.*?)"""', open(f).read(), re.S)[1]; READ, MEND, CHECK = pick('reader170.py', 'Q'), pick('mend190.py', 'P'), pick('smallcheck.py', 'Q'); w = lambda t: len(t.split()); fig = lambda x: set(re.findall(r'\d+', x))
def js(m, q, a, b):
    for _ in range(4):
        try: return json.loads(re.search(a + '.*' + b, cc.ask(m, q), re.S)[0], strict=False)
        except Exception: pass
def one(j):
    d, t = j; log = []; asks = []; seen = []
    for r in range(R):
        L = [e for e in js('claude-sonnet-5-6', READ % t, r'\[', r'\]') or [] if isinstance(e, dict) and e.get('quote')]; seen.append(len(L))
        if not L: break
        A = js('codex:gpt-6.2-sol', MEND % (F[d]['text'], t, '\n'.join('%d. %s: "%s" (%s)' % (i, e.get('kind'), e['quote'], e.get('why')) for i, e in enumerate(L, 1))), r'\[', r'\]') or []
        for a in A:
            if not isinstance(a, dict) or not str(a.get('n', '')).isdigit() or not 0 < int(a['n']) <= len(L): continue
            e = L[int(a['n']) - 1]
            if a.get('ask'): asks.append(dict(place=e['quote'], question=a['ask'], suggestions=a.get('suggestions'))); continue
            if a.get('leave') or not a.get('old'): continue
            o, n = a['old'].strip(), (a.get('new') or '').strip(); x = dict(round=r + 1, old=o, new=n, kind=e.get('kind'), stumbled=e.get('why'), why=a.get('why'), stays=False)
            if o == n or t.count(o) != 1: x['refused'] = 'place not found'
            elif new_figures(o, n, F[d]['text']): x['refused'] = 'figures'
            else:
                c = js('claude-sonnet-5-6', CHECK % (F[d]['text'], o, n or '(cut)'), r'\{', r'\}') or dict(wrong=['no answer']); bad = [str(z) for z in (c.get('wrong') or []) + (c.get('lost') or [])]
                if bad: x['refused'] = '; '.join(bad)
                else: x['stays'] = True; t = re.sub(r'\n{3,}', '\n\n', re.sub(r'(?<=\S)[ \t]{2,}', ' ', t.replace(o, n)))
            log.append(x)
    seen.append(len(js('claude-sonnet-5-6', READ % t, r'\[', r'\]') or [])); return d, t.strip(), log, asks, seen
new_figures = lambda o, n, src: bool(fig(o) - fig(n) and n or fig(n) - fig(o) - fig(src))
if __name__ == '__main__':
    D = json.load(open(sys.argv[1])); R = int(sys.argv[4]) if len(sys.argv) > 4 else 2
    with cf.ThreadPoolExecutor(8) as ex: X = list(ex.map(one, D.items()))
    json.dump({x[0]: x[1] for x in X}, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0); json.dump({d: dict(log=l, ask=a, places=s) for d, _, l, a, s in X}, open(sys.argv[3], 'w'), ensure_ascii=False, indent=1)
    for d, t, l, a, s in X: print(d, 'words', w(D[d]), '->', w(t), '| changes', sum(e['stays'] for e in l), 'refused', sum(not e['stays'] for e in l), 'questions', len(a), '| places where the reader stumbles', ' -> '.join(map(str, s)))
    print('a text: %.1f -> %.1f places, per 1,000 words %.1f -> %.1f' % (st.mean(x[4][0] for x in X), st.mean(x[4][-1] for x in X), 1000 * sum(x[4][0] for x in X) / sum(w(D[x[0]]) for x in X), 1000 * sum(x[4][-1] for x in X) / sum(w(x[1]) for x in X)))
