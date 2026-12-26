# Joel, 21:33: the AI shape can come out of the flow over several paragraphs though no single paragraph shows it. (1) In the 14 texts that passed, whose flow was it? (2) A person's content in a model's flow; (3) a model's content in a person-like flow. The new versions are written by Claude Sonnet through the command line, for this test only, never for training.
import concurrent.futures as cf, json, re, subprocess, ccheck as c
I = json.load(open('tests-gpt-info.json')); S = json.load(open('tests-gpt.json')); W = json.load(open('job/tests-nb.json')); w = lambda s: len(s.split())
ORD = """Text A is somebody's text, text B an article written from notes on it. List A's main points in A's order, 8 to 14 of them, numbered from 1. Then give the order in which B brings them up (their numbers; leave out what B lacks), and say how many paragraphs of B bring together points that stand apart in A.
Reply with JSON only: {{"n":number of points,"order_in_b":[numbers],"regrouped_paragraphs":number}}

A
{a}

B
{b}"""
AIF = """Here is the content for an article. Forget how it is built. Write the article from scratch the way you would answer this request: "{r}"
Your own thesis at the start, your own outline, one point a paragraph in the order that is most logical to you, your own transitions, a conclusion. Every claim, fact, number, name, example, opinion and condition below must be in it and nothing else. About {w} words, plain paragraphs, no headings, no lists. Reply with the article only.

{t}"""
PF = """Below is a draft an AI wrote. Every single paragraph is all right; what gives it away is how it moves over several paragraphs: general opening, one tidy point after the other, each rounded off, a balancing "still", a summing-up.
Write it so that it moves the way a person's piece does who has thought about this for a while and writes it down in one sitting: thoughts that run over from one paragraph into the next, points of very different weight (one takes half the piece, another half a sentence), something mentioned early and only explained later, a reason given after the fact, no rounding-off at paragraph ends, no announcing what comes, no conclusion that says it again.
Every claim, number, condition, reason, example and piece of advice of the draft must still be there once, with the same certainty. Add nothing: no facts, no people, no experiences, no examples. The same kind of text for the same readers, and it must make sense from start to finish. About {w} words, plain paragraphs. Reply with the text only.

{t}"""
def ask(m, p):
    for _ in range(3):
        try:
            t = c.ask(m, p)
            if t and len(t) > 20: return t.strip()
        except Exception as e: x = e
    return ''
J = {}
for i in range(8): J['order|G%d' % i] = ('claude-haiku-5-5', ORD.format(a=I[i]['human'], b=S['G%d' % i]))
for i in range(6): J['aiflow|G%d' % i] = ('claude-sonnet-5-6', AIF.format(r=I[i]['request'], w=round(w(I[i]['human']) / 10) * 10 if w(I[i]['human']) > 420 else 500, t=I[i]['human']))
for t in ('N1', 'N2', 'N3', 'N4', 'B003', 'B041'): J['personflow|' + t] = ('claude-sonnet-5-6', PF.format(w=round(w(W[t]) / 10) * 10, t=W[t]))
with cf.ThreadPoolExecutor(14) as ex: O = dict(zip(J, ex.map(lambda k: ask(*J[k]), J)))
import statistics as st
for k in J:
    if k.startswith('order'):
        try:
            j = json.loads(re.search(r'\{.*\}', O[k], re.S).group(0)); o = j['order_in_b']; inv = sum(o[a] > o[b] for a in range(len(o)) for b in range(a + 1, len(o))); print(k, j['n'], o, 'pairs in another order %.0f%%' % (100 * inv / max(1, len(o) * (len(o) - 1) / 2)), 'regrouped', j['regrouped_paragraphs'])
        except Exception as e: print(k, 'unread', O[k][:80])
T = {k.replace('|', '~'): v for k, v in O.items() if not k.startswith('order')}; json.dump(T, open('tests-flow.json', 'w'), ensure_ascii=False); print({k: w(v) for k, v in T.items()}); print(T['personflow~N4'][:1500])
