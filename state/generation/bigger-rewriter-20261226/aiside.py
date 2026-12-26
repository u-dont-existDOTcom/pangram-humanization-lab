# texts by ChatGPT for a detector that knows AI writing in many dresses, not our rewriter's fingerprint. For every request found by notes.py: (n) an answer from nothing, (s) an AI text said again in one of twelve ways people ask for when they want it to sound human.
#   python3 aiside.py NOTES.jsonl OUT.jsonl MAX [THREADS]        goes on where it stopped
import concurrent.futures as cf, json, os, random, sys, threading
inp, out = map(os.path.abspath, sys.argv[1:3]); MAX = int(sys.argv[3]); TH = int(sys.argv[4]) if len(sys.argv) > 4 else 40; os.chdir('/home/joel/claude-work/hip-test/pairs'); sys.path.insert(0, os.getcwd()); import ai
ST = ["Rewrite this so that it sounds like a person wrote it. Keep what it says.", "Say this again in plain, everyday words, the way you'd explain it to a friend. Keep all the points.", "Rewrite this like a forum post by somebody who knows the subject. Keep every point.",
      "Humanize this text so that it doesn't read as AI-written. Same content.", "Rewrite this the way a college student would write it, simple and a bit loose, same content.", "Make this more casual and conversational. Don't leave anything out.",
      "Rewrite this with varied sentence length, contractions and a few informal phrases. Keep the facts.", "Paraphrase this completely: different words, different sentence structure, same meaning.", "Rewrite this as somebody typing quickly would: short words, some run-on sentences, a small slip here and there. Same content.",
      "Rewrite this in simple English for a general reader. Keep the order and the points.", "Rewrite this in the first person where it fits, like a blog post by an ordinary person. Don't invent facts.", "Rewrite this so it sounds less polished and less formal. No lists, no headings. Same content."]
w = lambda s: len(s.split()); L = threading.Lock(); done = {(r['id'], r['way'][0]) for r in map(json.loads, open(out))} if os.path.exists(out) else set(); R = [json.loads(l) for l in open(inp)]; g = random.Random(4); g.shuffle(R); R = R[:MAX]; n = [0]
def put(**x):
    with L:
        open(out, 'a').write(json.dumps(x, ensure_ascii=False) + '\n'); n[0] += 1
        if n[0] % 500 == 0: print(n[0], '$%.2f' % ai.spent(), flush=True)
def go(r):
    h = random.Random(r['id'] + 'x'); m = h.choices(['gpt-6-luna', 'gpt-6.1-terra'], [75, 25])[0]; own = None
    try:
        if (r['id'], 'n') not in done:
            t, fin, _ = ai.ask(m, '%s About %d words%s' % (r['request'], round(w(r['human']) / 50) * 50, h.choice(['.', ', plain paragraphs, no headings.', ' of running text without lists.'])), 'none' if 'luna' in m else 'low', 5000)
            if fin == 'stop' and w(t) > 80: own = t; put(id=r['id'], way='n', writer=m, t=t)
        if (r['id'], 's') not in done:
            i = h.randrange(12); s = own if own and h.random() < .5 else r['ai']; t, fin, _ = ai.ask(m, ST[i] + '\n\n' + s, 'none' if 'luna' in m else 'low', 5000)
            if fin == 'stop' and w(t) > 60: put(id=r['id'], way='s%d' % i, writer=m, t=t)
    except SystemExit: raise
    except Exception as e: print('failed', str(e)[:80].replace('\n', ' '), flush=True)
print(len(R), 'requests, spent $%.2f' % ai.spent(), flush=True)
with cf.ThreadPoolExecutor(TH) as ex: list(ex.map(go, R))
print('END', n[0], '$%.2f' % ai.spent())
