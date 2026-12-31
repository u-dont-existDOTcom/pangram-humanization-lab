import json,re,glob,os,statistics as st
from pt280 import marks
J=lambda f:json.load(open(f))
def sents(t):
    O=[]
    for m in re.finditer(r'[^\n]+',t):
        for s in re.finditer(r'.+?(?:[.!?…]["”’)]*(?=\s)|$)',m[0]):
            if len(s[0].split())>1:O.append((m.start()+s.start(),m.start()+s.end(),s[0].strip()))
    return O
W=lambda s:[re.sub(r"[^a-z']",'',x.lower().replace('’',"'")) for x in s.split()]
def f(S):
    X=[W(s[2]) for s in S]; n=max(1,len(X)-1)
    a1=sum(X[i][0]==X[i-1][0] for i in range(1,len(X)))/n
    a2=sum(X[i][:2]==X[i-1][:2] for i in range(1,len(X)))/n
    L=[len(x) for x in X]; 
    return dict(same1=a1,same2=a2,slen=st.mean(L),sd=st.pstdev(L)/st.mean(L))
R={}
for wf in glob.glob('win2*.json')+glob.glob('win1[5-9]*.json'):
    n=re.sub(r'\D','',wf); cf='checks%s.json'%n
    if not os.path.exists(cf): continue
    try: C=J(cf);Wn=J(wf)
    except Exception: continue
    for k,v in C.items():
        d=k.split('|')[-1]; w=Wn.get(d) or Wn.get(k)
        if not isinstance(w,str) or not isinstance(v,dict): continue
        try: M=marks(v['text'],w)
        except Exception: continue
        S=sents(v['text']); 
        if len(S)<12: continue
        hum=sum(y-x for x,y,l in M if l=='H')/max(1,sum(y-x for x,y,l in M)); R[(n,d)]=(hum*100,f(S),v['text'],M,S)
print(len(R),'texts')
G={'100':[r for r in R.values() if r[0]>99.5],'50-99':[r for r in R.values() if 50<=r[0]<=99.5],'10-50':[r for r in R.values() if 10<=r[0]<50],'0-10':[r for r in R.values() if r[0]<10]}
for g,L in G.items():
    if L: print(g,len(L),{q:round(st.mean(r[1][q] for r in L),3) for q in L[0][1]})
# within mixed texts: sentence pairs in H and in A
c={'H':[0,0,0,0],'A':[0,0,0,0]}
for hum,_,t,M,S in R.values():
    if not 10<hum<90: continue
    lab=lambda s:next((l for x,y,l in M if x<=(s[0]+s[1])/2<y),None)
    for i in range(1,len(S)):
        a,b=lab(S[i-1]),lab(S[i])
        if a and a==b:
            x,y=W(S[i-1][2]),W(S[i][2]); c[a][0]+=1; c[a][1]+=x[0]==y[0]; c[a][2]+=x[:2]==y[:2]; c[a][3]+=len(y)
print('inside mixed texts',{k:(v[0],round(v[1]/max(1,v[0]),3),round(v[2]/max(1,v[0]),3),round(v[3]/max(1,v[0]),1)) for k,v in c.items()})
for d in 'N02 N08 N13 N14 N19 N22 N25 N27 N33 N39 N44 N50'.split():
    print(d,[(n,round(r[0]),round(r[1]['same1'],2),round(r[1]['same2'],2),round(r[1]['slen'],1)) for (n,e),r in sorted(R.items()) if e==d and n in('260','261','281','282')])
