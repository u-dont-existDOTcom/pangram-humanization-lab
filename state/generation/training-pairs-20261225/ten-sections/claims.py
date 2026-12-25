import json,sys,concurrent.futures as cf
sys.path.insert(0,'.'); import ai; from make_pairs import check,copied,straight
S=json.load(open('../ten/sources.json')); A={k:v['out'] for k,v in json.load(open('../ten/a.json')).items()}; P=json.load(open('../ten/published.json')); R={}
for n,V in (('published',P),('A',A)):
    ks=sorted(V)
    with cf.ThreadPoolExecutor(10) as ex: C=dict(zip(ks,ex.map(lambda k:check('gpt-6-luna',S[k.split('@')[0]],V[k]),ks)))
    R[n]=C
    for t in ('1.0','0.8','0.6'):
        x={k.split('@')[0]:sum(map(len,c.values())) for k,c in C.items() if k.endswith(t) and c}; print(n,t,'sum',sum(x.values()),'texts',len(x),'none',sum(v==0 for v in x.values()),x,'copied %.2f'%(sum(copied(straight(V[k]),straight(S[k.split('@')[0]])) for k in ks if k.endswith(t))/10))
json.dump(R,open('../ten/claims.json','w'),ensure_ascii=False,indent=1); print('spent $%.3f'%ai.spent())
