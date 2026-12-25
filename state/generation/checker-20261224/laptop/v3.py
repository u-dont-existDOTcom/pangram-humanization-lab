import json,sys,time,os,hashlib,re
from eng import *
import judge as J
from judge2 import pchanged
from rules21 import *
VETO=0.70; CP=0.75; BATCH=[[0.8]*4+[1.0]*4,[0.8]*3+[1.0]*3+[0.6]*2]
SYS="""You are a strict fact checker. You get an ORIGINAL sentence and several numbered REWRITES of it. Wording, order, tone and contractions may differ freely; the meaning may not. For each rewrite write one short line: its number, then what a careful reader would now believe differently (who, how much, how sure, why, when, what is lost or added), or "same". Small words count: "most" is not "every", and "may" is not "will". Then write a last line "BEST: n" with the number of the rewrite that keeps the meaning most exactly, or "BEST: 0" if every one of them changes something that matters."""
D=json.load(open('v3in.json')); terms=json.load(open('terms.json'))
name=sys.argv[1]; keys=sys.argv[2].split(',')
fn='v3-%s.json'%name; R=json.load(open(fn)) if os.path.exists(fn) else {}
st=lambda t:t.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')
def seed(k,i,t): return int(hashlib.sha256(('v3|%s|%d|%d'%(k,i,t)).encode()).hexdigest()[:7],16)
def pick(src,c,bef):
    u=('Text just before it: %s\n\n'%bef if bef else '')+'ORIGINAL: %s\n\nREWRITES:\n%s'%(src,'\n'.join('%d. %s'%(n+1,x) for n,x in enumerate(c)))
    p="<|im_start|>system\n%s<|im_end|>\n<|im_start|>user\n%s<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"%(SYS,u)
    y=post(J.JUD+'/completion',dict(prompt=p,n_predict=450,temperature=0,stop=['<|im_end|>'],cache_prompt=True,seed=1))['content']
    m=re.search(r'BEST:\s*(\d+)',y); b=int(m.group(1)) if m else 0
    return (b if b<=len(c) else 0),y
def p2(src,y,bef): return max(pchanged(src,y,bef)[0],pchanged(y,src,bef)[0])
for k in keys:
    S=[(st(s),p) for s,p in sents(D[k])]; r=R.setdefault(k,dict(sentences=[]))
    for i in range(len(r['sentences']),len(S)):
        acc=[x['out'] for x in r['sentences']]; src=S[i][0]; bef=' '.join(s for s,_ in S[max(0,i-2):i]); tries=[]; seen=set(); t0=time.time(); got=None; how=''; says=[]; t=0
        big=len(toks(src))>=8
        for bn,B in enumerate(BATCH):
            c=[]
            for T in B:
                y,stop=gen(S,acc,i,T,seed(k,i,t)); t+=1
                if y in seen: tries.append(dict(T=T,out=y,why='repeat')); continue
                seen.add(y); q=rules(src,y,bef,terms.get(k,[]))
                if stop!='word': q.append('did not stop')
                if q: tries.append(dict(T=T,out=y,why='rules',rules=q)); continue
                cp=round(copied(src,y),2)
                if big and cp>CP: tries.append(dict(T=T,out=y,why='copy',copy=cp)); continue
                tries.append(dict(T=T,out=y,why='offered',copy=cp)); c.append(y)
            while c:
                b,said=pick(src,c,bef); says.append(said)
                if not b: break
                p=p2(src,c[b-1],bef)
                if p<=VETO: got=c[b-1]; how='batch %d p %.2f'%(bn+1,p); break
                c.pop(b-1)
            if got: break
        if got is None:
            c=[x['out'] for x in sorted([x for x in tries if x['why']=='copy'],key=lambda x:x['copy'])][:8]
            if c:
                b,said=pick(src,c,bef); says.append(said)
                if b: got=c[b-1]; how='near-copy'
            if got is None:
                c=[x for x in tries if x['why'] in ('offered','copy')]
                for x in c: x['p']=p2(src,x['out'],bef)
                c.sort(key=lambda x:x['p'])
                if c and c[0]['p']<=0.45: got=c[0]['out']; how='lowest %.2f'%c[0]['p']
                else: got=src; how='STUCK'
        r['sentences'].append(dict(src=src,out=got,how=how,tries=tries,says=says,secs=round(time.time()-t0)))
        json.dump(R,open(fn+'.tmp','w'),ensure_ascii=False,indent=1); os.replace(fn+'.tmp',fn)
        print(k,'%d/%d'%(i+1,len(S)),'tries',len(tries),how,round(time.time()-t0),flush=True)
    r['text']=join([(x['out'],S[n][1]) for n,x in enumerate(r['sentences'])]); r['sha256']=hashlib.sha256(r['text'].encode()).hexdigest()
    json.dump(R,open(fn,'w'),ensure_ascii=False,indent=1)
print('DONE',flush=True)
