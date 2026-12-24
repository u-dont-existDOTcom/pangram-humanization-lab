import json,os,hashlib
from eng import *
from rules21 import *
# version 7, a diagnosis: can the rewriter move these two texts at all? No version is judged for meaning.
# W = the whole text in one pass at 1.0, the authors' way. L = sentence by sentence at 1.0, taking the first version the plain-code rules let through.
D=json.load(open('v6in.json')); terms=json.load(open('terms6.json')); CP=0.75
terms['E09']=[t for t in terms['E09'] if t not in ('clip-on kind','complete change of clothes')]
fn='v7-h.json'; R=json.load(open(fn)) if os.path.exists(fn) else {}
def seed(*a): return int(hashlib.sha256(('v7|'+'|'.join(map(str,a))).encode()).hexdigest()[:7],16)
def save(): json.dump(R,open(fn+'.tmp','w'),ensure_ascii=False,indent=1); os.replace(fn+'.tmp',fn)
def glue(items):
    t=''
    for s,p in items: t+=('' if not t else '\n\n' if p else ' ')+s
    return t
for k in ('E09','E07'):
    if 'W-'+k not in R:
        src=re.sub(r'\n+','\n',D[k].strip())
        y=post(GEN+'/completion',dict(prompt="<source_text>\n%s\n</source_text>\n\n<target_text>\n"%src,temperature=1.0,top_p=0.95,top_k=0,min_p=0.0,repeat_penalty=1.0,samplers=["top_p","temperature"],stop=["</target_text>"],n_predict=1500,seed=seed('W',k),cache_prompt=False))
        R['W-'+k]=dict(text=re.sub(r'\s*\n\s*','\n\n',y['content'].strip()),stop=y.get('stop_type')); save()
        print('W-'+k,len(R['W-'+k]['text'].split()),'words, stop',y.get('stop_type'),flush=True)
for k in ('E09','E07'):
    S=sents(D[k]); e=R.setdefault('L-'+k,dict(tries=[],kept=[])); acc=e['kept']
    for i in range(len(acc),len(S)):
        src=S[i][0]; bef=' '.join(s for s,_ in S[max(0,i-2):i]); best=None
        for t in range(16):
            y,stop=gen(S,acc,i,1.0,seed('L',k,i,t)); q=rules(src,y,bef,terms.get(k,[])); cp=round(copied(src,y),2)
            if stop!='word': q.append('did not stop')
            ok=not q and not (len(toks(src))>=8 and cp>CP); e['tries'].append(dict(i=i+1,t=t,out=y,rules=q,copy=cp,taken=ok))
            if ok: best=y; break
        acc.append(best or src); save()
    e['text']=glue([(a,S[i][1]) for i,a in enumerate(acc)]); e['source_kept']=[i+1 for i,a in enumerate(acc) if a==S[i][0]]; save()
    print('L-'+k,len(e['text'].split()),'words,',len(e['tries']),'tries, source kept',e['source_kept'],flush=True)
print('DONE',flush=True)
