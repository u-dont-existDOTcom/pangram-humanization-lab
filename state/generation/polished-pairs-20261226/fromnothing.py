# what fails: texts ChatGPT writes from a bare request. One for each of N people's texts, on the same subject, so that a detector of our own learns the writing and not the subject.
#   python3 fromnothing.py TEXTS.jsonl OUT.jsonl N [threads]
import concurrent.futures as cf, json, os, random, sys, threading, time, ai, make_pairs as m
REQ = """Below is something a person wrote. Write the one-sentence request that somebody would type to ChatGPT to get a {form} on the same subject, knowing nothing of what this person says. Name the subject only: none of the person's facts, opinions, figures or names. Reply with the request only.

{t}"""
FORMS = [("blog post", 4), ("how-to article", 3), ("clear explanation for a general reader", 2), ("opinion piece that takes a side", 3), ("travel article", 1), ("practical answer to a question", 3), ("short essay", 1)]
MODELS = [("gpt-6-luna", 70), ("gpt-6.1-terra", 22), ("gpt-6.2-sol", 8)]
def one(r):
    g = random.Random('n' + r['id']); f = g.choices(FORMS, weights=[x[1] for x in FORMS])[0][0]
    if 'travel' in r['kind']: f = 'travel article' if g.random() < .7 else f
    if r['kind'] == 'opinion': f = 'opinion piece that takes a side' if g.random() < .7 else f
    n = g.choice([200, 300, 400, 500, 600, 600, 650]); mo = g.choices([x[0] for x in MODELS], weights=[x[1] for x in MODELS])[0]
    q, _, _ = ai.ask('gpt-6-luna', REQ.format(form=f, t=r['text'][:3000]), 'none', 200); q = q.strip().strip('"')
    t, fin, _ = ai.ask(mo, q + ' About %d words. No title, headings, lists or bold, just paragraphs.' % n, 'low' if 'sol' in mo else 'none', 3000)
    return dict(id=r['id'], kind=r['kind'], form=f, asked=q, writer=mo, words=len(t.split()), finish=fin, ai=m.straight(t).strip(), copied=m.copied(m.straight(t), r['text']))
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
    P = [json.loads(l) for l in open(out)]; print('END', s['stop'] or 'all read', len(P), 'words', sum(p['words'] for p in P), 'spent $%.3f' % ai.spent(), flush=True)
