import json,os,hashlib
from eng import *
from rules21 import *
# version 16, step 1: the whole text in one pass, four seeds at 0.8 and four at 0.6 on each text of version 15. No version is judged here.
D=json.load(open('long15.json'))
fn='v16-h.json'; R=json.load(open(fn)) if os.path.exists(fn) else {}
def seed(*a): return int(hashlib.sha256(('v16|'+'|'.join(map(str,a))).encode()).hexdigest()[:7],16)
def save(): json.dump(R,open(fn+'.tmp','w'),ensure_ascii=False,indent=1); os.replace(fn+'.tmp',fn)
for k,n in [(k,n) for n in range(1,9) for k in ('N1','N2','N3','N4')]:
    q='W%d-%s'%(n,k)
    if q in R: continue
    src=re.sub(r'\n+','\n',D[k].strip())
    y=post(GEN+'/completion',dict(prompt="<source_text>\n%s\n</source_text>\n\n<target_text>\n"%src,temperature=(0.8 if n%2 else 0.6),top_p=0.95,top_k=0,min_p=0.0,repeat_penalty=1.0,samplers=["top_p","temperature"],stop=["</target_text>"],n_predict=1900,seed=seed('W',n,k),cache_prompt=False))
    R[q]=dict(T=(0.8 if n%2 else 0.6),text=re.sub(r'\s*\n\s*','\n\n',y['content'].strip()),stop=y.get('stop_type')); save()
    print(q,len(R[q]['text'].split()),'words, stop',y.get('stop_type'),flush=True)
print('DONE',flush=True)
