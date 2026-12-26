# pairs whose AI side is ChatGPT's own prose about a person's facts: the person's text -> bare notes in telegram style -> an article ChatGPT writes from a request and those notes, in its own order and manner -> claim check both ways, one repair, second check.
#   OPENAI_KEY_FILE=... LIMIT_USD=... python3 notes.py IN.jsonl OUT.jsonl [N] [THREADS]        IN: {"id","human",...}; goes on where it stopped
import concurrent.futures as cf, hashlib, json, os, random, re, sys, threading
inp, out = map(os.path.abspath, sys.argv[1:3]); N = int(sys.argv[3]) if len(sys.argv) > 3 else 0; TH = int(sys.argv[4]) if len(sys.argv) > 4 else 40
os.chdir('/home/joel/claude-work/hip-test/pairs'); sys.path.insert(0, os.getcwd()); import ai
NOTES = """Take notes on the text below so that somebody who never sees it could write a different text with exactly the same content.
"notes": every claim, fact, number, name, date, condition, reason, opinion, example, piece of advice and degree of certainty, one per line, in telegram style: a few key words, no full sentences, none of the text's phrasings (use other words wherever a word isn't a name, number or technical term). Leave out nothing and add nothing. Quotations stay word for word, marked as quotes. If the writer speaks about themselves or to somebody, note who.
"request": what a user would type to an AI assistant to get such a text, in one or two everyday sentences (kind of text, subject, for whom), without any of the facts.
Reply with JSON only: {{"request":"...","notes":["..."]}}

{t}"""
WRITE = ["{r}\n\nPlease work all of these points in and don't add any facts, examples or claims of your own. About {w} words, plain paragraphs, no headings or lists.\n\n{n}",
         "Here are my notes:\n\n{n}\n\n{r} Use everything in the notes, nothing that isn't in them. Put it in whatever order reads best. Around {w} words of running text without headings or bullet points.",
         "{r}\n\nIt has to be about {w} words, in paragraphs, no headings, no bullets. The content is fixed: every point below must be in it, and no other facts.\n\n{n}"]
CHECK = """Compare two texts, A and B, claim by claim. A claim is any fact, number, name, date, condition, reason, opinion, example, advice or degree of certainty. Wording, order, tone, style, introductions, transitions and summaries of what the text itself says don't matter.
Reply with JSON only: {{"missing":[claims in A that B lacks],"added":[claims in B that A lacks],"changed":[claims both have but that say something different; give both versions]}}. Short lines; empty lists where there is nothing.

A
{a}

B
{b}"""
FIX = """Below is an article and a list of things to put right in it. Change only what the list asks for, in the article's own manner, and keep everything else as it is. Reply with the whole article and nothing else.

To put right
{l}

Article
{b}"""
L = threading.Lock(); w = lambda s: len(s.split())
def js(p, eff='low', mx=6000, model='gpt-6-luna'):
    for _ in range(2):
        try: return json.loads(ai.ask(model, p, eff, mx, True)[0])
        except (ValueError, KeyError): pass
def grams(t): t = re.findall(r"[a-z0-9']+", t.lower()); return [' '.join(t[i:i + 6]) for i in range(len(t) - 5)]
def one(r):
    h = r['human'].strip(); g = random.Random(r['id']); n = js(NOTES.format(t=h))
    if not n or len(n.get('notes') or []) < 4: return None
    k = [str(x).strip() for x in n['notes']]; m = g.choices(['gpt-6-luna', 'gpt-6.1-terra', 'gpt-6.2-sol'], [60, 25, 15])[0]
    a, fin, _ = ai.ask(m, g.choice(WRITE).format(r=str(n.get('request') or 'Write a text from these notes.'), n='\n'.join('- ' + x for x in k), w=round(w(h) / 10) * 10), 'none' if m == 'gpt-6-luna' else 'low', 6000)
    if fin != 'stop' or w(a) < 60: return None
    c = js(CHECK.format(a=h, b=a))
    if c is None: return None
    d = lambda c: sum(len(c.get(q) or []) for q in ('missing', 'added', 'changed')); first = d(c); rep = False
    if first:
        l = ['Missing, put it in: ' + str(x) for x in c.get('missing') or []] + ['Not in the facts, take it out: ' + str(x) for x in c.get('added') or []] + ['Said differently (A is right): ' + str(x) for x in c.get('changed') or []]
        b, fin, _ = ai.ask(m, FIX.format(l='\n'.join('- ' + x for x in l), b=a), 'none' if m == 'gpt-6-luna' else 'low', 6000)
        if fin == 'stop' and w(b) > 60:
            c2 = js(CHECK.format(a=h, b=b))
            if c2 is not None and d(c2) < first: a, c, rep = b, c2, True
    G = set(grams(h)); q = grams(a)
    return dict(id=r['id'], human=h, ai=a, writer=m, request=n.get('request'), notes=k, check=c, differ=d(c), first=first, repaired=rep, ratio=round(w(a) / w(h), 2), copied=round(sum(x in G for x in q) / max(1, len(q)), 3))
R = [json.loads(l) for l in open(inp)]; R = [r for r in R if 150 <= w(r['human']) <= 950]; random.Random(3).shuffle(R); R = R[:N] if N else R
done = {json.loads(l)['id'] for l in open(out)} if os.path.exists(out) else set(); todo = [r for r in R if r['id'] not in done]; print(len(R), 'texts', len(todo), 'to do, spent $%.2f' % ai.spent(), flush=True); ok = [0, 0]
def go(r):
    try: x = one(r)
    except SystemExit: raise
    except Exception as e: x = None; print('failed', str(e)[:120], flush=True)
    with L:
        ok[1] += 1
        if x: open(out, 'a').write(json.dumps(x, ensure_ascii=False) + '\n'); ok[0] += 1
        if ok[1] % 200 == 0: print(ok, '$%.2f' % ai.spent(), flush=True)
with cf.ThreadPoolExecutor(TH) as ex: list(ex.map(go, todo))
print('END', ok, '$%.2f' % ai.spent())
