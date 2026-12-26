# an adapter in 16 bit: half the size, for the slow way home
import sys, torch, os
from safetensors.torch import load_file, save_file
f = sys.argv[1] + '/adapter_model.safetensors'; d = load_file(f); save_file({k: v.to(torch.bfloat16) for k, v in d.items()}, f + '.tmp', metadata={'format': 'pt'}); os.replace(f + '.tmp', f); print('HALF', f, os.path.getsize(f) // 10**6, 'MB')
