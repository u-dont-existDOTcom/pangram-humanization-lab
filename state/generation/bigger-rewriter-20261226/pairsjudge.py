# Claude Haiku (command line on this laptop, Joel's plan, no API key) checks every new training pair for facts; it only lists what differs. An open model on the rented machine mends the AI side from that list, then Claude checks again. Nothing Claude writes goes into a training text.
#   VAST_KEY_FILE=... python3 pairsjudge.py run3b
import concurrent.futures as cf, json, os, re, sys, time
os.chdir('/home/joel/claude-work/hip-test/run3'); sys.path[:0] = [os.getcwd(), '/home/joel/claude-work/hip-test/pairs/gpu']; import rent as r, ccheck as c
R = '/mnt/hdd/home/joel/claude-train/' + sys.argv[1]; w = r.Way(int(open(R + '/machine').read()), R); O = R + '/out/pairs/'; os.makedirs(O, exist_ok=True); JL = lambda f: [json.loads(l) for l in open(f)]; N = int(os.environ.get('N', '3')); TH = int(os.environ.get('TH', '12'))
RULE = """Below are {n} pairs of texts, A and B. Treat every pair by itself. Compare A and B claim by claim. A claim is any fact, number, name, date, condition, reason, opinion, example, advice or degree of certainty. Wording, order, tone, style, introductions, transitions and summaries of what the text itself says don't matter. A point that one text makes twice in different words and the other only once is neither missing nor added.
Reply with JSON only, one entry for every pair, no pair left out: {{"1":{{"missing":[claims in A that B lacks],"added":[claims in B that A lacks],"changed":[claims both have but that say something different; give both versions]}},"2":...}}. Short lines; empty lists where there is nothing.
"""
def batch(L):
    p = RULE.format(n=len(L)) + ''.join('\n=== PAIR %d ===\nA\n%s\n\nB\n%s\n' % (i + 1, a, b) for i, (_, a, b) in enumerate(L)); out = {}
    for _ in range(3):
        try:
            j = json.loads(re.search(r'\{.*\}', c.ask('claude-haiku-5-5', p), re.S).group(0))
            for i, (k, _, _) in enumerate(L):
                x = j.get(str(i + 1))
                if isinstance(x, dict): out[k] = {z: [str(q) for q in x.get(z) or []] for z in ('missing', 'added', 'changed')}
            if len(out) == len(L): break
        except Exception as e: r.log('again:', str(e)[:120]); time.sleep(8)
    return out
STEP = int(os.environ.get('STEP', '40'))
def judge(P, f):   # {id: (a, b)} -> {id: lists}, saved as it goes
    done = json.load(open(f)) if os.path.exists(f) else {}; T = [k for k in P if k not in done]; t = time.time(); B = [[(k, *P[k]) for k in T[i:i + N]] for i in range(0, len(T), N)]
    for i in range(0, len(B), STEP):
        with cf.ThreadPoolExecutor(TH) as ex: [done.update(x) for x in ex.map(batch, B[i:i + STEP])]
        json.dump(done, open(f + '.tmp', 'w'), ensure_ascii=False); os.replace(f + '.tmp', f)
    n = [sum(len(v) for v in done[k].values()) for k in P if k in done]; r.log(os.path.basename(f), 'judged %d of %d in %.0f s, none differ %d, at most one %d, mean %.1f, plan use worth $%.2f in all' % (len(n), len(P), time.time() - t, sum(x == 0 for x in n), sum(x <= 1 for x in n), sum(n) / max(1, len(n)), sum(u[2] for u in c.USE))); return done
def fetch(n):
    while True:
        try:
            if w.ssh('[ -s /root/job/out/pairs/%s ] && echo yes' % n).stdout.decode().strip() == 'yes' and w.copy('@@:/root/job/out/pairs/' + n, O + n, 600): return JL(O + n)
        except Exception as e: r.log('could not look', repr(e)[:100])
        time.sleep(15)
def put(n):
    for _ in range(20):
        if w.copy(O + n, '@@:/root/job/out/pairs/.' + n, 600): w.ssh('cd /root/job/out/pairs && mv .%s %s' % (n, n)); r.log('sent', n); return
        time.sleep(15)
def save(n, L): open(O + n, 'w').write(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in L))
# file by file: what an open model wrote is checked and sent back at once, so the mending can start
import threading
F = []; H = {}; left = [('w', m) for m in (1, 3, 0, 2, 4)] + [('f', m) for m in (3, 1, 0, 2, 4)]
def there(n):
    try: return w.ssh('[ -s /root/job/out/pairs/%s ] && echo yes' % n).stdout.decode().strip() == 'yes'
    except Exception: return False
while left:
    go = [x for x in sorted(left, key=lambda x: x[0]) if there('%s%d.jsonl' % x)]   # mended ones first
    if not go: time.sleep(10); continue
    s, m = go[0]; X = fetch('%s%d.jsonl' % (s, m))
    if s == 'w': D = judge({x['id']: (x['human'], x['ai']) for x in X}, O + 'cw%d.json' % m); save('c1-%d.jsonl' % m, [dict(x, check=D[x['id']]) for x in X if x['id'] in D]); put('c1-%d.jsonl' % m)
    else: H = {x['id']: x['human'] for x in JL(O + 'c1-%d.jsonl' % m)}; D = judge({x['id']: (H[x['id']], x['ai']) for x in X}, O + 'cf%d.json' % m); F += [dict(x, check=D[x['id']]) for x in X if x['id'] in D]
    left.remove((s, m))
save('c2.jsonl', F); put('c2.jsonl'); r.log('PAIRSJUDGE ENDED')
