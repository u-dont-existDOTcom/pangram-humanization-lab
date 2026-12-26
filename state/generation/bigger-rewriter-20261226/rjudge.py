# the listener on the laptop: what lies in ask/ on the rented machine is judged here by Claude Haiku through the claude command line (Joel's own plan, no API key, ccheck.py) and put into answer/.   VAST_KEY_FILE=... [CHECKER=claude-haiku-5-5|codex:gpt-6-luna] python3 rjudge.py RESULTDIR
import concurrent.futures as cf, json, os, sys, time
os.chdir('/home/joel/claude-work/hip-test/run3'); sys.path[:0] = [os.getcwd(), '/home/joel/claude-work/hip-test/pairs/gpu']; import rent as r, ccheck as c
R = '/mnt/hdd/home/joel/claude-train/' + sys.argv[1]; M = os.environ.get('CHECKER', 'claude-haiku-5-5'); w = r.Way(int(open(R + '/machine').read()), R); os.makedirs(R + '/ask', exist_ok=True); os.makedirs(R + '/answer', exist_ok=True)
while not os.path.exists(R + '/STOP'):
    try:
        L = w.ssh('cd /root/job; for f in ask/*.json; do n=$(basename $f); [ -e answer/$n ] || echo $n; done 2>/dev/null').stdout.decode().split()
        for n in [n for n in L if n != '*.json']:
            if not w.copy('@@:/root/job/ask/' + n, R + '/ask/' + n, 600): continue
            P = json.load(open(R + '/ask/' + n)); f = R + '/answer/' + n; done = json.load(open(f + '.part')) if os.path.exists(f + '.part') else {}; t0 = time.time()
            for _ in range(2):   # what failed once is asked once more; saved every 200, so a stop loses little
                T = [k for k in P if not done.get(k)]
                for i in range(0, len(T), 200): done.update(c.many(M, {k: P[k] for k in T[i:i + 200]}, 8, int(os.environ.get('TH', '10')))); json.dump(done, open(f + '.part', 'w'))
            ok = len(done); r.log(n, 'judged %d of %d in %.0f s, plan use worth $%.2f in all' % (ok, len(P), time.time() - t0, sum(u[2] for u in c.USE)))
            if ok < .9 * len(P): time.sleep(60); continue
            json.dump(done, open(f, 'w')); w.copy(f, '@@:/root/job/answer/.' + n, 600); w.ssh('cd /root/job/answer && mv .%s %s' % (n, n))
    except Exception as e: r.log('could not look this time', repr(e)[:160])
    time.sleep(8)
r.log('RJUDGE ENDED')
