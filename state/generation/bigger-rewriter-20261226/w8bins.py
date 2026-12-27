import json,sys,re,statistics as st,collections
T=sys.argv[1]; F='../repo/state/generation/bigger-rewriter-20261226/'; J=lambda f:json.load(open(f)); L=J(F+'labels.json'); G=J(F+'flags.json')['readings']; S={k:v[0] for k,v in J(T+'/w8-lab.json').items()}; R={k:v[0] for k,v in J(T+'/w8-tries.json').items()}
X=[(S[k],float(v['share']),'passages' if v['group'].startswith('pass') else 'whole drafts') for k,v in L.items()]
for k,v in G.items():
    p=k.split('|',1); s=S.get(k,R.get(p[1])); 
    if s is None: continue
    X.append((s,v[0],'writer, model' if p[0] in('c39','c40','c41') and 'person' not in k else 'writer, person' if p[0] in('c39','c40','c41') else 'rewriter, person mixes' if 'person' in k else 'rewriter, model'))
B=[-9,-4,-3.5,-3,-2.5,-1.5,0,9]
for g in sorted({x[2] for x in X}):
    print(g); 
    for a,b in zip(B,B[1:]):
        q=[h for s,h,z in X if z==g and a<=s<b]
        if q: print('   %5.1f to %4.1f  n %3d  mean Human %3.0f  fully Human %d'%(a,b,len(q),st.mean(q),sum(h>=99.5 for h in q)))
import os
if os.path.exists(T+'/w8-big.json'):
    Q=J(T+'/w8-big.json'); C=collections.defaultdict(list)
    for k,v in Q.items(): C[k.split('#')[0]].append(v[0])
    for k,v in sorted(C.items()): v.sort(reverse=True); print(k[:28],' '.join('%.1f'%x for x in v[:6]),'| over -2.5:',sum(x>-2.5 for x in v))
