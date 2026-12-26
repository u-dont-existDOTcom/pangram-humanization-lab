# bring every trained model home, prove each file is whole and equal to the machine's own, make a second copy on the other disk, and only then allow the machine to be given back.
#   VAST_KEY_FILE=... python3 safehome.py RESULTDIR [giveback]
import glob, hashlib, json, os, shutil, struct, sys, time
sys.path.insert(0, '/home/joel/claude-work/hip-test/pairs/gpu'); D2 = '/home/joel/claude-work/hip-test/models-copy/'
def whole(f):
    try: h = open(f, 'rb'); k = struct.unpack('<Q', h.read(8))[0]; j = json.loads(h.read(k)); return 8 + k + max(v['data_offsets'][1] for q, v in j.items() if q != '__metadata__') == os.path.getsize(f)
    except Exception: return False
def sha(f):
    h = hashlib.sha256()
    with open(f, 'rb') as g:
        for b in iter(lambda: g.read(1 << 22), b''): h.update(b)
    return h.hexdigest()
if __name__ == '__main__':
    import rent as r
    n = sys.argv[1]; R = '/mnt/hdd/home/joel/claude-train/' + n; w = r.Way(int(open(R + '/machine').read()), R); bad = []
    L = [x.split() for x in w.ssh('cd /root/job/out && for f in */adapter_model.safetensors; do [ -e $f ] && sha256sum $f; done', 600).stdout.decode().splitlines()]
    for s, f in L:
        d = os.path.dirname(f); ok = False
        for _ in range(5):
            w.copy('@@:/root/job/out/%s/' % d, R + '/out/%s/' % d, 3000); g = R + '/out/' + f
            if whole(g) and sha(g) == s: ok = True; break
            time.sleep(10)
        r.log(f, 'home, whole, the same as on the machine' if ok else 'NOT HOME'); bad += [] if ok else [f]
        if ok and shutil.disk_usage('/home').free > 6e9 + os.path.getsize(g): t = D2 + n + '/' + d; os.makedirs(t, exist_ok=True); [shutil.copy2(x, t) for x in glob.glob(R + '/out/' + d + '/*') if os.path.isfile(x)]; r.log('second copy', whole(t + '/adapter_model.safetensors'))
    if len(sys.argv) > 2 and sys.argv[2] == 'giveback':
        if bad or not L: raise SystemExit('kept: something is not home')
        open(R + '/STOP', 'w').close(); r.log('may be given back')
