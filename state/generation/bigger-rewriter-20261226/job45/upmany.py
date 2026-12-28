# a big file in many streams at once (one stream is slow over a long way).   python3 upmany.py RUN LOCALFILE REMOTEFILE [STREAMS]
import os, sys, hashlib, time, subprocess as sp, concurrent.futures as cf
sys.path.insert(0, '/home/joel/claude-work/hip-test/pairs/gpu'); import rent as r
run, src, dst = sys.argv[1:4]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 12; res = '/mnt/hdd/home/joel/claude-train/' + run; w = r.Way(int(open(res + '/machine').read()), res); assert w.find()
d = res + '/up'; os.makedirs(d, exist_ok=True); size = 8 << 20; b = open(src, 'rb').read(); H = hashlib.sha256(b).hexdigest(); P = []
for i in range(0, len(b), size): p = '%s/%04d' % (d, i // size); open(p, 'wb').write(b[i:i + size]); P.append(p)
w.ssh('mkdir -p /root/up'); t = time.time(); done = 0
def one(p):
    for _ in range(4):
        if w.copy(p, '@@:/root/up/', 1500): return os.path.getsize(p)
    return 0
with cf.ThreadPoolExecutor(n) as ex:
    for z in ex.map(one, P): done += z; print('%.0f MB of %.0f, %.2f MB/s' % (done / 1e6, len(b) / 1e6, done / 1e6 / (time.time() - t)), flush=True)
print(w.ssh('cat /root/up/* > %s.part && [ "$(sha256sum < %s.part | cut -c1-64)" = %s ] && mv %s.part %s && echo WHOLE' % (dst, dst, H, dst, dst), 300).stdout.decode()); sp.run(['rm', '-r', d])
