# free measurements on the rented machine: texts kept apart, more rounds, freer sampling, and how predictable every text is to the bare model
import json, sys, torch, math
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer, set_seed
M='Qwen/Qwen3-4B-Base'; ad=sys.argv[1]; name=sys.argv[2]; I=json.load(open('/root/job/diag/in.json')); out='/root/job/out/texts/diag-%s.json'%name
tok=AutoTokenizer.from_pretrained(M); tok.pad_token=tok.pad_token or tok.eos_token
m=PeftModel.from_pretrained(AutoModelForCausalLM.from_pretrained(M,torch_dtype=torch.bfloat16,attn_implementation='sdpa'),ad).eval().to('cuda')
@torch.no_grad()
def write(t,seed=1,top_p=.95,temp=1.0):
    x=tok(['<source_text>\n%s\n</source_text>\n\n<target_text>\n'%t.strip()],return_tensors='pt').to('cuda'); set_seed(seed)
    y=m.generate(**x,do_sample=True,temperature=temp,top_p=top_p,top_k=0,max_new_tokens=int(len(tok(t)['input_ids'])*1.8)+60,stop_strings=['</target_text>'],tokenizer=tok,pad_token_id=tok.pad_token_id)
    z=tok.decode(y[0][x['input_ids'].shape[1]:],skip_special_tokens=True); return z.split('</target_text>')[0].strip()
@torch.no_grad()
def odd(t):
    """mean surprise per token under the bare model, and the share of tokens that were its first guess"""
    i=tok(t,return_tensors='pt').to('cuda')['input_ids']
    with m.disable_adapter(): l=m(i).logits[0,:-1].float()
    p=torch.log_softmax(l,-1); y=i[0,1:]; s=-p[torch.arange(len(y)),y]; e=-(p.exp()*p).sum(-1); return dict(surprise=round(s.mean().item(),3),expected=round(e.mean().item(),3),first=round((l.argmax(-1)==y).float().mean().item(),3),tokens=len(y))
R=dict(texts={},odd={})
def save(): json.dump(R,open(out,'w'),ensure_ascii=False,indent=1)
for k,t in I['write'].items(): R['texts'][name+'|'+k]=write(t); save()
for k,t in I['N'].items():
    a=t
    for r in (1,2,3): a=write(a,seed=r); R['texts']['%s|%s|round%d'%(name,k,r)]=a
    R['texts']['%s|%s|free'%(name,k)]=write(t,seed=1,top_p=1.0); save(); print(k,flush=True)
for k,t in list(I['known'].items())+list(R['texts'].items()): R['odd'][k]=odd(t)
save(); print('DIAG DONE',flush=True)
