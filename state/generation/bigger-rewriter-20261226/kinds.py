# which of the gathered texts are the kinds customers bring? One short question a text to GPT-6 Luna.   python3 kinds.py IN.jsonl OUT.jsonl [THREADS]     goes on where it stopped
import concurrent.futures as cf, json, os, sys, threading
inp, out = map(os.path.abspath, sys.argv[1:3]); TH = int(sys.argv[3]) if len(sys.argv) > 3 else 80; os.chdir('/home/joel/claude-work/hip-test/pairs'); sys.path.insert(0, os.getcwd()); import ai
Q = """What is this text? Reply with JSON only: {{"kind":"one of: how-to or advice, explainer, essay or opinion, business or workplace, travel or place, science or health explainer, product or review, personal story or reflection, biography or history, news report, press release, reference entry, religious, fiction, other","general":0-10,"prose":0-10,"whole":true or false}}
"general": 10 = it speaks about its subject in general terms anybody could have written after reading up on it; 0 = it hangs on particular people, events, dates or places.
"prose": 10 = fluent, correct, easy English by a native-level writer; 0 = broken, machine-translated or a pile of fragments.
"whole": true if it stands by itself: not cut off, no leftovers of a web page, not a reply to something the reader can't see.

{t}"""
L = threading.Lock(); done = {json.loads(l)['id'] for l in open(out)} if os.path.exists(out) else set(); R = [r for r in map(json.loads, open(inp)) if r['id'] not in done]; print(len(R), 'to do, spent $%.2f' % ai.spent(), flush=True); n = [0]
def go(r):
    try: j = json.loads(ai.ask('gpt-6-luna', Q.format(t=r['human'][:6000]), 'none', 120, True)[0]); x = dict(id=r['id'], kind=str(j.get('kind')), general=float(j.get('general')), prose=float(j.get('prose')), whole=bool(j.get('whole')))
    except SystemExit: raise
    except Exception: return
    with L:
        open(out, 'a').write(json.dumps(x) + '\n'); n[0] += 1
        if n[0] % 5000 == 0: print(n[0], '$%.2f' % ai.spent(), flush=True)
with cf.ThreadPoolExecutor(TH) as ex: list(ex.map(go, R))
print('END', n[0], '$%.2f' % ai.spent())
