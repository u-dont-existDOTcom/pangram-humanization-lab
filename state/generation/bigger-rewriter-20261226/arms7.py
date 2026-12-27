# is it that a model says what anybody could have guessed?  The same articles without the guessable points, and with nothing else. Claude Sonnet writes these test inputs; none of it goes into training.
import concurrent.futures as cf, json, re, ccheck as c
G = json.load(open('genhum.json')); NB = json.load(open('job/tests-nb.json')); ED = json.load(open('t-ed.json')); w = lambda s: len(s.split())
END = '\nEvery number, name and fact you keep stays exact, with the right degree of certainty. Add no claim, example or experience that isn\'t in the article. Plain paragraphs, no headings, no lists. Reply with JSON only: {"article": "..."}\n\nARTICLE\n'
CH = """The article below covers its subject completely and evenly, as an assistant does: every point an informed reader could expect is there, each with its reason, its condition and its example. A person who knows the subject and sits down to write about it doesn't do that. They have two to four things they really want to tell the reader, spend their words on those, and leave the rest out without a word about it, though somebody could miss it.
"""
LO = """In the article below every sentence is packed: lists of three, a condition or exception hung onto each point, a neat example, an answer to an objection nobody has made. A person who writes about this gives one thing at a time and takes their time over it.
"""
UN = """Imagine a reader who has seen only the title of the article below and who has read a few articles like it. Most of what the article says that reader could have guessed: the standard advice, the usual reasons, the usual cautions, the balanced both-sides sentences, the summing-up. Those are what a good editor cuts, because they tell the reader nothing.
"""
A = {'model unobvious': UN + 'Write the article again without them: keep only what that reader would not have guessed (the particular, the counterintuitive, the exact figure, the detail that comes from knowing the thing), start with the least expected of it, and say each thing with the reason or detail that makes it worth knowing. Between a third and two thirds of the length. A warning or limit that protects somebody stays even if it is obvious.' + END,
     'model obvious': UN + 'Now do the opposite, for a comparison: keep only what that reader could have guessed, with its reasons and conditions, and take out the rest. Between a third and two thirds of the length.' + END}
def one(q):
    n, k, t = q
    for _ in range(3):
        try: r = json.loads(re.search(r'\{.*\}', c.ask('claude-sonnet-5-6', A[n] + t), re.S).group(0), strict=False)['article'].strip(); print(n, k, w(t), '->', w(r), flush=True); return '%s|%s' % (n, k), r
        except Exception as e: err = e
    print('lost', q[:2], repr(err)[:150], flush=True); return '', None
Q = [(n, k, G[k]['model']) for k in G for n in A] + [('model unobvious', k, NB[k]) for k in NB]
with cf.ThreadPoolExecutor(8) as ex: O = {k: v for k, v in ex.map(one, Q) if v}
json.dump(O, open('t-arms7.json', 'w'), ensure_ascii=False); print('DONE', len(O), 'of', len(Q), flush=True)
