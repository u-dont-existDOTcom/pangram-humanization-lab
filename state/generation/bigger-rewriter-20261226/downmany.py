# a big file home in many streams at once.   python3 downmany.py RUN REMOTEFILE LOCALFILE [STREAMS]
import os, sys, hashlib, time, subprocess as sp, concurrent.futures as cf
sys.path.insert(0, '/home/joel/claude-work/hip-test/pairs/gpu'); import rent as r
run, src, dst = sys.argv[1:4]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 12; res = '/mnt/hdd/home/joel/claude-train/' + run; w = r.Way(int(open(res + '/machine').read()), res); assert w.find()
H, *N = w.ssh('rm -rf /root/down; mkdir -p /root/down; split -b 8M -d -a 4 %s /root/down/ && sha256sum < %s | cut -c1-64; ls /root/down' % (src, src), 200).stdout.decode().split(); d = res + '/down'; os.makedirs(d, exist_ok=True); t = time.time(); done = 0; print(len(N), 'pieces', flush=True)
def one(p):
    for _ in range(4):
        if w.copy('@@:/root/down/' + p, d + '/', 1500) and os.path.exists(d + '/' + p): return os.path.getsize(d + '/' + p)
    return 0
with cf.ThreadPoolExecutor(n) as ex:
    for z in ex.map(one, N): done += z; print('%.0f MB, %.2f MB/s' % (done / 1e6, done / 1e6 / (time.time() - t)), flush=True)
b = b''.join(open(d + '/' + p, 'rb').read() for p in sorted(N))
if hashlib.sha256(b).hexdigest() == H: open(dst + '.part', 'wb').write(b); os.rename(dst + '.part', dst); print('WHOLE', len(b)); sp.run(['rm', '-r', d]); w.ssh('rm -rf /root/down')
else: print('NOT THE SAME')
