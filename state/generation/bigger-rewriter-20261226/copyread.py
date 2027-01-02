# free: does the wording taken from the notes (or shared with GPT's edited text) go with the reading? all versions of parts 3 to 6
import json,re,statistics as st
J=lambda f:json.load(open(f)); w=lambda t:len(t.split())
g=lambda t,n:[tuple(x[i:i+n]) for x in [re.findall(r"[a-z']+",t.lower().replace('’',"'"))] for i in range(len(x)-n+1)]
def sh(t,s,n=3): G=g(t,n); q=set(g(s,n)); return sum(x in q for x in G)/max(1,len(G))
O=J('plain297.json'); E={'N25a':O['ta5|N25'],'N25g':O['tg3|N25'],'N50g':O['tg3|N50'],'N50a':O['ta4|N50'],'N19g':O['tg0|N19'],'N13j':J('gc.json')['joel']}
R={'s':dict(N25a=100,N25g=63,N50g=100,N50a=87,N19g=100,N13j=82),'n23':dict(N25a=100,N25g=100,N50g=51,N50a=100,N19g=100,N13j=100),'half':dict(N25a=100,N25g=71,N50g=51,N50a=89,N19g=100,N13j=100),'one':dict(N25a=100,N50g=0,N50a=49,N19g=100,N13j=100),
'w200':dict(N25a=100,N25g=0,N50g=27,N50a=0,N19g=100,N13j=68),'w90':dict(N25a=100,N25g=0,N50g=0,N50a=15,N19g=100,N13j=0),
'some1':dict(N25a=91,N25g=0,N50g=0,N50a=0,N19g=100,N13j=100),'some2':dict(N25a=100,N25g=0,N50g=0,N50a=46,N19g=94,N13j=100),'none1':dict(N25a=100,N25g=77,N50g=0,N50a=29,N19g=100,N13j=47),'none2':dict(N25a=100,N25g=71,N50g=27,N50a=0,N19g=100,N13j=100)}
F={'s':('checks301.json','notes301.json'),'n23':('checks303.json','notes301.json'),'half':('checks304.json','notes301.json'),'one':('checks310.json','notes310.json'),'w200':('checks311.json','notes310.json'),'w90':('checks311.json','notes310.json'),**{a:('checks312.json','notes312.json') for a in ('some1','some2','none1','none2')}}
X=[]
for a in R:
    C=J(F[a][0]); N=J(F[a][1])
    for k,r in R[a].items():
        t=C[a+'|'+k]['text']; n=' . '.join(s if isinstance(s,str) else s[1] for s in N[k]['notes']); X.append((a,k,r,sh(t,n),sh(t,n,1),sh(t,E[k]),w(t)))
def tab(L,i,name):
    L=sorted(L,key=lambda x:x[i]); m=len(L)//3
    print(name,*(' | %.3f to %.3f: mean %.0f, %d of %d at 90+'%(P[0][i],P[-1][i],st.mean(x[2] for x in P),sum(x[2]>=90 for x in P),len(P)) for P in (L[:m],L[m:2*m],L[2*m:])))
print(len(X)); tab(X,3,'three words in a row from the notes'); tab(X,4,'single words from the notes'); tab(X,5,'three in a row shared with the edited text')
# within each text, so that the subject can't do it
for i,nm in ((3,'from the notes, 3 in a row'),(4,'single words'),(5,'shared with GPT')):
    up=dn=0
    for k in E:
        L=[x for x in X if x[1]==k]
        for p in range(len(L)):
            for q in range(p):
                d=(L[p][i]-L[q][i])*(L[p][2]-L[q][2])
                up+=d>0; dn+=d<0
    print('within a text:',nm,'more copying, higher',up,'more copying, lower',dn)
print({k:(round(st.mean(x[2] for x in X if x[1]==k)),round(st.mean(x[3] for x in X if x[1]==k),3)) for k in E})
