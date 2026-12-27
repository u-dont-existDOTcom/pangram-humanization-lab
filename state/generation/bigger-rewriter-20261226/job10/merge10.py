# lays adapters over the base one after the other, each with its own strength, and saves the model.   python merge10.py OUT ADAPTER[:STRENGTH] ...
import os, sys, torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer
B = os.environ['MERGE_BASE']; m = AutoModelForCausalLM.from_pretrained(B, torch_dtype=torch.bfloat16)
for a in sys.argv[2:]:
    a, _, s = a.partition(':'); s = float(s or 1); p = PeftModel.from_pretrained(m, a); n = 0
    for x in p.modules():
        if isinstance(getattr(x, 'scaling', None), dict) and 'default' in x.scaling: x.scaling['default'] *= s; n += 1
    print('adapter', a, 'at', s, 'in', n, 'layers', flush=True); m = p.merge_and_unload()
m.save_pretrained(sys.argv[1]); AutoTokenizer.from_pretrained(B).save_pretrained(sys.argv[1]); print('MERGED', sys.argv[1], flush=True)
