# Trains the rewriter: the published recipe (Yixuan Even Xu and others, MIT licence) on our pairs.
#   python train.py --data train.jsonl --out out/a                       from the bare base model
#   python train.py --data train.jsonl --out out/b --start ADAPTER       goes on from the published adapter
import argparse, json, torch
from datasets import Dataset
from peft import LoraConfig, PeftModel, TaskType
from transformers import AutoModelForCausalLM, AutoTokenizer, set_seed
from trl import SFTConfig, SFTTrainer
p=argparse.ArgumentParser(); A=p.add_argument
A('--data',required=True); A('--out',required=True); A('--model',default='Qwen/Qwen3-4B-Base'); A('--start',default=None)
A('--batch',type=int,default=1); A('--accum',type=int,default=6); A('--lr',type=float,default=5e-5); A('--epochs',type=float,default=1.0); A('--max-steps',type=int,default=-1); A('--rank',type=int,default=128); A('--max-length',type=int,default=3072)
a=p.parse_args(); set_seed(42); gpu=torch.cuda.is_available()
if gpu: torch.backends.cuda.matmul.allow_tf32=True
tok=AutoTokenizer.from_pretrained(a.model); tok.padding_side='right'
if tok.pad_token_id is None: tok.pad_token=tok.eos_token
R=[json.loads(l) for l in open(a.data)]
D=[dict(prompt=r['prompt'],completion='%s\n</target_text>'%r['human'].strip()) for r in R]
n=[len(tok(d['prompt']+d['completion'])['input_ids']) for d in D]; keep=[d for d,k in zip(D,n) if k<a.max_length]
print('pairs',len(D),'fit',len(keep),'tokens',sum(k for k in n if k<a.max_length),'longest',max(n),flush=True)
m=AutoModelForCausalLM.from_pretrained(a.model,torch_dtype=torch.bfloat16 if gpu else torch.float32,attn_implementation='sdpa'); m.config.use_cache=False
if gpu: m=m.to('cuda')
m.gradient_checkpointing_enable(gradient_checkpointing_kwargs={'use_reentrant':False})
if a.start:
    m=PeftModel.from_pretrained(m,a.start,is_trainable=True); m.enable_input_require_grads(); cfg=None
else: cfg=LoraConfig(r=a.rank,lora_alpha=a.rank,lora_dropout=.05,bias='none',task_type=TaskType.CAUSAL_LM,target_modules=['q_proj','k_proj','v_proj','o_proj','gate_proj','up_proj','down_proj'])
T=SFTTrainer(model=m,train_dataset=Dataset.from_list(keep),processing_class=tok,peft_config=cfg,args=SFTConfig(output_dir=a.out,num_train_epochs=a.epochs,max_steps=a.max_steps,per_device_train_batch_size=a.batch,gradient_accumulation_steps=a.accum,learning_rate=a.lr,lr_scheduler_type='cosine',warmup_ratio=.03,weight_decay=0.0,max_grad_norm=1.0,logging_steps=10,save_strategy='steps',save_steps=200,save_total_limit=1,bf16=gpu,tf32=gpu,gradient_checkpointing=True,gradient_checkpointing_kwargs={'use_reentrant':False},report_to=[],max_length=a.max_length,packing=False,completion_only_loss=True,seed=42))
t=sum(x.numel() for x in T.model.parameters() if x.requires_grad); print('trainable parameters',t,flush=True); assert t>0
import glob as _g; r=T.train(resume_from_checkpoint=bool(_g.glob(a.out+'/checkpoint-*'))); T.save_model(a.out); tok.save_pretrained(a.out)
json.dump(dict(args=vars(a),pairs=len(keep),metrics=r.metrics,log=T.state.log_history),open(a.out+'/training.json','w'),indent=1); print('TRAINED',a.out,r.metrics,flush=True)
