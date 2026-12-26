# copy a trained model from one rented machine straight to another (fast), so that it can come home from there.   python3 hop.py FROM TO MODEL
import sys, time; sys.path.insert(0, '/home/joel/claude-work/hip-test/pairs/gpu'); import rent as r
W = {}
for n in sys.argv[1:3]: R = '/mnt/hdd/home/joel/claude-train/' + n; W[n] = r.Way(int(open(R + '/machine').read()), R); W[n].find()
a, b = W[sys.argv[1]], W[sys.argv[2]]; d = sys.argv[3]; print('to', b.host)
p = b.S[b.S.index('-p') + 1] if '-p' in b.S else '22'
pub = a.ssh('[ -e /root/.ssh/hop ] || ssh-keygen -q -t ed25519 -N "" -f /root/.ssh/hop; cat /root/.ssh/hop.pub').stdout.decode().strip()
b.ssh('grep -qF "%s" ~/.ssh/authorized_keys || { echo; echo "%s"; } >> ~/.ssh/authorized_keys' % (pub, pub)); t = time.time()   # the file may end without a line break
x = a.ssh("sha256sum /root/job/out/%s/adapter_model.safetensors; rsync -a --partial --exclude 'checkpoint-*' -e 'ssh -i /root/.ssh/hop -p %s -o StrictHostKeyChecking=accept-new' /root/job/out/%s root@%s:/root/job/out/ && echo SENT; true" % (d, p, d, b.host), 900)
print(x.stdout.decode()[-300:], x.stderr.decode()[-300:], '%.0f s' % (time.time() - t)); print(b.ssh('sha256sum /root/job/out/%s/adapter_model.safetensors' % d, 200).stdout.decode())
