import json,os,hashlib
from eng import *
from rules21 import *
CP=0.75
I=json.load(open('v5in.json')); terms=json.load(open('terms.json')); D=json.load(open('v3in.json'))
fn='v5-h.json'; R=json.load(open(fn)) if os.path.exists(fn) else {}
st=lambda t:t.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')
def seed(k,i,t): return int(hashlib.sha256(('v5|%s|%d|%d'%(k,i,t)).encode()).hexdigest()[:7],16)
for sid in I['need']:
    k,n=sid.split('-'); i=int(n)-1; X=I['texts'][k]; S=[(st(s),p) for s,p in sents(D[k])]
    assert len(S)==len(X) and all(' '.join(a[0].split())==' '.join(b['src'].split()) for a,b in zip(S,X)),sid
    acc=[x['v4'] for x in X[:i]]; src=S[i][0]; bef=' '.join(s for s,_ in S[max(0,i-2):i]); r=R.setdefault(sid,[]); seen={x['out'] for x in r}
    for t in range(len(r),32):
        T=0.8 if t%2==0 else 1.0; y,stop=gen(S,acc,i,T,seed(k,i,t)); x=dict(T=T,out=y)
        if y in seen: x['why']='repeat'
        else:
            seen.add(y); q=rules(src,y,bef,terms.get(k,[]))
            if stop!='word': q.append('did not stop')
            cp=round(copied(src,y),2)
            if q: x.update(why='rules',rules=q)
            elif len(toks(src))>=8 and cp>CP: x.update(why='copy',copy=cp)
            else: x.update(why='offered',copy=cp)
        r.append(x); json.dump(R,open(fn+'.tmp','w'),ensure_ascii=False,indent=1); os.replace(fn+'.tmp',fn)
    print(sid,sum(x['why']=='offered' for x in r),'offered of',len(r),flush=True)
print('DONE',flush=True)
