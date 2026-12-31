# free: texts n24 wrote in one go (30 Dec) against its walked and edited versions of the same inputs, and all read versions against their readings
import json,re,statistics as st,os,glob
from pt280 import marks
J=lambda f:json.load(open(f)); F=J('fresh60.json')
STOP=set("the a an and or of to in on for with as at by from that this it its is are was were be been being have has had not but if so than then their they them he she his her i my we our you your who which what when how can could would should will may might do does did more most some any all one also about into out up there these those such just only other".split())
tok=lambda t:[x for x in re.findall(r"[a-z']+",t.lower().replace('’',"'"))]
def grams(t,n): W=tok(t); return [tuple(W[i:i+n]) for i in range(len(W)-n+1)]
def feats(d,t):
    D=F[d]['text']; W=tok(t); C=[x for x in W if x not in STOP and len(x)>3]; DC=set(x for x in tok(D) if x not in STOP and len(x)>3)
    g=grams(t,3); dg=set(grams(D,3)); P=[len(p.split()) for p in re.split(r'\n\s*\n|\n',t) if p.strip()]
    S=[len(s.split()) for p in re.split(r'\n+',t) for s in re.split(r'(?<=[.!?])["”’)]*\s+',p) if len(s.split())>1]
    return dict(words=len(t.split())/len(D.split()), from_draft=sum(x in DC for x in C)/len(C), tri=sum(x in dg for x in g)/len(g), ttr=len(set(C))/len(C)**.5/ (1 if 1 else 1), para=st.mean(P), parasd=st.pstdev(P)/st.mean(P), sent=st.mean(S), sentsd=st.pstdev(S)/st.mean(S), short=sum(x<8 for x in S)/len(S), long=sum(x>30 for x in S)/len(S))
n24={'N15':47,'N16':100,'N24':100,'N32':100,'N38':75,'N40':100,'N47':100,'N49':100}; fa={'N16':100,'N24':100,'N32':100,'N40':45,'N47':100}
R=[]
C=J('checks200.json'); R+=[('whole',k.split('|')[1],n24[k.split('|')[1]],v['text']) for k,v in C.items() if k.startswith('n24|')]
C=J('checks202.json'); R+=[('whole',k.split('|')[1],fa[k.split('|')[1]],v['text']) for k,v in C.items()]
for wf in sorted(glob.glob('win2[0-9][0-9].json')):
    n=wf[3:6]; cf='checks%s.json'%n
    if not os.path.exists(cf): continue
    C=J(cf); W=J(wf)
    for k,v in C.items():
        d=k.split('|')[-1].split('#')[0]; w=W.get(d) or W.get(k)
        if d not in F or not isinstance(w,str): continue
        M=marks(v['text'],w); h=100*sum(y-x for x,y,l in M if l=='H')/max(1,sum(y-x for x,y,l in M)); R.append(('walk '+n,d,h,v['text']))
print(len(R)); H='N15 N16 N24 N38 N40 N47 N49'.split()
def line(n,L): 
    X=[feats(r[1],r[3]) for r in L]; print('%-34s %3d  mean %3.0f | '%(n,len(L),st.mean(r[2] for r in L))+' '.join('%s %.2f'%(z,st.mean(x[z] for x in X)) for z in X[0]))
line('whole, the hard seven',[r for r in R if r[0]=='whole' and r[1] in H]); line('walk first read (210-212), same',[r for r in R if r[0] in('walk 211','walk 212') and r[1] in H])
line('walk 281',[r for r in R if r[0]=='walk 281']); line('walk 261',[r for r in R if r[0]=='walk 261'])
W=[r for r in R if r[0]!='whole']
line('walked, 100',[r for r in W if r[2]>99.5]); line('walked, 50-99',[r for r in W if 50<=r[2]<=99.5]); line('walked, under 50',[r for r in W if r[2]<50])
# inside the same input: best against worst version
import collections; G=collections.defaultdict(list); [G[r[1]].append(r) for r in R]; D=collections.defaultdict(list)
for d,L in G.items():
    a=[r for r in L if r[2]>=90]; b=[r for r in L if r[2]<50]
    if a and b:
        A=[feats(d,r[3]) for r in a]; B=[feats(d,r[3]) for r in b]
        for z in A[0]: D[z].append(st.mean(x[z] for x in A)-st.mean(x[z] for x in B))
print('same input, versions of 90 or more minus versions under 50:',len(D['tri']),'inputs'); [print('  %-10s mean %+.3f  higher in %d of %d'%(z,st.mean(v),sum(x>0 for x in v),len(v))) for z,v in D.items()]
