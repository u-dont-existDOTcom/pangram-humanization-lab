# the free pass: one rewrite of the whole text per seed, temperature 1.0, top_p 0.95, as in every run before.   python write.py ADAPTER TEXTS.json OUT.json [seeds] [model]
import json, sys, torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer, set_seed
ad,tx,out=sys.argv[1:4]; S=int(sys.argv[4]) if len(sys.argv)>4 else 4; M=sys.argv[5] if len(sys.argv)>5 else 'Qwen/Qwen3-4B-Base'; g=torch.cuda.is_available()
tok=AutoTokenizer.from_pretrained(M)
if tok.pad_token_id is None: tok.pad_token=tok.eos_token
m=AutoModelForCausalLM.from_pretrained(M,torch_dtype=torch.bfloat16 if g else torch.float32,attn_implementation='sdpa'); m=PeftModel.from_pretrained(m,ad).merge_and_unload().eval()
if g: m=m.to('cuda')
R=[]
for k,t in json.load(open(tx)).items():
    x=tok(['<source_text>\n%s\n</source_text>\n\n<target_text>\n'%t.strip()],return_tensors='pt').to(m.device); w=len(tok(t)['input_ids'])
    for s in range(1,S+1):
        set_seed(s)
        with torch.no_grad(): y=m.generate(**x,do_sample=True,temperature=1.0,top_p=.95,top_k=0,max_new_tokens=int(w*1.8)+60,stop_strings=['</target_text>'],tokenizer=tok,pad_token_id=tok.pad_token_id)
        z=tok.decode(y[0][x['input_ids'].shape[1]:],skip_special_tokens=True); R.append(dict(text=k,seed=s,ended='</target_text>' in z,words_in=len(t.split()),out=z.split('</target_text>')[0].strip())); print(k,s,R[-1]['ended'],R[-1]['words_in'],len(R[-1]['out'].split()),flush=True)
        json.dump(R,open(out,'w'),ensure_ascii=False,indent=1)
print('WRITTEN',out,flush=True)
