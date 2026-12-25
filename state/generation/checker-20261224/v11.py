import json,os,hashlib
from eng import *
from rules21 import *
# version 11: W only (the whole text in one pass at 1.0), two seeds on E09 and E07 as Astra wrote them from their claims (long11.json). No version is judged for meaning.
D=json.load(open('long11.json'))
fn='v11-h.json'; R=json.load(open(fn)) if os.path.exists(fn) else {}
def seed(*a): return int(hashlib.sha256(('v11|'+'|'.join(map(str,a))).encode()).hexdigest()[:7],16)
def save(): json.dump(R,open(fn+'.tmp','w'),ensure_ascii=False,indent=1); os.replace(fn+'.tmp',fn)
for k,n in (('E09',1),('E07',1),('E09',2),('E07',2)):
    q='W%d-%s'%(n,k)
    if q in R: continue
    src=re.sub(r'\n+','\n',D[k].strip())
    y=post(GEN+'/completion',dict(prompt="<source_text>\n%s\n</source_text>\n\n<target_text>\n"%src,temperature=1.0,top_p=0.95,top_k=0,min_p=0.0,repeat_penalty=1.0,samplers=["top_p","temperature"],stop=["</target_text>"],n_predict=1900,seed=seed('W',n,k),cache_prompt=False))
    R[q]=dict(text=re.sub(r'\s*\n\s*','\n\n',y['content'].strip()),stop=y.get('stop_type')); save()
    print(q,len(R[q]['text'].split()),'words, stop',y.get('stop_type'),flush=True)
print('DONE',flush=True)
