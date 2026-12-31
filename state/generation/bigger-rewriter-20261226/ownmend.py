# the same repairs as factmend.py, but the writer (n24) makes them, not GPT: the strict judge's list becomes the editor's notes, the writer revises the paragraphs, GPT only picks.
#   python3 ownmend.py start TEXTS.json UNITS.json          {id: text} -> units for loop90/loop92 (one section, field raw)
#   python3 ownmend.py notes UNITS.json FIELD ANSWERS.json   judge, then the notes in the form loop90.py write reads
import concurrent.futures as cf, json, re, statistics as st, sys
import ccheck as cc
from source76 import J, F, cutof
from loop90 import par
P = """You are the editor of an article that a writer has written anew from an author's draft (ORIGINAL), on purpose in other words. Its paragraphs are numbered. A checker has listed where it departs from the draft. Turn his list into notes for the writer, who revises himself: quote the place and tell him in key words what is wrong and what has to be said there. You never write the sentence for him.

- made up: tell him what has to go. If it is something everybody knows, or a plain reason or example, leave the item out.
- different: tell him what the ORIGINAL says, with the figure, name, cause, condition or order he needs.
- missing: quote the end of the sentence after which the point belongs and tell him the point, with its figures, names and conditions. If the article says it already somewhere, or it stands under LEFT OUT, leave the item out.
At most three notes a paragraph; put items that belong together into one note.

Reply with JSON only: [{"p": number of the paragraph, "quote": "3 to 10 words copied exactly from it", "kind": "made up, different or missing", "say": "5 to 35 words, telegram style"}]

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
if sys.argv[1] == 'start':
    D = json.load(open(sys.argv[2])); json.dump({'wk|fresh|%s|1' % d: [dict(i=0, raw=t)] for d, t in D.items()}, open(sys.argv[3], 'w'), ensure_ascii=False); print(len(D), 'texts')
else:
    R = json.load(open(sys.argv[2])); f = sys.argv[3]
    def one(k):
        q = k.rsplit('|', 1)[0]; d = q.split('|')[2]; t = R[k][0][f]; x = js('claude-sonnet-5-6', J % (F[d]['text'], cutof(q), t), r'\{', r'\}') or {}; I = [(z, str(y)) for z in ('new', 'changed', 'missing') for y in x.get(z) or []]
        A = js('codex:gpt-6.2-sol', P % (F[d]['text'], cutof(q), '\n\n'.join('[%d] %s' % (i, y) for i, y in enumerate(par(t), 1)), '\n'.join('%d. %s: %s' % (i, dict(new='made up', changed='different', missing='missing')[z], y) for i, (z, y) in enumerate(I, 1))), r'\[', r'\]') if I else []
        return k, [json.dumps(A or [], ensure_ascii=False)], [len(x.get(z) or []) for z in ('new', 'changed', 'missing')], len(A or [])
    with cf.ThreadPoolExecutor(8) as ex: X = list(ex.map(one, R))
    json.dump({k: a for k, a, _, _ in X}, open(sys.argv[4], 'w'), ensure_ascii=False); print({k.split('|')[2]: (c, n) for k, _, c, n in X}); print('made up %.1f, different %.1f, missing %.1f a text; notes %.1f' % (*(st.mean(c[i] for _, _, c, _ in X) for i in range(3)), st.mean(n for *_, n in X)))
