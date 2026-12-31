# free: does wording taken over from the AI draft go with the parts marked AI, inside the same text? and at which step does it come in?
import json,re,statistics as st,random,collections
exec(open('whole_vs_walk.py').read().split("print(len(R))")[0])
def sents(t): return [(m.start()+s.start(),m.start()+s.end(),s[0]) for m in re.finditer(r'[^\n]+',t) for s in re.finditer(r'.+?(?:[.!?…]["”’)]*(?=\s)|$)',m[0]) if len(s[0].split())>3]
def share(s,dg,n): g=grams(s,n); return (sum(x in dg for x in g),len(g))
seen=set(); rows={2:[],3:[],4:[]}; c=[]
for a,d,h,t in R:
    if a=='whole' or not 10<h<90: continue
    n=a[5:]; W=J('win%s.json'%n); C=J('checks%s.json'%n); k=next(k for k,v in C.items() if v['text']==t); w=W.get(d) or W.get(k); M=marks(t,w)
    lab=lambda s:next((l for x,y,l in M if x<=(s[0]+s[1])/2<y),None); S=[(lab(s),s[2]) for s in sents(t)]
    for z in rows:
        dg=set(grams(F[d]['text'],z)); o={}
        for L in 'HA':
            q=[share(s,dg,z) for l,s in S if l==L]; o[L]=sum(x for x,_ in q)/max(1,sum(y for _,y in q)) if sum(y for _,y in q)>60 else None
        if None not in o.values(): rows[z].append((d,o['H'],o['A']))
for z,L in rows.items():
    B=collections.defaultdict(list); [B[d].append(a-h) for d,h,a in L]
    print('%d words in a row from the draft: human parts %.3f, AI parts %.3f, AI higher in %d of %d texts; by input %d of %d'%(z,st.mean(x[1] for x in L),st.mean(x[2] for x in L),sum(x[2]>x[1] for x in L),len(L),sum(st.mean(v)>0 for v in B.values()),len(B)))
print('by step (three in a row), run 280'); S=J('state280.json'); A=J('plain280.json'); B=J('plain281.json'); Z=J('best280.json')
for d in S:
    dg=set(grams(F[d]['text'],3)); nt=set(grams(' . '.join(map(str,S[d]['notes'])),3)); f=lambda t:'%.3f'%(sum(x in dg for x in grams(t,3))/len(grams(t,3)))
    print(d,'writer',f(S[d]['text']),'editor',f(A[d]),'facts',f(B[d]),'best',f(Z[d]['text']),round(Z[d]['pct']),'| notes themselves %.3f'%(sum(x in dg for x in nt)/len(nt)))
