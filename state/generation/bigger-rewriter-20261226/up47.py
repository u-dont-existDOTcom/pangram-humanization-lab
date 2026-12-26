# brings number 47 to the second machine: the bare model, c0 and the seven rounds' adapters one on top of the other.   VAST_KEY_FILE=... python3 up47.py
import os, sys, time
sys.path.insert(0, '/home/joel/claude-work/hip-test/pairs/gpu'); import rent as r
O = '/mnt/hdd/home/joel/claude-train/run2/out/'; U = '/mnt/hdd/home/joel/claude-train/up47/'; R = '/mnt/hdd/home/joel/claude-train/run3b'; w = r.Way(int(open(R + '/machine').read()), R); w.ssh('mkdir -p ' + ' '.join('/root/up/' + d for d in ['c0'] + ['m%d' % i for i in range(41, 48)])); t0 = time.time(); n = 0
for d in ['c0'] + ['m%d' % i for i in range(41, 48)]:
    for f in ('adapter_config.json', 'adapter_model.safetensors'):
        a = U + 'c0.safetensors' if (d, f) == ('c0', 'adapter_model.safetensors') else O + d + '/' + f
        if not w.copy(a, '@@:/root/up/%s/%s' % (d, f), 3000): raise SystemExit('could not send ' + a)
        n += os.path.getsize(a)
    r.log(d, 'there, %.0f MB in %.0f s' % (n / 1e6, time.time() - t0))
S = """import torch, os
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer
B='Qwen/Qwen3-4B-Base'; m=AutoModelForCausalLM.from_pretrained(B,torch_dtype=torch.bfloat16)
for d in ['c0']+['m%d'%i for i in range(41,48)]: m=PeftModel.from_pretrained(m,'/root/up/'+d).merge_and_unload(); print('merged',d,flush=True)
m.save_pretrained('/root/m47'); AutoTokenizer.from_pretrained(B).save_pretrained('/root/m47'); print('M47 THERE',flush=True)
"""
open('/tmp/merge47.py', 'w').write(S); w.copy('/tmp/merge47.py', '@@:/root/job/merge47.py', 60)
w.ssh('cd /root/job; export HF_HOME=/root/hf; (CUDA_VISIBLE_DEVICES= setsid nohup python merge47.py > merge47.log 2>&1 < /dev/null &)'); time.sleep(90)
for _ in range(30):
    x = w.ssh('tail -c 300 /root/job/merge47.log').stdout.decode('utf-8', 'replace')
    if 'M47 THERE' in x or 'Error' in x: break
    time.sleep(20)
r.log(x[-300:]); r.log('UP47 END')
