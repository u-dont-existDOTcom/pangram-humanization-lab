import json,sys,time,os,hashlib
from eng import *
import judge as J
from judge2 import pchanged
from rules21 import *
TH=0.20; TF=0.45; CP=0.75; SCHED=[0.8]*6+[1.0]*6+[0.6]*2
D=dict(json.load(open('inputs.json'))); D.update(json.load(open('fresh.json')))
name=sys.argv[1]; keys=sys.argv[2].split(','); terms=json.load(open('terms.json'))
fn='v21-%s.json'%name; R=json.load(open(fn)) if os.path.exists(fn) else {}
st=lambda t:t.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')
def seed(k,i,t): return int(hashlib.sha256(('v21|%s|%d|%d'%(k,i,t)).encode()).hexdigest()[:7],16)
def score(src,y,bef):
    a=pchanged(src,y,bef)[0]
    return max(a,pchanged(y,src,bef)[0]) if a<=TF else a
for k in keys:
    S=[(st(s),p) for s,p in sents(D[k])]; r=R.setdefault(k,dict(sentences=[]))
    for i in range(len(r['sentences']),len(S)):
        acc=[x['out'] for x in r['sentences']]; src=S[i][0]; bef=' '.join(s for s,_ in S[max(0,i-2):i]); tries=[]; seen=set(); t0=time.time(); got=None; how='first'
        long_=len(toks(src))>=8
        for t,T in enumerate(SCHED):
            y,stop=gen(S,acc,i,T,seed(k,i,t))
            if y in seen: tries.append(dict(T=T,out=y,why='repeat')); continue
            seen.add(y); c=rules(src,y,bef,terms.get(k,[]))
            if stop!='word': c.append('did not stop')
            if c: tries.append(dict(T=T,out=y,why='rules',rules=c)); continue
            cp=round(copied(src,y),2)
            if long_ and cp>CP: tries.append(dict(T=T,out=y,why='copy',copy=cp)); continue
            p=score(src,y,bef); tries.append(dict(T=T,out=y,why='judge',copy=cp,p=p))
            if p<=TH: got=y; break
        if got is None:
            js=sorted([x for x in tries if x['why']=='judge'],key=lambda x:x['p'])
            if js and js[0]['p']<=TF: got=js[0]['out']; how='best %.2f'%js[0]['p']
            else:
                cs=sorted([x for x in tries if x['why']=='copy'],key=lambda x:x['copy'])
                for x in cs:
                    x['p']=score(src,x['out'],bef)
                    if x['p']<=TH: got=x['out']; how='copy %.2f'%x['copy']; break
            if got is None: got=src; how='STUCK'
        r['sentences'].append(dict(src=src,out=got,how=how,tries=tries,secs=round(time.time()-t0)))
        json.dump(R,open(fn+'.tmp','w'),ensure_ascii=False,indent=1); os.replace(fn+'.tmp',fn)
        print(k,'%d/%d'%(i+1,len(S)),'tries',len(tries),how,round(time.time()-t0),flush=True)
    r['text']=join([(x['out'],S[n][1]) for n,x in enumerate(r['sentences'])]); r['sha256']=hashlib.sha256(r['text'].encode()).hexdigest()
    json.dump(R,open(fn,'w'),ensure_ascii=False,indent=1)
print('DONE',flush=True)
