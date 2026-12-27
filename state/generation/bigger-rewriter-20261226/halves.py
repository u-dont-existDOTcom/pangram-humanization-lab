# how much of each half still stands word for word in the edited draft, beside Pangram's reading of that half (checks31.json, the 14B's texts)
import json,re,difflib
H={'B003-first':100,'B003-second':100,'B014-first':0,'B014-second':0,'B018-first':100,'B018-second':75,'B019-first':84,'B019-second':0,'B020-first':0,'B020-second':0,'B027-first':100,'B027-second':0,'B036-first':0,'B036-second':28,'B041-first':0,'B041-second':0,'B042-first':0,'B042-second':0,'B045-first':0,'N1-first':100,'N1-second':100,'N3-first':0,'N3-second':0,'N4-first':0,'N4-second':100}
S=json.load(open('t-ed.json')); C=json.load(open('checks31.json'))
w=lambda s:re.findall(r"[a-z0-9']+",s.lower())
def runs(a,b,n):  # share of a's words inside runs of n or more words that b has too
    G={tuple(b[i:i+n]) for i in range(len(b)-n+1)}; m=[0]*len(a)
    for i in range(len(a)-n+1):
        if tuple(a[i:i+n]) in G: m[i:i+n]=[1]*n
    return sum(m)/len(a)
if __name__=='__main__':
    R=[]
    for k,h in H.items():
        a=w(C[k]['text']); b=w(S['eddraft|'+k.split('-')[0]]); R.append((h,k,len(a),runs(a,b,3),runs(a,b,4),runs(a,b,6),len(set(a)-set(b))/len(set(a))))
    for r in sorted(R,reverse=True): print('%3d%% %-12s %3dw  runs3 %.2f runs4 %.2f runs6 %.2f new words %.2f'%r)
    import statistics as st
    for i,n in ((3,'runs3'),(4,'runs4'),(5,'runs6'),(6,'new')):
        A=[r[i] for r in R if r[0]>=75]; B=[r[i] for r in R if r[0]<75]
        print(n,'Human %.2f'%st.mean(A),'AI %.2f'%st.mean(B),'auc %.2f'%(sum((x<y)+.5*(x==y) for x in A for y in B)/len(A)/len(B)))
