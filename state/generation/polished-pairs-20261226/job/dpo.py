# one round: the rewriter is moved towards those of its own rewrites that our detector finds more like a person's and that keep what the source says.
#   python dpo.py MODELDIR PAIRS.jsonl OUTDIR ADAPTEROUT      PAIRS: {"source","chosen","rejected"}   OUTDIR gets the merged model
import json, sys, torch
from datasets import Dataset
from peft import LoraConfig
from transformers import AutoModelForCausalLM, AutoTokenizer, set_seed
from trl import DPOConfig, DPOTrainer
base, data, out, ad = sys.argv[1:5]; steps = int(sys.argv[5]) if len(sys.argv) > 5 else -1; g = torch.cuda.is_available(); set_seed(42)
# from round 2 on, a third of the pairs person-against-rewriter on the same content goes in too: the person's own text is the better one (no detector needed there)
import os; k = int(data.rstrip('.jsonl').split('-')[-1]) if data.startswith('sel-') else 1; spin = [json.loads(l) for l in open('spin.jsonl')] if os.path.exists('spin.jsonl') and k > 1 else []; n3 = len(spin) // 2; spin = spin[(k - 2) * n3:(k - 1) * n3]
tok = AutoTokenizer.from_pretrained(base); tok.pad_token = tok.pad_token or tok.eos_token
D = [dict(prompt='<source_text>\n%s\n</source_text>\n\n<target_text>\n' % r['source'].strip(), chosen=r['chosen'].strip() + '\n</target_text>', rejected=r['rejected'].strip() + '\n</target_text>') for r in list(map(json.loads, open(data))) + spin]
L = [len(tok(d['prompt'] + d['chosen'])['input_ids']) for d in D]; D = [d for d, n in zip(D, L) if n < 2300]; print('pairs', len(D), 'longest', max(L), flush=True)
m = AutoModelForCausalLM.from_pretrained(base, torch_dtype=torch.bfloat16 if g else torch.float32, attn_implementation='sdpa'); m.config.use_cache = False
if g: m = m.to('cuda')
cfg = LoraConfig(r=64, lora_alpha=64, lora_dropout=0.0, bias='none', task_type='CAUSAL_LM', target_modules=['q_proj', 'k_proj', 'v_proj', 'o_proj', 'gate_proj', 'up_proj', 'down_proj'])
a = DPOConfig(output_dir='/tmp/dpo', beta=0.1, num_train_epochs=1, max_steps=steps, per_device_train_batch_size=1, gradient_accumulation_steps=8, learning_rate=4e-5 if k == 1 else 8e-5, lr_scheduler_type='cosine', warmup_ratio=.05, max_grad_norm=1.0, logging_steps=5, save_strategy='no', bf16=g, gradient_checkpointing=True, gradient_checkpointing_kwargs={'use_reentrant': False}, report_to=[], max_length=3000, seed=42)
T = DPOTrainer(model=m, args=a, train_dataset=Dataset.from_list(D), processing_class=tok, peft_config=cfg)
T.train(); T.save_model(ad); f = T.model.merge_and_unload(); f.config.use_cache = True; f.save_pretrained(out); tok.save_pretrained(out)
H = [h for h in T.state.log_history if 'rewards/accuracies' in h]; print('ROUND TRAINED', {k: round(H[-1][k], 3) for k in ('loss', 'rewards/accuracies', 'rewards/margins') if k in H[-1]} if H else '', flush=True)
