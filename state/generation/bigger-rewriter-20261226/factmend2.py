# factmend.py with the repairs worded in passing (as reword.py), and a refused repair tried once more with the objection.   python3 factmend2.py IN.json OUT.json LOG.json ROUNDS [BEFORE.json]
#   with BEFORE ({id: text}): only paragraphs that aren't in the earlier version may be touched (places written anew); everything else stays word for word
import concurrent.futures as cf, json, re, statistics as st, sys
A = sys.argv; sys.argv = [A[0], 'x', 'x']
from factmend import js, judge, Q, KINDS, w
from source76 import F, cutof
P = """You are the last editor of an ARTICLE that somebody wrote anew from an author's draft (ORIGINAL), on purpose in other words. It is meant to sound the way it does: loose, spoken, a little untidy. A checker has listed where it departs from the draft. Mend each of these with the smallest change that puts it right.

- made up: take just that out; if a sentence says nothing without it, cut the sentence. If the checker is wrong and it is something everybody knows, or a plain reason or example, leave it.
- different: say what the ORIGINAL says, by changing as few words as you can.
- missing: put the point where it belongs, next to what it goes with. If it is said already somewhere, or listed under LEFT OUT, leave it.

How it has to sound: the way the writer of this article talks, as he would add or correct it in passing. Half a sentence is enough. Plain words, other words than the ORIGINAL. Never neat or complete: no dash, no "not X but Y", no row of three, no summing up, no sentence that explains why something matters. Everything else stays word for word.
%s
Reply with JSON only: [{"n": number of the item, "old": "one to three whole sentences copied exactly from the ARTICLE", "new": "the same sentences after the change (empty to cut them)"}]. Leave out the items you leave as they are. Two items in the same sentences go into one entry, with "n" a list.

ORIGINAL
%s

LEFT OUT
%s

ARTICLE
%s

THE CHECKER'S LIST
%s"""
AGAIN = """An editor wanted to mend a place in an article so that it agrees with the author's draft (ORIGINAL). His change was refused. Make a better one: start from BEFORE, change as little as you can, say it as the writer of BEFORE would in passing, half a sentence is enough, plain words, no dash, no "not X but Y", no row of three. Nothing that ORIGINAL doesn't say; everything else in BEFORE stays word for word.
Reply with JSON only: {"new": "..."}

ORIGINAL
%s

BEFORE
%s

HIS CHANGE
%s

WHAT IT WAS FOR
%s

WHY IT WAS REFUSED
%s"""
par = lambda t: [p.strip() for p in re.split(r'\n\s*\n', t) if p.strip()]
def one(j):
    d, t = j; log = []; counts = []; old = set(par(B[d])) if B and d in B else set()
    def check(o, n): c = js('claude-sonnet-5-6', Q % (F[d]['text'], o, n or '(cut)'), r'\{', r'\}') or dict(wrong=['no answer']); return [str(z) for z in (c.get('wrong') or []) + (c.get('lost') or [])]
    for r in range(R):
        x = judge(d, t); counts.append([len(x[z]) for z in KINDS]); I = [(z, y) for z in KINDS for y in x[z]]
        if not I: break
        only = '\nOnly these paragraphs may be touched; leave out every item that would need a change elsewhere:\n' + '\n\n'.join(p for p in par(t) if p not in old) + '\n' if old else ''
        for a in js('codex:gpt-6.2-sol', P % (only, F[d]['text'], cutof('hb|fresh|' + d), t, '\n'.join('%d. %s: %s' % (n, dict(new='made up', changed='different', missing='missing')[z], y) for n, (z, y) in enumerate(I, 1))), r'\[', r'\]') or []:
            if not isinstance(a, dict): continue
            o, n = str(a.get('old') or '').strip(), str(a.get('new') or '').strip(); ns = a.get('n') if isinstance(a.get('n'), list) else [a.get('n')]; items = [I[int(i) - 1] for i in ns if str(i).isdigit() and 0 < int(i) <= len(I)]; e = dict(round=r + 1, old=o, new=n, items=items, stays=False)
            if not o or o == n or t.count(o) != 1: continue
            if old and any(o in p for p in old): continue
            bad = check(o, n)
            if bad:
                e['first'] = n; e['why'] = '; '.join(bad); n = str((js('codex:gpt-6.2-sol', AGAIN % (F[d]['text'], o, n or '(cut)', '; '.join('%s: %s' % z for z in items), e['why']), r'\{', r'\}') or {}).get('new') or '').strip(); bad = check(o, n) if n and n != o else ['nothing better']; e['new'] = n
            if not bad: e['stays'] = True; t = re.sub(r'\n{3,}', '\n\n', re.sub(r'  +', ' ', t.replace(o, n))).strip()
            log.append(e)
    x = judge(d, t); counts.append([len(x[z]) for z in KINDS]); return d, t, log, counts
if __name__ == '__main__':
    D = json.load(open(A[1])); R = int(A[4]); B = json.load(open(A[5])) if len(A) > 5 else {}
    with cf.ThreadPoolExecutor(8) as ex: X = list(ex.map(one, D.items()))
    json.dump({d: t for d, t, _, _ in X}, open(A[2], 'w'), ensure_ascii=False, indent=0); json.dump({d: dict(log=l, counts=c) for d, _, l, c in X}, open(A[3], 'w'), ensure_ascii=False, indent=1)
    for d, t, l, c in X: print(d, 'words', w(D[d]), '->', w(t), '| repairs', sum(e['stays'] for e in l), 'refused', sum(not e['stays'] for e in l), '| made up, different, missing', ' -> '.join('%d %d %d' % tuple(e) for e in c))
    print('a text, before and after:', [' '.join('%s %.1f' % (z, st.mean(c[i][k] for _, _, _, c in X)) for k, z in enumerate(KINDS)) for i in (0, -1)])
