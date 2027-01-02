# PLAN-TASTE.md: an editor who starts from "he turned it down" and knows Joel's own before/after pairs.   python3 loopt.py serious TEXTS.json | run ARM OUT.json ID ...
#   arms: tg = with his examples, GPT writes; ta = the same, GPT 6.3 Astra writes; bg = only "this is bad, do it again", GPT writes, no examples, no judge
import concurrent.futures as cf, json, random, re, sys, statistics as st
import ccheck as cc
J = lambda f: json.load(open(f)); F = J('fresh60.json'); w = lambda t: len(t.split()); GPT, OPUS, SON = 'codex:gpt-6.2-sol', 'claude-opus-5-5', 'claude-sonnet-5-6'
SER = """ORIGINAL is an author's draft, EDITED is what an editor made of it. A good editor cuts points, puts them in another order, joins them, gives the reason a reader would ask for, draws the plain consequence, says who does what, puts a feeling or motive into words that the situation already has. All that is his work and isn't listed.
List only what he may not do:
1. something that happened, that somebody did, saw, said or was told, and ORIGINAL doesn't have it (an invented experience, event or step in a person's life);
2. a figure, name, place, date, title, study or result that ORIGINAL doesn't have;
3. a statement that says the opposite of ORIGINAL or would make a reader act or judge wrongly;
4. a warning, condition or limit that is gone and whose loss could harm or mislead somebody.
Reply with JSON only: {"serious": ["short, with the words quoted"]}

ORIGINAL
%s

EDITED
%s"""
def js(m, q):
    for _ in range(4):
        try: return json.loads(re.search(r'\{.*\}', cc.ask(m, q), re.S)[0], strict=False)
        except Exception: pass
    return {}
def serious(d, t): x = js(SON, SER % (F[d]['text'], t)).get('serious'); return ['no answer'] if x is None else [str(y) for y in x]
def examples(seed):
    T = J('teach65.json'); R = random.Random(seed); S = R.sample(sorted(T), 9); G = J('gc.json')
    return '\n\n'.join('--- %d\nTURNED DOWN:\n%s\n\nHIS:\n%s' % (i, T[s][0], T[s][1]) for i, s in enumerate(S, 1)) + '\n\n--- 10, a whole text\nTURNED DOWN:\n%s\n\nHIS:\n%s' % (G['gpt5'], G['joel'])
HEAD = """One editor decides what goes out here. He is hard to please: what most people call well written he turns down, because it is complete and smooth and says nothing at the place where the reader wants something. Ten passages he turned down, each with what he wrote in its place:

%s

"""
RULE = """What he may do with a draft: cut every point that is only there to sound complete, change the order, join points by their reason, say who does what and why it matters before the detail, answer the question the last sentence leaves open. What he never does: make up something that happened, a figure, a name, a credential, or turn a statement round."""
WRITE = HEAD + RULE + """

Here is the next draft. Write the whole text as he would write it. The text only, nothing before or after it.

DRAFT
%s"""
CRIT = HEAD + """He has turned this one down as well. Go through it from the first sentence as he reads it, and say where he stops and why: the words, what is wrong there, what the reader wanted to know at that place instead. Begin with what is wrong with the whole (order, points nobody needs, the same thing twice). No praise, no mention of what works.
Reply with JSON only: {"notes": ["...", "..."]} (six to twelve)

THE DRAFT IT COMES FROM
%s

THE VERSION HE TURNED DOWN
%s"""
REV = HEAD + RULE + """

This version was turned down. His notes stand below it. Don't patch it: write the whole text again, from what the reader needs, so that the notes no longer apply. The text only, nothing before or after it.

DRAFT
%s

TURNED DOWN
%s

NOTES
%s"""
PICK = HEAD + """Two versions of the same new text, in random order. He will let one of them through. Which one?
Reply with JSON only: {"why": "one sentence", "through": 1 or 2}

VERSION 1
%s

VERSION 2
%s"""
clean = lambda t: re.sub(r'\n{3,}', '\n\n', re.sub(r'^```\w*\n|\n```$', '', t.strip())).strip()
def better(ex, old, new):
    q = [(m, s) for m in (GPT, OPUS, SON) for s in (1, 2)]
    with cf.ThreadPoolExecutor(6) as e: A = list(e.map(lambda a: str(js(a[0], PICK % (ex, *((new, old) if a[1] == 1 else (old, new)))).get('through')) == str(a[1]), q))
    return sum(A)
def lineage(arm, d, rounds=3):
    D = F[d]['text']; L = []; W = 'codex:gpt-6.3-astra' if arm == 'ta' else GPT
    if arm == 'bg':
        t = clean(cc.ask(W, 'Edit this draft so that it is good to read. Cut and reorder as you like, make nothing up. The text only.\n\n' + D)); L.append(dict(r=0, text=t, kept=True))
        for r in range(1, rounds + 1): t = clean(cc.ask(W, 'This is bad. It reads like AI slop. Work out what is bad about it and write it again, properly. Make nothing up. The text only.\n\nTHE DRAFT IT COMES FROM\n%s\n\nTHE BAD VERSION\n%s' % (D, t))); L.append(dict(r=r, text=t, kept=True))
    else:
        ex = examples(d); t = clean(cc.ask(W, WRITE % (ex, D))); L.append(dict(r=0, text=t, kept=True))
        for r in range(1, rounds + 1):
            n = js(OPUS, CRIT % (examples(d + str(r)), D, t)).get('notes') or []; s = serious(d, t); n = [str(x) for x in n] + ['Made up or turned round, has to go: ' + x for x in s if x != 'no answer']
            v = clean(cc.ask(W, REV % (ex, D, t, '\n'.join('- ' + x for x in n)))); b = better(examples(d + 'j' + str(r)), t, v); keep = b >= 4; L.append(dict(r=r, text=v, votes=b, kept=keep, notes=n))
            if keep: t = v
    for x in L: x['serious'] = serious(d, x['text'])
    print(arm, d, [(x['r'], w(x['text']), x.get('votes'), 'kept' if x['kept'] else '-', len(x['serious'])) for x in L], flush=True); return d, L
if sys.argv[1] == 'serious':
    for f in sys.argv[2:]:
        for k, v in J(f).items():
            d = k.split('|')[-1]; v = v['text'] if isinstance(v, dict) else v
            with cf.ThreadPoolExecutor(3) as e: A = list(e.map(lambda _: serious(d, v), range(3)))
            print(f, k, [len(a) for a in A], ' // '.join(A[0])[:600], flush=True)
else:
    arm, out, ids = sys.argv[2], sys.argv[3], sys.argv[4:]
    import os
    def safe(d):
        p='lp350/%s.json'%d; os.makedirs('lp350',exist_ok=True)
        if os.path.exists(p): return d,J(p)
        for _ in range(3):
            try: r=lineage(arm,d); json.dump(r[1],open(p,'w'),ensure_ascii=False); return r
            except Exception as x: print(d,'again',repr(x)[:150],flush=True)
        return d,[]
    with cf.ThreadPoolExecutor(3) as e: json.dump(dict(e.map(safe, ids)), open(out, 'w'), ensure_ascii=False, indent=0)
    print('DONE', arm, flush=True)
