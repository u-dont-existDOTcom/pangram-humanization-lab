import json,subprocess as sp,sys
v,out=sys.argv[1:3]; K=sys.argv[3:] or ['N1','N2','N3','N4','B014','B031','B042','B003']
T='/mnt/hdd/home/joel/claude-train/run2/out/texts/'; z=json.load(open(T+v+'-scores0.json')); F=json.load(open(T+v+'-facts.json'))
e=lambda q: sum(len(F[q].get(k) or []) for k in ('missing','added','changed')) if F.get(q) else 12
b=lambda q: len(F[q].get('broken') or []) if F.get(q) else 3
P=[max(('%s#%d'%(k,i) for i in range(3)),key=lambda q:min(z[q][0],3.2)-.1*e(q)-.1*b(q)) for k in K]; print([(q,z[q],e(q),b(q)) for q in P])
print(sp.run(['python3','tolist.py',out,T+v+'.json',T+v+'-scores0.json',v]+P,capture_output=True,text=True).stdout[-160:])
d=json.load(open(T+v+'.json')); 
for q in P[:1]+P[3:4]: k,i=q.split('#'); print('###',q); print(d[k][int(i)]['t'][:1300])
