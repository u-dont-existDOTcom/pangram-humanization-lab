import json,re,collections,hashlib,sys
H='/mnt/hdd/home/joel/claude-train/run11/out/texts/'; J=lambda f:json.load(open(f)); O=J(H+'shapes11.json'); A=J(H+'w8-shapes11.json'); D=J(H+'da-shapes11.json'); N=J(H+'w8n-kept11.json'); S=J('t-n14b.json'); w=lambda t:max(1,len(t.split())); C=collections.defaultdict(list); clip=lambda x,a,b:max(a,min(b,x))
for k,v in N.items():
    if not k.startswith('shapes|'): continue
    a,i=k[7:].split('#')[0].rsplit('~',1); r=a.split('|',1)[1]; q='%s#%s'%(a,i); t=O[a][int(i)]['t']; x,y,z=A[q][0],D[q][0],v[0]; n=w(t)/w(S['ms|'+r])
    if .7<=n<=1.9: C[r].append((clip(x,-4,2)+clip(y,-4,3)+.5*clip(z,-4,4)-2*max(0,n-1.4),q,x,y,z,n,t))
P={}
for r in sorted(C):
    C[r].sort(reverse=True)
    skip=('B036','N1','N4','cb2d','d2d8','1893')
    for z in ([] if any(q in r for q in skip) else C[r][1:2]) if len(sys.argv)>2 else C[r][:1]: P['shape|'+z[1]]=dict(text=z[6],sha256=hashlib.sha256(z[6].encode()).hexdigest())
    print('%-26s'%r,' | '.join('%s w8 %.1f da %.1f notes %.1f x%.2f'%(z[1].split('|')[0]+'#'+z[1].split('#')[1],z[2],z[3],z[4],z[5]) for z in C[r][:3]))
print(len(P),sum(w(v['text']) for v in P.values())); json.dump(P,open(sys.argv[1],'w'),ensure_ascii=False,indent=0)
