# a model's articles gone over the way Joel does it: not other points, but every sentence made to say exactly what it means to the reader, unpacked and connected. His counted habits (HOW-HE-FIXES.md, 112 of his fixes; 22 flips in his Pangram history) and his own before/after texts as examples. Claude Opus by command line; test inputs only, never training.
import concurrent.futures as cf, json, re, sys
src = open('/home/joel/claude-work/hip-test/repo/state/generation/bigger-rewriter-20261226/editor.py').read().split('T = """')[0]; exec(src)
G = json.load(open('genhum.json')); w = lambda s: len(s.split())
T = """Below are eight texts before and after one editor's hand, then a text for you. Go over it the way he does.

What he changes, counted over 112 of his edits:
- he makes it exact who does what, to whom, and what counts (in 67 of them): "adjunct" becomes "adjunct remedy", "hurt somebody" becomes "hurt themselves";
- he unpacks what is squeezed together: a list in one sentence becomes separate clauses, each with what happens or what to do, and each built differently from the one before;
- he explains a term right where it is used, or takes the plain word;
- he joins an instruction or a claim to its reason, so that the reader sees why it comes now, and joins short sentences that belong together ("..., which is humiliating" for "... And that's not good because ...");
- he puts the payoff first and makes the reader the one who acts or thinks;
- he says the thing instead of correcting or contrasting ("not X but Y", "rather than" and pairs of balanced halves go);
- he takes out closing lines that sum up or sound wise and ends on what to do;
- he cuts what is said twice, obvious or useless; he doesn't tidy: the rhythm stays uneven, a spoken "so", "of course" or "for that matter" may stand where it helps.

Keep the article's points: don't choose others, don't drop one that a reader can use. Add no fact, figure, example, experience or opinion that isn't in it; making a reference exact, explaining a word and giving the connection that is already meant are fine. Think about every sentence: what does it mean to say to this reader, and does it say that? Plain paragraphs. Reply with the text only.
""" + ex + "\n--- YOUR TEXT ---\n"
def un(t):
    try: return max((v for v in json.loads(re.search(r'\{.*\}', t, re.S).group(0), strict=False).values() if isinstance(v, str)), key=len).strip()
    except Exception: return t.strip()
def one(q):
    k, t = q
    for _ in range(3):
        try: r = un(c.ask('claude-opus-5-6', T + t)); assert w(r) > 100; print(k, w(t), '->', w(r), flush=True); return k, r
        except Exception as e: err = e
    print('lost', k, repr(err)[:150], flush=True); return k, None
Q = [('his way|' + k, G[k]['model']) for k in G] + [('his way|' + k, nb[k]) for k in nb]
with cf.ThreadPoolExecutor(8) as x: O = {k: v for k, v in x.map(one, Q) if v}
json.dump(O, open('t-arms8.json', 'w'), ensure_ascii=False); print('DONE', len(O), 'of', len(Q), flush=True)
