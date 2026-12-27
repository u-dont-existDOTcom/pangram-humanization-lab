# rents one big GPU, starts job.sh, brings texts and the trained adapters home, and keeps the machine for the next step until RESULT/STOP or MAX_HOURS.   VAST_KEY_FILE=... python3 drive.py JOBDIR RESULTDIR
import os, sys, time, json, subprocess as sp
os.environ.setdefault('MAX_USD', '60'); os.environ.setdefault('MAX_HOURS', '14'); sys.path.insert(0, '/home/joel/claude-work/hip-test/pairs/gpu'); import rent as r
from safehome import whole
log = r.log; job, res = map(os.path.abspath, sys.argv[1:3]); [os.makedirs(res + '/out/' + x, exist_ok=True) for x in ('texts', 'many')]
if not os.path.exists(res + '/key'): sp.run(['ssh-keygen', '-q', '-t', 'ed25519', '-N', '', '-C', 'pairs-run', '-f', res + '/key'], check=True)
pub = open(res + '/key.pub').read().strip(); iid = None; t0 = time.time(); rate = 0
boot = 'touch ~/.no_auto_tmux; (sleep %d; curl -s -X DELETE https://console.vast.ai/api/v0/instances/$CONTAINER_ID/ -H "Authorization: Bearer $CONTAINER_API_KEY" -H "Content-Type: application/json" -d "{}") >/dev/null 2>&1 &' % int(r.MAXH * 3600)
q = {"verified": {"eq": True}, "external": {"eq": False}, "rentable": {"eq": True}, "rented": {"eq": False}, "num_gpus": {"eq": 1}, "gpu_name": {"in": os.environ.get("GPUS", "RTX PRO 6000 WS,RTX PRO 6000 S,H100 SXM,H100 PCIE").split(",")}, "reliability2": {"gte": .98}, "inet_down": {"gte": 800}, "inet_up": {"gte": 100}, "cuda_max_good": {"gte": 12.8}, "direct_port_count": {"gte": 1}, "dph_total": {"lte": float(os.environ.get("MAX_RATE", "2"))}, "order": [["dph_total", "asc"]], "type": "on-demand", "limit": 60, "allocated_storage": int(os.environ.get('DISK', '180'))}
O = [o for o in r.api('POST', 'bundles/', q)['offers'] if (o.get('inet_down_cost') or 0) < .02 and not str(o.get('geolocation')).endswith('CN') and (o.get('duration') or 0) > 2 * 86400]; O.sort(key=lambda o: o['dph_total'] / max(1, o.get('dlperf') or 1))
if '--offers' in sys.argv:
    for o in O[:10]: print(o['id'], o['gpu_name'], round(o['dph_total'], 2), o['gpu_ram'], 'speed', round(o.get('dlperf') or 0), round(o['inet_down']), o.get('geolocation'), round(o['reliability2'], 3))
    raise SystemExit
def home(w): w.copy('@@:/root/job/out/many/', res + '/out/many/', 600); return w.copy('@@:/root/job/out/texts/', res + '/out/texts/', 600) and w.copy('@@:/root/job/job.log', res + '/', 120)
try:
    for o in O[:8]:
        try: a = r.api('PUT', 'asks/%d/' % o['id'], dict(client_id='me', image=r.IMAGE, env={}, disk=int(os.environ.get('DISK', '180')), label='pairs-run', onstart=boot, runtype='ssh_direc ssh_proxy'))
        except RuntimeError as e: log('offer gone', str(e)[:160]); continue
        iid = a['new_contract']; t0 = time.time(); rate = o['dph_total']; log('rented', o['gpu_name'], '$%.2f/h' % rate, o.get('geolocation'), iid); r.api('POST', 'instances/%d/ssh/' % iid, dict(ssh_key=pub)); w = r.Way(iid, res); ok = False
        for _ in range(40):
            time.sleep(15); ok = w.find()
            if ok: break
        if ok:
            v = float((w.ssh("curl -sL --max-time 15 -r 0-3000000000 -o /dev/null -w '%{speed_download}' https://huggingface.co/Qwen/Qwen3-14B-Base/resolve/main/model-00001-of-00008.safetensors", 60).stdout.decode() or '0').strip() or 0) / 1e6; log('loads at %.0f MB/s' % v); ok = v >= 25
        if ok: break
        log('no answer or too slow, giving it back'); r.api('DELETE', 'instances/%d/' % iid, {}); iid = None
    if not iid: raise SystemExit('no machine')
    open(res + '/machine', 'w').write(str(iid)); w.ssh('command -v rsync >/dev/null || (apt-get update -qq && apt-get install -y -qq rsync); mkdir -p /root/job', 600)
    if not w.copy(job.rstrip('/') + '/', '@@:/root/job/'): raise SystemExit('upload failed')
    w.ssh('cd /root/job && ([ -e job.log ] || setsid nohup bash job.sh > job.log 2>&1 < /dev/null &)'); log('job started')
    if os.environ.get('LATE'): log('late files up:', w.copy(os.environ['LATE'].rstrip('/') + '/', '@@:/root/job/', 1800))   # big files go up while the machine already works
    seen = set(); shown = 0; got = set()
    while True:
        time.sleep(30)
        try:
            raw = w.ssh("cat /root/job/*.log | grep -a -E '^== |^JOB |HELD OUT|^pairs|TRAINED|^train |Error|error:' | tail -n 60; echo ::; tail -c 300 /root/job/job.log").stdout.decode('utf-8', 'replace'); big, _, tail = raw.partition('::')
            for l in big.split('\n'):
                if l.strip() and l not in seen: seen.add(l); log('  ', l[:260])
            if time.time() - shown > 600: shown = time.time(); log('   ...', (tail.replace('\r', '\n').strip().split('\n') or [''])[-1][:160], '$%.2f so far' % ((time.time() - t0) / 3600 * rate))
            home(w)
            for d in w.ssh('cd /root/job/out; for d in */; do d=${d%/}; [ -e $d/adapter_model.safetensors ] && { [ -e $d/training.json ] || [ -e $d/heldout.json ] || [ -e $d/done ]; } && echo $d; done').stdout.decode().split():
                if d not in got and w.copy('@@:/root/job/out/%s/' % d, res + '/out/%s/' % d, 3000) and whole(res + '/out/%s/adapter_model.safetensors' % d): got.add(d); log('home:', d)
        except Exception as e: log('could not look this time', repr(e)[:200])
        if os.path.exists(res + '/STOP'):
            log('told to stop'); break   # STOP is written by safehome.py, after every model is proved to be home
        if (time.time() - t0) / 3600 * rate > r.MAXU or time.time() - t0 > r.MAXH * 3600 - 1200: log('limit reached'); break
    log('texts home', home(w))
finally:
    if iid: r.give_back(iid, t0, rate)
