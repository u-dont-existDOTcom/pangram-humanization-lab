# answers the rented machine's claim checks with Claude Haiku 5.5: what lies in ask/ there is judged here and put into answer/. The key stays on the laptop.   VAST_KEY_FILE=... CLAUDE_KEY_FILE=... EFFORT=... python3 rjudge.py RESULTDIR [MAXDOLLARS]
import concurrent.futures as cf, json, os, sys, time
os.chdir('/home/joel/claude-work/hip-test/run3'); sys.path[:0] = [os.getcwd(), '/home/joel/claude-work/hip-test/pairs/gpu']; import rent as r, judges as j
R = '/mnt/hdd/home/joel/claude-train/' + sys.argv[1]; MAX = float(sys.argv[2]) if len(sys.argv) > 2 else 30; M = 'claude-haiku-5-5'; w = r.Way(int(open(R + '/machine').read()), R); os.makedirs(R + '/ask', exist_ok=True); os.makedirs(R + '/answer', exist_ok=True); usd = lambda: (j.U.get(M, [0, 0])[0] * .1 + j.U.get(M, [0, 0])[1] * .5) / 1e6
while not os.path.exists(R + '/STOP'):
    try:
        L = w.ssh('cd /root/job; for f in ask/*.json; do n=$(basename $f); [ -e answer/$n ] || echo $n; done 2>/dev/null').stdout.decode().split()
        for n in [n for n in L if n != '*.json']:
            if not w.copy('@@:/root/job/ask/' + n, R + '/ask/' + n, 600): continue
            P = json.load(open(R + '/ask/' + n)); f = R + '/answer/' + n; done = json.load(open(f + '.part')) if os.path.exists(f + '.part') else {}; t0 = time.time(); err = []
            def one(k):
                try: return k, j.check(M, *P[k])
                except Exception as e: err.append(str(e)[:160]); return k, None
            for _ in range(2):   # what failed once is asked once more
                with cf.ThreadPoolExecutor(int(os.environ.get('TH', '80'))) as ex: done.update({k: v for k, v in ex.map(one, [k for k in P if not done.get(k)]) if v})
                json.dump(done, open(f + '.part', 'w'))
            ok = len(done); r.log(n, 'judged %d of %d in %.0f s, $%.2f in all' % (ok, len(P), time.time() - t0, usd()), err[:1])
            if ok < .9 * len(P): time.sleep(60); continue
            json.dump(done, open(f, 'w')); w.copy(f, '@@:/root/job/answer/.' + n, 600); w.ssh('cd /root/job/answer && mv .%s %s' % (n, n))
        if usd() > MAX: r.log('spending limit reached'); break
    except Exception as e: r.log('could not look this time', repr(e)[:160])
    time.sleep(8)
r.log('RJUDGE ENDED')
