import torch, os, shutil, sys
from safetensors.torch import load_file, save_file
a, b = load_file('/root/job/n16/adapter_model.safetensors'), load_file('/root/job/nb/adapter_model.safetensors'); assert set(a) == set(b)
os.makedirs('/root/job/nmix', exist_ok=True); save_file({k: ((a[k].float() + b[k].float()) / 2).to(torch.bfloat16) for k in a}, '/root/job/nmix/adapter_model.safetensors'); shutil.copy('/root/job/n16/adapter_config.json', '/root/job/nmix/'); print('MIXED', len(a))
