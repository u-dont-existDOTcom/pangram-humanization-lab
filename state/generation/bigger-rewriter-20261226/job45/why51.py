# what do the sections that read as AI have in common?   python3 why51.py
import json, re, statistics as st, math
K=json.load(open('mix45.json')); O=json.load(open('/mnt/hdd/home/joel/claude-train/run45/out/texts/gen45.json')); w=lambda t:len(t.split()); X=[]
def body(q,n,i):
    t=O['%s|%d'%(q,n)][i]['t'].strip(); L=t.split('\n')
    if w(L[0])<9 and not L[0].rstrip().endswith('.'): t='\n'.join(L[1:]).strip()
    return (K[q]['sections'][n-1]['heading']+'\n\n' if n>1 else '')+t
seen=set()
for cf,iv in (('checks100.json','iv100.txt'),('checks101.json','iv101.txt')):
    C=json.load(open(cf)); IV={l.split(' ')[0]:[tuple(map(int,z.split('-'))) for z in l.split(' ')[1:]] for l in open(iv).read().strip().split('\n')}
    for k,x in C.items():
        key=k.split(':')[-1]; q,tr=key.split('#')
        if q[:2] not in ('e2','l2'): continue
        pos=0
        for n,i in enumerate(map(int,tr),1):
            b=body(q,n,i); a=x['text'].index(b,pos); pos=a+len(b)
            if (q,n,i) in seen: continue
            seen.add((q,n,i)); bad=sum(max(0,min(pos,e)-max(a,s)) for s,e in IV.get(key,[]))/len(b); s=K[q]['sections'][n-1]; src=[K[q]['src'][z-1][0] for z in s['notes']]; N=[K[q]['notes'][z-1] for z in s['notes']]; S=[len(z.split()) for z in re.split(r'(?<=[.!?])\s+',b) if z.split()]; par=[w(p) for p in b.split('\n\n') if w(p)>8]
            X.append(dict(q=q,n=n,i=i,bad=bad,words=w(b),wpn=w(b)/len(N),notes=len(N),persons=sum(z!='D' for z in src)/len(src),E=sum(z=='E' for z in src)/len(src),figs=sum(bool(re.search(r'\d',z)) for z in N)/len(N),first=n==1,sl=st.mean(S),sd=st.pstdev(S),short=sum(z<8 for z in S)/len(S),par=st.mean(par or [0]),comma=b.count(',')/w(b)*100,I=len(re.findall(r"\b(I|I'm|I’m|we|We|my|our)\b",b))/w(b)*100,you=len(re.findall(r"\b[Yy]ou",b))/w(b)*100,imp=0,lst=len(re.findall(r'\n[-•*\d]',b)),long=q[:2]=='l2'))
G=[x for x in X if x['bad']<.25]; B=[x for x in X if x['bad']>.5]; print(len(X),'sections read, human',len(G),'AI',len(B),'between',len(X)-len(G)-len(B))
for f in ('words','wpn','notes','persons','E','figs','first','sl','sd','short','par','comma','I','you','lst','long'):
    a=[float(x[f]) for x in G]; b=[float(x[f]) for x in B]; s=math.sqrt(st.pvariance(a)/len(a)+st.pvariance(b)/len(b)) or 1; print('%-8s human %.2f AI %.2f  z %.1f'%(f,st.mean(a),st.mean(b),(st.mean(a)-st.mean(b))/s))
import collections; T=collections.defaultdict(list); [T[x['q'],x['n']].append('%d:%d'%(x['i'],100*x['bad'])) for x in X]
for (q,n),v in T.items():
    if len(v)>1: print(q,n,K[q]['sections'][n-1]['heading'],v)
