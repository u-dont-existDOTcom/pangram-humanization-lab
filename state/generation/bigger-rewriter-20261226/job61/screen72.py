# Joel, 28 Dec 21:53: screen for what is not explained well, overexplained, underexplained, confusing or contradictory; what can't obviously be fixed becomes a question to the author with suggestions.
#   python3 screen72.py ask ARM OUT.json                     prompts for every repaired try (units68-ARM.json, wording after the fact pass)
#   python3 screen72.py put ARM ANSWERS.json                 obvious repairs go in (two readings agree), the rest is kept as questions
import json, re, sys, collections
sys.path.insert(0, 'job32'); from mend13 import split, apply
KINDS = ('confusing', 'contradictory', 'underexplained', 'overexplained', 'badly explained')
P = """You are the first reader of an article before it goes back to its author: a bright person it is meant for, who knows nothing special about the subject. It was asked for like this: %s

The POINTS are what the author wanted to say. The ARTICLE was written from them; its sentences are numbered.

Find the places where a reader stops, shakes his head or skips:
- confusing: one can't tell what is meant, whom or what a word points to, or how a sentence hangs together with the one before.
- contradictory: two places don't agree with each other, or the article says something else than the points. Name both places.
- underexplained: a claim, a term, a figure or a piece of advice stands there without the reason, the how, or what it means for the reader, so it is of no use to him.
- overexplained: something everybody knows is explained, something is said a second time, or a small thing takes more room than it is worth.
- badly explained: the reason given isn't one, the example shows something else, or the steps stand in the wrong order.

Decide for each whether the repair is obvious. It is obvious when the points, the article itself or common knowledge settle it and no author would object. Then give the changed sentences, as few words changed as possible, in the plain tone of the sentences around them. To explain something, add at most one short sentence to the end of the sentence it belongs to. To cut, give an empty string.
The author is asked only about what HIS OWN DRAFT leaves open. If the draft (POINTS, or ORIGINAL where it is given) settles it, the mistake is ours: repair it and don't ask.
It is NOT obvious when only the author can know what he meant, which of two things is right, or what he would say here. Then change nothing. Put one short question to the author, and give two or three suggestions that differ in meaning, each a finished sentence he could take over as it is. Never make up a fact in a suggestion: where a figure, name or experience of his is needed, put what is missing in [brackets].

Only places that matter to a reader, the worst first, at most eight. Nothing about style, tone, commas or informal wording. If there is nothing, reply with [].

Reply with JSON only:
[{"s": [numbers of the sentences], "kind": "one of the five words above", "what": "what stops the reader, at most 15 words", "fix": [{"s": number, "new": "the whole sentence after the change"}]},
 {"s": [...], "kind": "...", "what": "...", "question": "one short question", "suggestions": ["...", "..."]}]

POINTS
%s

ARTICLE
%s"""
num = lambda t: '\n'.join('[%d] %s' % (i, s[0]) for i, s in enumerate(split(t), 1)); ws = lambda s: set(re.findall(r'\w+', s.lower())); like = lambda a, b: len(ws(a) & ws(b)) / max(1, len(ws(a) | ws(b)))
def read(s):
    try: L = json.loads(re.search(r'\[.*\]', s, re.S).group(0), strict=False)
    except Exception: return None
    O = []
    for e in L if isinstance(L, list) else []:
        if not isinstance(e, dict): continue
        S = e.get('s'); S = [int(x) for x in (S if isinstance(S, list) else [S]) if str(x).isdigit()]; k = str(e.get('kind', '')).lower().strip()
        if S and k in KINDS: O.append(dict(s=S, kind=k, what=str(e.get('what', '')), fix=[f for f in e.get('fix') or [] if isinstance(f, dict) and str(f.get('s', '')).isdigit()], question=str(e.get('question') or ''), suggestions=[str(z) for z in e.get('suggestions') or []]))
    
    return O
def made_up(g, t):   # a suggestion never brings a figure or a source the author hasn't given
    x = re.sub(r'\[[^\]]*\]', '', g); return any(d not in t for d in re.findall(r'\d[\d.,]*\d|\d', x)) or any(w in x.lower() and w not in t.lower() for w in ('study', 'studies', 'survey', 'audit', 'according to', 'research', 'reports', 'data show', 'experts'))
def screen(t, answers, need=2, sure=3):   # a question needs two readings, a repair three
    """-> new text, log of repairs, questions"""
    R = [r for r in map(read, answers) if r is not None]; S = split(t); G = []   # findings of different readings that touch the same sentence belong together
    for n, r in enumerate(R):
        for e in r:
            g = next((g for g in G if set(g['s']) & set(e['s'])), None)
            if g is None: G.append(dict(s=set(e['s']), by={n}, L=[e]))
            else: g['s'] |= set(e['s']); g['by'].add(n); g['L'].append(e)
    pick = {}; Q = []; why = {}
    for g in G:
        if len(g['by']) < need: continue
        kind = collections.Counter(e['kind'] for e in g['L']).most_common(1)[0][0]; F = [e for e in g['L'] if e['fix']]; A = [e for e in g['L'] if e['question'] and len(e['suggestions']) >= 2]
        if len(F) >= sure and len(F) > len(A):
            by = collections.defaultdict(list); [by[int(f['s'])].append((str(f.get('new', '')).strip(), e['what'])) for e in F for f in e['fix']]
            for s, V in by.items():
                if len(V) < sure or not 0 < s <= len(S): continue
                old = S[s - 1][0].strip(); cut = [v for v in V if not v[0]]; full = [v for v in V if v[0]]
                if len(old.split()) < 8 and not re.search(r'[.!?:]["”’)]?$', old): continue
                new, w = cut[0] if len(cut) * 2 > len(V) or not full else max(full, key=lambda v: sum(like(v[0], u[0]) for u in full))
                if new != old: pick[s] = new; why[s] = '%s: %s' % (kind, w)
        elif A:
            for e in A: e['suggestions'] = [z for z in e['suggestions'] if not made_up(z, t)]
            A = [e for e in A if len(e['suggestions']) >= 2]
            if not A: continue
            e = max(A, key=lambda e: sum(like(e['question'], z['question']) for z in A) + .2 * len(e['suggestions'])); Q.append(dict(kind=kind, readers=len(g['by']), of=len(R), place=[S[s - 1][0].strip() for s in sorted(set(e['s'])) if 0 < s <= len(S)], what=e['what'], question=e['question'], suggestions=e['suggestions'][:3]))
    new, log = apply(t, [dict(s=s, new=v, why=why[s]) for s, v in sorted(pick.items())]); return new, log, Q
if __name__ == '__main__':
    from importlib import import_module
    M = json.load(open('mix67.json')); what, arm = sys.argv[1:3]; U = 'units68-%s.json' % arm; R = json.load(open(U)); C = collections.Counter(); nt = lambda k: '\n'.join('- ' + M[k.rsplit('|', 1)[0]]['notes'][q - 1] for q in M[k.rsplit('|', 1)[0]]['sections'][int(k.rsplit('|', 1)[1]) - 1]['notes'])
    if what == 'ask':
        F = {}
        for k, v in R.items():
            q, s = k.rsplit('|', 1)
            for x in v: F['%s#%d' % (k, x['i'])] = P % (M[q]['sections'][int(s) - 1]['request'], nt(k), num(x['final']))
        json.dump(F, open(sys.argv[3], 'w'), ensure_ascii=False); print(len(F), 'prompts', max(map(len, F.values())))
    else:
        A = json.load(open(sys.argv[3])); n = 0
        for k, v in R.items():
            for x in v:
                x['screened'], x['log3'], x['questions'] = screen(x['final'], A.get('%s#%d' % (k, x['i']), [])); n += 1; [C.update(['repaired ' + e['why'].split(':')[0]]) for e in x['log3']]; [C.update(['asked ' + q['kind']]) for q in x['questions']]
        json.dump(R, open(U, 'w'), ensure_ascii=False); print(arm, n, 'texts', {a: round(c / n, 2) for a, c in sorted(C.items())})
