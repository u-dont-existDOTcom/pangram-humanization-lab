# when the pairs from people's posts are ready: builds the training file, starts sft.sh on the rented machine and hands the machine to a fresh drive2.   python3 auto.py ID LAST
import collections, glob, json, os, random, subprocess as sp, sys, time
H = '/home/joel/claude-work/hip-test/'; R = '/mnt/hdd/home/joel/claude-train/run2'; sys.path[:0] = [H + 'pairs/gpu', H + 'pairs']; iid = int(sys.argv[1]); last = sys.argv[2]; log = lambda *a: print(time.strftime('%H:%M:%S', time.gmtime()), *a, flush=True)
while 'END ' not in open(H + 'pairs/people.log').read() and sp.run(['pgrep', '-f', 'polish.py people.jsonl'], capture_output=True).returncode == 0: time.sleep(10)
os.chdir(H + 'pairs'); import polish, rent as r
P = [json.loads(l) for l in open('people-pairs.jsonl')]; G = [p for p in P if polish.good(p)]; O = [json.loads(l) for l in open(H + 'run2/job/old.jsonl')]
D = [dict(id=p['id'], ai=p['ai'], human=p['human']) for p in G] + [dict(id=p['id'], ai=p['ai'], human=p['human']) for p in O]; random.Random(1).shuffle(D); open(H + 'run2/job/train2.jsonl', 'w').write(''.join(json.dumps(d, ensure_ascii=False) + '\n' for d in D))
log('pairs from people', len(G), 'of', len(P), 'with the old ones', len(D), 'words', sum(len(d['human'].split()) for d in D), collections.Counter(p['ask'] for p in G))
w = r.Way(iid, R)
for f in ('train2.jsonl', 'train.py', 'merge.py', 'sft.sh', 'steps2.py'): log(f, w.copy(H + 'run2/job/' + f, '@@:/root/job/' + f, 900))
t = time.time()   # the round at hand may end first, up to 25 minutes
while time.time() - t < 1500:
    o = w.ssh("grep -a -E 'READY|WAITS|DONE' /root/job/loop.log | tail -1").stdout.decode('utf-8', 'replace').strip()
    if o.endswith('READY') and '== ' in o and ' M' in o and 'MCANDS' not in o or 'WAITS' in o or 'DONE' in o: break
    time.sleep(15)
log('last of the old rounds:', o); n = [int(x.split(' M')[1].split()[0]) for x in [o] if ' M' in x and 'MCANDS' not in x]; det = w.ssh("ls -t /root/job/out | grep -E '^e[0-9]+$' | sort -V | tail -1").stdout.decode().strip()
det = w.ssh("cd /root/job/out; for e in $(ls -d e[0-9]* | sort -V); do [ -e $e/heldout.json ] && echo $e; done | tail -1").stdout.decode().strip(); log('newest detector', det)
sp.run("kill -9 $(pgrep -f '^python3 -u drive2.py')", shell=True); time.sleep(1)
w.ssh("pkill -f '[l]oop.sh'; pkill -f '[g]en.py'; pkill -f '[d]et.py'; pkill -f '[d]po2.py'; true"); time.sleep(4); w.ssh("nvidia-smi --query-compute-apps=pid --format=csv,noheader | xargs -r kill -9; cd /root/job; mv loop.log loop-old.log; rm -f STOP FIXED; true"); time.sleep(3)
w.ssh("cd /root/job; rm -rf /root/pi0; (setsid nohup bash sft.sh %s %s > loop.log 2>&1 < /dev/null &)" % (det, last)); time.sleep(20); log(w.ssh('tail -c 300 /root/job/loop.log').stdout.decode('utf-8', 'replace'))
log('new driver', sp.run(['systemd-run', '--user', '--unit=rounds-e', '-p', 'MemoryMax=2G', '--collect'] + ['--setenv=%s=%s' % (k, os.environ[k]) for k in ('VAST_KEY_FILE', 'OPENAI_KEY_FILE')] + ['--setenv=LIMIT_USD=36', '--setenv=MAX_USD=6.5', '--setenv=MAX_HOURS=7.7', '--working-directory=' + H + 'run2', 'bash', '-c', 'exec python3 -u drive2.py %d %s > drive3.log 2>&1' % (iid, R)], capture_output=True, text=True).stderr); log('AUTO ENDED')
