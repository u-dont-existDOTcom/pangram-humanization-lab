import sys, torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer
import os; B = os.environ.get('MERGE_BASE', 'Qwen/Qwen3-4B-Base'); m = AutoModelForCausalLM.from_pretrained(B, torch_dtype=torch.bfloat16); m = PeftModel.from_pretrained(m, sys.argv[1]).merge_and_unload(); m.save_pretrained(sys.argv[2]); AutoTokenizer.from_pretrained(B).save_pretrained(sys.argv[2]); print('MERGED', sys.argv[2], flush=True)
