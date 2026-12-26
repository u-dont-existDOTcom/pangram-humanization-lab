# one command on the rented machine: VAST_KEY_FILE=... python3 look.py ID 'command'      or: look.py ID put LOCAL REMOTE
import sys; sys.path.insert(0, '/home/joel/claude-work/hip-test/pairs/gpu'); import rent as r
w = r.Way(int(sys.argv[1]), '/mnt/hdd/home/joel/claude-train/run2')
if sys.argv[2] == 'put': print(w.copy(sys.argv[3], '@@:' + sys.argv[4], 300))
elif sys.argv[2] == 'get': print(w.copy('@@:' + sys.argv[3], sys.argv[4], 900))
else: x = w.ssh(sys.argv[2], 100); print(x.stdout.decode('utf-8', 'replace')[-6000:], x.stderr.decode('utf-8', 'replace')[-1500:])
