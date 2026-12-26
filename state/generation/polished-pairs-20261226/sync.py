# brings every new part of the rewriter home while the rounds go on, so that nothing hangs on the last minutes.   VAST_KEY_FILE=... python3 sync.py ID
import os, subprocess as sp, sys, time
sys.path.insert(0, '/home/joel/claude-work/hip-test/pairs/gpu'); import rent as r
R = '/mnt/hdd/home/joel/claude-train/run2'; w = r.Way(int(sys.argv[1]), R); done = set(); os.makedirs(R + '/out', exist_ok=True); miss = 0
while miss < 12:
    try:
        L = w.ssh("cd /root/job/out; for d in c0 det0 m2[0-9] e2[0-9]; do [ -e $d/adapter_model.safetensors ] && echo $d $(stat -c %s $d/adapter_model.safetensors) $(( $(date +%s) - $(stat -c %Y $d/adapter_model.safetensors) )); done").stdout.decode().split('\n'); miss = 0
        for l in L:
            p = l.split()
            if len(p) == 3 and p[0] not in done and int(p[2]) > 60:
                t = time.time(); ok = w.copy('@@:/root/job/out/%s/' % p[0], R + '/out/%s/' % p[0], 2400); f = R + '/out/%s/adapter_model.safetensors' % p[0]
                if ok and os.path.exists(f) and os.path.getsize(f) == int(p[1]): done.add(p[0]); r.log('home:', p[0], int(p[1]) // 10 ** 6, 'MB in', int(time.time() - t), 's')
    except Exception as e: miss += 1; r.log('could not look', repr(e)[:120])
    time.sleep(60)
r.log('SYNC ENDED')
