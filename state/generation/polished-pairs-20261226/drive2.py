# takes over the rented machine for loop.sh: claim checks between the rounds, then brings back and gives back.
#   VAST_KEY_FILE=... OPENAI_KEY_FILE=... python3 drive2.py ID RESULTDIR        a file RESULTDIR/STOP ends it after the step at hand; RESULTDIR/KEEP leaves the machine rented
import json, os, sys, time
sys.argv_saved = sys.argv[:]; sys.path.insert(0, '/home/joel/claude-work/hip-test/run2'); import drive as d
r = d.r; log = r.log; d.LAM = 0.35; d.LAMB = 0.3; iid = int(sys.argv[1]); res = sys.argv[2]; i = r.api('GET', 'instances/%d/?owner=me' % iid)['instances']; t0 = i['start_date']; rate = i['dph_total']; w = r.Way(iid, res); seen = set(); sent = set(); shown = 0
log('attached', iid, '$%.3f/h' % rate, 'running %d minutes' % ((time.time() - t0) / 60)); MAXU = float(os.environ.get('MAX_USD', '6')); MAXH = float(os.environ.get('MAX_HOURS', '7.6'))
try:
    while True:
        time.sleep(25); end = False
        try:
            if os.path.exists(res + '/STOP'): w.ssh('touch /root/job/STOP')
            raw = w.ssh("grep -a -E '^== |DONE|FAILED|HELD OUT|^sources|^pairs|ROUND TRAINED|Error' /root/job/loop.log | tail -n 60; echo ::; tail -c 300 /root/job/loop.log").stdout.decode('utf-8', 'replace'); big, _, tail = raw.partition('::')
            for l in big.split('\n'):
                if l.strip() and l not in seen: seen.add(l); log('  ', l[:260])
            if time.time() - shown > 900: shown = time.time(); log('   ...', (tail.replace('\r', '\n').strip().split('\n') or [''])[-1][:120], '$%.2f so far' % ((time.time() - t0) / 3600 * rate))
            w.copy('@@:/root/job/loop.log', res + '/', 120); w.copy('@@:/root/job/out/texts/', res + '/out/texts/', 300)
            for k in range(3, 60):
                if k > 21 and 'MCANDS %d READY' % k in big and k not in sent and w.copy('@@:/root/job/out/mcands-%d.json' % k, res + '/', 600):
                    d.select(res + '/mcands-%d.json' % k, res + '/msel-%d.jsonl' % k)
                    if w.copy(res + '/msel-%d.jsonl' % k, '@@:/root/job/', 600): w.ssh('touch /root/job/msel-%d.ok' % k); sent.add(k)
            end = 'LOOP DONE' in big or 'JOB FAILED' in big
        except Exception as e: log('could not look this time', repr(e)[:200])
        if end: break
        if (time.time() - t0) / 3600 * rate > MAXU or time.time() - t0 > MAXH * 3600: log('limit reached'); break
    ok = any(w.copy('@@:/root/job/out/', res + '/out/') and w.copy('@@:/root/job/loop.log', res + '/') for _ in range(4)); log('brought back' if ok else 'NOT ALL BROUGHT BACK')
finally:
    if os.path.exists(res + '/KEEP'): log('left rented, as asked')
    else: r.give_back(iid, t0, rate)
    log('DRIVE2 ENDED')
