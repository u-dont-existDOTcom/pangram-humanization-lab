# can a model's content be made to pass by choosing as a person chooses?  Three ways on the twelve subjects, the third also on the 16 usual drafts. Claude Sonnet writes these test inputs; none of it goes into training.
import concurrent.futures as cf, json, re, ccheck as c
G = json.load(open('genhum.json')); NB = json.load(open('job/tests-nb.json')); w = lambda s: len(s.split())
END = '\nEvery number, name and fact you keep stays exact, with the right degree of certainty. Add no claim, example or experience that isn\'t in the article. Plain paragraphs, no headings, no lists. Reply with JSON only: {"article": "..."}\n\nARTICLE\n'
CH = """The article below covers its subject completely and evenly, as an assistant does: every point an informed reader could expect is there, each with its reason, its condition and its example. A person who knows the subject and sits down to write about it doesn't do that. They have two to four things they really want to tell the reader, spend their words on those, and leave the rest out without a word about it, though somebody could miss it.
"""
LO = """In the article below every sentence is packed: lists of three, a condition or exception hung onto each point, a neat example, an answer to an objection nobody has made. A person who writes about this gives one thing at a time and takes their time over it.
"""
A = {'model chosen': CH + 'Write it as that person would, about two thirds as long. Choose what matters most; what you choose keeps its reasons and details.' + END,
     'model loosened': LO + 'Write it as that person would, as long as it is now: every main point stays, but take out the lists of three, the added conditions and exceptions, the made-up examples and the answers to objections, unless the point is wrong without them; and use the room to say each remaining point more fully in plain words, without adding anything to it.' + END,
     'model chosen and loosened': CH + LO + 'Write it as that person would, about two thirds as long: only the two to four things that matter most, each said fully in plain words; no lists of three, no added conditions, made-up examples or answers to objections, unless the point is wrong without them. What is a hard fact about a thing you chose (a figure, a name, a limit, a warning) stays.' + END}
def one(q):
    n, k, t = q
    for _ in range(3):
        try: r = json.loads(re.search(r'\{.*\}', c.ask('claude-sonnet-5-6', A[n] + t), re.S).group(0), strict=False)['article'].strip(); print(n, k, w(t), '->', w(r), flush=True); return '%s|%s' % (n, k), r
        except Exception as e: err = e
    print('lost', q[:2], repr(err)[:150], flush=True); return '', None
Q = [(n, k, G[k]['model']) for k in G for n in A] + [('model chosen and loosened', k, NB[k]) for k in NB]
with cf.ThreadPoolExecutor(8) as ex: O = {k: v for k, v in ex.map(one, Q) if v}
json.dump(O, open('t-arms6.json', 'w'), ensure_ascii=False); print('DONE', len(O), 'of', len(Q), flush=True)
