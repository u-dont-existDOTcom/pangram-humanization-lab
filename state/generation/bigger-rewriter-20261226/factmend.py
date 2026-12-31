# the author's points come home: the strict judge lists what a text makes up, says differently or leaves out; GPT mends each with the smallest change; every change is held against the draft by smallcheck's question before it stays.
#   python3 factmend.py IN.json OUT.json LOG.json [ROUNDS]        IN/OUT: {id: text}
import collections, concurrent.futures as cf, json, re, statistics as st, sys
import ccheck as cc
from source76 import J, F, cutof
Q = re.search(r'Q = """(.*?)"""', open('smallcheck.py').read(), re.S)[1]; w = lambda t: len(t.split()); KINDS = ('new', 'changed', 'missing')
P = """You are the last editor of an ARTICLE that somebody wrote anew from an author's draft (ORIGINAL), on purpose in other words. It is meant to sound the way it does: loose, spoken, a little untidy. You don't polish it. A checker has listed where it departs from the draft. Mend each of these with the smallest change that puts it right.

- made up: take just that out; if a sentence says nothing without it, cut the sentence. If the checker is wrong and it is something everybody knows, or a plain reason or example, leave it.
- different: say what the ORIGINAL says, by changing as few words as you can.
- missing: put the point where it belongs, in half a sentence or one short sentence next to what it goes with, said the way this writer talks, in other words than the ORIGINAL. If it is said already somewhere, or listed under LEFT OUT, leave it.
- Everything else stays word for word. Don't smooth, don't join sentences, no dash, no "not X but Y", no slogan, no row of three where two do.

Reply with JSON only: [{"n": number of the item, "old": "one to three whole sentences copied exactly from the ARTICLE", "new": "the same sentences after the change (empty to cut them)"}]. Leave out the items you leave as they are. Two items in the same sentences go into one entry, with "n" a list.

ORIGINAL
%s

LEFT OUT
%s

ARTICLE
%s

THE CHECKER'S LIST
%s"""
def js(m, q, a, b):
    for _ in range(4):
        try: return json.loads(re.search(a + '.*' + b, cc.ask(m, q), re.S)[0], strict=False)
        except Exception: pass
def judge(d, t):
    x = js('claude-sonnet-5-6', J % (F[d]['text'], cutof('hb|fresh|' + d), t), r'\{', r'\}') or {}; return {z: [str(y) for y in x.get(z) or []] for z in KINDS}
def one(j):
    d, t0 = j; t = t0; log = []; counts = []
    for r in range(R):
        x = judge(d, t); counts.append({z: len(x[z]) for z in KINDS}); I = [(z, y) for z in KINDS for y in x[z]]
        if not I: break
        A = js('codex:gpt-6.2-sol', P % (F[d]['text'], cutof('hb|fresh|' + d), t, '\n'.join('%d. %s: %s' % (n, dict(new='made up', changed='different', missing='missing')[z], y) for n, (z, y) in enumerate(I, 1))), r'\[', r'\]') or []
        for a in A:
            if not isinstance(a, dict): continue
            o, n = str(a.get('old') or '').strip(), str(a.get('new') or '').strip(); ns = a.get('n') if isinstance(a.get('n'), list) else [a.get('n')]; items = [I[int(i) - 1] for i in ns if str(i).isdigit() and 0 < int(i) <= len(I)]
            if not o or o == n or t.count(o) != 1: log.append(dict(round=r + 1, old=o, new=n, items=items, stays=False, why='place not found' if o != n else 'nothing changed')); continue
            c = js('claude-sonnet-5-6', Q % (F[d]['text'], o, n or '(cut)'), r'\{', r'\}') or dict(wrong=['no answer']); bad = [str(z) for z in (c.get('wrong') or []) + (c.get('lost') or [])]
            log.append(dict(round=r + 1, old=o, new=n, items=items, stays=not bad, why='; '.join(bad)))
            if not bad: t = re.sub(r'\n{3,}', '\n\n', re.sub(r'  +', ' ', t.replace(o, n)))
    counts.append({z: len(v) for z, v in judge(d, t).items()}); return d, t.strip(), log, counts
if __name__ == '__main__':
    D = json.load(open(sys.argv[1])); R = int(sys.argv[4]) if len(sys.argv) > 4 else 2
    with cf.ThreadPoolExecutor(8) as ex: X = list(ex.map(one, D.items()))
    json.dump({d: t for d, t, _, _ in X}, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0); json.dump({d: dict(log=l, counts=c) for d, _, l, c in X}, open(sys.argv[3], 'w'), ensure_ascii=False, indent=1)
    for d, t, l, c in X: print(d, 'words', w(D[d]), '->', w(t), '| changes', sum(e['stays'] for e in l), 'refused', sum(not e['stays'] for e in l), '| made up, different, missing', ' -> '.join('%d %d %d' % tuple(e[z] for z in KINDS) for e in c))
    print('a text, before and after:', [' '.join('%s %.1f' % (z, st.mean(c[i][z] for _, _, _, c in X)) for z in KINDS) for i in (0, -1)])
