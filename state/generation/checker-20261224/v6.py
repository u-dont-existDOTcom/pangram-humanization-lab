import json,os,hashlib
from eng import *
from rules21 import *
CP=0.75; N=16
D=json.load(open('v6in.json')); terms=json.load(open('terms6.json'))
fn='v6-h.json'; R=json.load(open(fn)) if os.path.exists(fn) else {}
def seed(k,i,t): return int(hashlib.sha256(('v6|%s|%d|%d'%(k,i,t)).encode()).hexdigest()[:7],16)
def save(): json.dump(R,open(fn+'.tmp','w'),ensure_ascii=False,indent=1); os.replace(fn+'.tmp',fn)
def go_on(r,src):
    """the text so far, before anybody has judged: the offered version nearest the source, else the least copied near-copy, else the source"""
    o=[x for x in r if x['why']=='offered']; c=[x for x in r if x['why']=='copy']
    return max(o,key=lambda x:x['copy'])['out'] if o else min(c,key=lambda x:x['copy'])['out'] if c else src
for k in ('E09','E07'):
    S=sents(D[k]); acc=[]
    for i,(src,_) in enumerate(S):
        sid='%s-%d'%(k,i+1); bef=' '.join(s for s,_ in S[max(0,i-2):i]); e=R.setdefault(sid,dict(src=src,para=S[i][1],tries=[])); r=e['tries']; seen={x['out'] for x in r}
        for t in range(len(r),N):
            T=0.8 if t%2==0 else 1.0; y,stop=gen(S,acc,i,T,seed(k,i,t)); x=dict(T=T,out=y)
            if y in seen: x['why']='repeat'
            else:
                seen.add(y); q=rules(src,y,bef,terms.get(k,[]))
                if stop!='word': q.append('did not stop')
                cp=round(copied(src,y),2)
                if q: x.update(why='rules',rules=q,copy=cp)
                elif len(toks(src))>=8 and cp>CP: x.update(why='copy',copy=cp)
                else: x.update(why='offered',copy=cp)
            r.append(x); save()
        e['so_far']=go_on(r,src); acc.append(e['so_far']); save()
        print(sid,sum(x['why']=='offered' for x in r),'offered of',len(r),flush=True)
print('DONE',flush=True)
