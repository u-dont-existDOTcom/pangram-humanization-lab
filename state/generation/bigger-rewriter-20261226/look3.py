# one command on a rented machine: VAST_KEY_FILE=... python3 look3.py RESULTDIR 'command'      or: look3.py RESULTDIR put LOCAL REMOTE   /   get REMOTE LOCAL      (the machine's number is in RESULTDIR/machine)
import sys; sys.path.insert(0, '/home/joel/claude-work/hip-test/pairs/gpu'); import rent as r
R = '/mnt/hdd/home/joel/claude-train/' + sys.argv[1]; w = r.Way(int(open(R + '/machine').read()), R)
if sys.argv[2] == 'put': print(w.copy(sys.argv[3], '@@:' + sys.argv[4], 900))
elif sys.argv[2] == 'get': print(w.copy('@@:' + sys.argv[3], sys.argv[4], 1800))
else: x = w.ssh(sys.argv[2], 100); print(x.stdout.decode('utf-8', 'replace')[-6000:], x.stderr.decode('utf-8', 'replace')[-1500:])
