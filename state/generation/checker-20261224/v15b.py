import json,os,hashlib
from eng import *
from rules21 import *
# version 15, step 3: 16 versions of each source sentence whose claim moved in the chosen whole-text version, with the finished text so far in front.
# v15b-in.json: {text: {"S": [[source sentence, starts a paragraph]], "units": [{"keep": text, "para": bool} | {"redo": index in S, "para": bool}]}}
CP=0.75; N=16; WIN=8
D=json.load(open('v15b-in.json')); terms=json.load(open('v15-terms.json'))
fn='v15b-h.json'; R=json.load(open(fn)) if os.path.exists(fn) else {}
def seed(k,i,t): return int(hashlib.sha256(('v15b|%s|%d|%d'%(k,i,t)).encode()).hexdigest()[:7],16)
def save(): json.dump(R,open(fn+'.tmp','w'),ensure_ascii=False,indent=1); os.replace(fn+'.tmp',fn)
def make(S,done,i,para,T,sd):
    """rewrite of source sentence i: the source up to it (at most WIN before), and the last WIN finished pieces of the new text"""
    a=max(0,i-WIN); src=join([(s,p and n>0) for n,(s,p) in enumerate(S[a:i+1])])
    pre=join([(t,p and n>0) for n,(t,p) in enumerate(done[-WIN:])]); sep='' if not pre else '\n' if para else ''
    p="<source_text>\n%s\n</source_text>\n\n<target_text>\n"%src+pre+sep
    y=post(GEN+'/completion',dict(prompt=p,temperature=T,top_p=0.95,top_k=0,min_p=0.0,repeat_penalty=1.0,samplers=["top_p","temperature"],stop=["</target_text>"],n_predict=int(len(S[i][0].split())*2.6)+40,seed=sd,cache_prompt=True))
    return re.sub(r'\s*\n\s*',' ',y['content'].strip()),y.get('stop_type')
def go_on(r,src):
    o=[x for x in r if x['why']=='offered']; c=[x for x in r if x['why']=='copy']
    return max(o,key=lambda x:x['copy'])['out'] if o else min(c,key=lambda x:x['copy'])['out'] if c else src
for k,d in D.items():
    S=[tuple(x) for x in d['S']]; done=[]
    for u in d['units']:
        if 'keep' in u: done.append((u['keep'],u['para'])); continue
        i=u['redo']; src=S[i][0]; sid='%s-%d'%(k,i+1); bef=' '.join(s for s,_ in S[max(0,i-2):i])
        e=R.setdefault(sid,dict(src=src,para=u['para'],before=[t for t,_ in done[-2:]],tries=[])); r=e['tries']; seen={x['out'] for x in r}
        for t in range(len(r),N):
            T=0.8 if t%2==0 else 1.0; y,stop=make(S,done,i,u['para'],T,seed(k,i,t)); x=dict(T=T,out=y)
            if y in seen: x['why']='repeat'
            else:
                seen.add(y); q=rules(src,y,bef,terms.get(k,[]))
                if stop!='word': q.append('did not stop')
                cp=round(copied(src,y),2)
                if q: x.update(why='rules',rules=q,copy=cp)
                elif len(toks(src))>=8 and cp>CP: x.update(why='copy',copy=cp)
                else: x.update(why='offered',copy=cp)
            r.append(x); save()
        e['so_far']=go_on(r,src); done.append((e['so_far'],u['para'])); save()
        print(sid,sum(x['why']=='offered' for x in r),'offered of',len(r),flush=True)
print('DONE',flush=True)
