# second set of pairs: the person's text stays the human side; the AI side is the text ChatGPT would hand someone who gave it these notes.
#   python3 polish.py TEXTS.jsonl OUT.jsonl N [threads]        TEXTS: id, text, kind, title (may be empty). Goes on where it stopped; stops at LIMIT_USD.
# Kept: a pair whose AI side says everything the person says (nothing for the rewriter to invent). What the AI side has beyond that is counted, not repaired.
import concurrent.futures as cf, json, os, random, sys, threading, time, ai, make_pairs as m
from repair import FIX
ASK = [
 ("article", 4, "Turn my rough notes into a polished, engaging article for general readers."),
 ("answer", 3, "Someone asked me about this. Using my notes, write the clear, helpful, well-organized answer you would normally give."),
 ("blog", 3, "Write a blog post from my notes. Make it flow well and give it a strong opening and a memorable ending."),
 ("rewrite", 3, "Improve this draft. Make it more professional, polished and engaging."),
 ("essay", 1, "Write a well-structured essay that makes the points in my notes."),
 ("column", 1, "Write an opinion column that makes the points in my notes."),
]
RULE = """ Write it the way you normally write, with your own opening, transitions, wording and ending, and not my sentences. Cover everything in the notes: every fact, number, name, condition, reason, opinion and piece of advice, each as certain as I put it. Don't add new facts, figures, examples or advice.{voice} Use {sp} spelling. About {n} words, in paragraphs. No title, headings, lists or bold. Reply with the text only.

{t}"""
VOICE = ["", "", " Write it in your own neutral voice, not as me."]
MODELS = [("gpt-6-luna", 8), ("gpt-6.1-terra", 2)]
MISS = """Text A holds a person's notes. Text B was written from them. List every fact, number, name, condition, reason, opinion or piece of advice that is in A and is missing from B or says something different in B. Ignore wording, tone, order, jokes, greetings, and who is speaking. Then count the facts, figures, examples and pieces of advice in B that aren't in A; imagery and general framing don't count.
Reply with JSON only: {{"missing":[short lines],"added":[short lines]}}

A
{a}

B
{b}"""
def pick(rng, L): return rng.choices(L, weights=[x[1] for x in L])[0]
def one(r):
    rng = random.Random(r['id']); h = r['text']; a = pick(rng, ASK); mo = pick(rng, MODELS)[0]; k = rng.uniform(1.0, 1.35)
    p = a[2] + RULE.format(voice=rng.choice(VOICE), sp='British' if m.british(h) else 'American', n=int(round(len(h.split()) * k, -1)), t=(('Subject: ' + r['title'] + '\n\n') if r.get('title') else '') + h)
    t, fin, _ = ai.ask(mo, p, 'none', 3500); t = t.strip()
    c, _, _ = ai.ask('gpt-6-luna', MISS.format(a=h, b=t), 'low', 4000, True)
    try: c = {k2: [str(x) for x in json.loads(c).get(k2, [])] for k2 in ('missing', 'added')}
    except Exception: c = None
    first = c; rep = False
    if c and c['missing'] and fin == 'stop':
        b, g, _ = ai.ask('gpt-6-luna', FIX.format(a=h, b=t, d='\n'.join('- ' + x for x in c['missing'])), 'none', 3500)
        d, _, _ = ai.ask('gpt-6-luna', MISS.format(a=h, b=b), 'low', 4000, True)
        try: d = {k2: [str(x) for x in json.loads(d).get(k2, [])] for k2 in ('missing', 'added')}
        except Exception: d = None
        if g == 'stop' and d is not None and len(d['missing']) <= len(c['missing']): t, c, rep = b.strip(), d, True
    return dict(id=r['id'], kind=r['kind'], source=r.get('source'), url=r.get('url'), licence=r.get('licence'), words=len(h.split()), ask=a[0], writer=mo, human=h, ai=t, finish=fin, ratio=round(len(t.split()) / len(h.split()), 2), copied=m.copied(m.straight(t), h), check=c, first_check=first, repaired=rep)
def good(p): return p['finish'] == 'stop' and p['check'] is not None and len(p['check']['missing']) <= 1 and len(p['check']['added']) <= 3 and .8 <= p['ratio'] <= 1.8 and p['copied'] <= .3
if __name__ == '__main__':
    src, out, n = sys.argv[1], sys.argv[2], int(sys.argv[3]); th = int(sys.argv[4]) if len(sys.argv) > 4 else 24
    T = [json.loads(l) for l in open(src)][:n]; done = {json.loads(l)['id'] for l in open(out)} if os.path.exists(out) else set(); L = threading.Lock(); s = dict(stop='', bad=0, n=0)
    def go(r):
        if r['id'] in done or s['stop']: return
        try: p = one(r)
        except SystemExit: s['stop'] = 'spending limit'; return
        except Exception as e:
            s['bad'] += 1; print('failed', repr(e)[:200], flush=True)
            if s['bad'] >= 40: s['stop'] = 'too many failures'
            return
        with L:
            open(out, 'a').write(json.dumps(p, ensure_ascii=False) + '\n'); s['n'] += 1
            if s['n'] % 250 == 0: print(time.strftime('%H:%M:%S', time.gmtime()), s['n'], '$%.2f' % ai.spent(), flush=True)
    with cf.ThreadPoolExecutor(th) as ex: list(ex.map(go, T))
    P = [json.loads(l) for l in open(out)]; g = [p for p in P if good(p)]
    print('END', s['stop'] or 'all read', len(P), 'good', len(g), 'words', sum(p['words'] for p in g), 'missing 0/1/2+', [sum(1 for p in P if p['check'] and min(2, len(p['check']['missing'])) == v) for v in (0, 1, 2)], 'added median', sorted(len(p['check']['added']) for p in P if p['check'])[len(P) // 2 - 1], 'copied median', sorted(p['copied'] for p in P)[len(P) // 2], 'length median', sorted(p['ratio'] for p in P)[len(P) // 2], 'spent $%.3f' % ai.spent(), flush=True)
