# python3 length.py (in this folder), free: how much longer or shorter did Joel make a passage, and does it go with how condensed Claude's version was?
import json,re,statistics as st
A=json.load(open('pack-1-124.json'))+json.load(open('pack-125-145.json')); w=lambda t:len(t.split())
FW=set("the a an and or of to in on for with as at by from that this it its is are was were be been being have has had not but if so than then their they them he she his her i my we our you your who which what when how can could would should will may might do does did more most some any all one also about into out up there these those such just only other because while though since very really even too no don't it's that's you're can't isn't".split())
def f(t):
    W=[x.lower().replace('’',"'") for x in re.findall(r"[A-Za-z’']+",t)]; S=[s for s in re.split(r'(?<=[.!?:])\s+|\n+',t) if len(s.split())>1]
    n=len(t.split()); return dict(words=n,content=sum(x not in FW for x in W)/max(1,len(W)),marks=100*len(re.findall(r'[:;()/–—]|, and |\d',t))/n,sent=n/max(1,len(S)),link=100*len(re.findall(r"\b(because|so|but|since|then|though|which|that|if|when|like|after|before|while|even|until|instead)\b",t.lower()))/n,lines=len([l for l in t.split('\n') if l.strip()]))
R=[]
for p in A:
    b,h=(p.get('before') or '').strip(),(p.get('his') or '').strip()
    if w(b)<25 or w(h)<10 or b==h: continue
    R.append((p['n'],f(b),f(h),w(h)/w(b)))
print(len(R),'passages; length after/before: mean %.2f, middle %.2f, total %.2f'%(st.mean(r[3] for r in R),st.median(r[3] for r in R),sum(r[2]['words'] for r in R)/sum(r[1]['words'] for r in R)))
print('shorter than 0.9: %d, 0.9 to 1.1: %d, 1.1 to 1.3: %d, over 1.3: %d'%(sum(r[3]<.9 for r in R),sum(.9<=r[3]<1.1 for r in R),sum(1.1<=r[3]<1.3 for r in R),sum(r[3]>=1.3 for r in R)))
def corr(x,y): mx,my=st.mean(x),st.mean(y); return sum((a-mx)*(b-my) for a,b in zip(x,y))/(sum((a-mx)**2 for a in x)*sum((b-my)**2 for b in y))**.5
for z in ('content','marks','sent','link','words','lines'):
    L=sorted(R,key=lambda r:r[1][z]); k=len(L)//3; print('%-8s with length change %+.2f | lowest third %.2f, middle %.2f, highest %.2f (%s %.2f / %.2f / %.2f)'%(z,corr([r[1][z] for r in R],[r[3] for r in R]),*(st.median(r[3] for r in q) for q in (L[:k],L[k:-k],L[-k:])),z,*(st.mean(r[1][z] for r in q) for q in (L[:k],L[k:-k],L[-k:]))))
print('before -> after:',{z:'%.2f -> %.2f'%(st.mean(r[1][z] for r in R),st.mean(r[2][z] for r in R)) for z in R[0][1]}); print('longest:',sorted(((round(r[3],2),r[0]) for r in R),reverse=True)[:8],'shortest:',sorted((round(r[3],2),r[0]) for r in R)[:8])
