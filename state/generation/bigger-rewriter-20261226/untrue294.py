# PLAN-IN-ONE-GO.md E: tries of prompt K with many faults, for the two texts whose truest tries fail
import json,random,re,hashlib
R=json.load(open('facts290.json')); X=json.load(open('/mnt/hdd/home/joel/claude-train/run290/out/texts/gen290.json')); w=lambda t:len(t.split()); r=random.Random(294); O={}
ask=dict(N19=750,N25=650)
for d in ('N19','N25'):
    L=[]
    for k,v in R.items():
        if k.startswith('K|%s#'%d) and v:
            i=int(k.split('#')[1]); t=re.sub(r'\n{3,}','\n\n',X['K|'+d][i]['t']).strip()
            if .8<=w(t)/ask[d]<=1.2: L.append((sum(len(v[z]) for z in ('new','changed','missing')),i,t))
    L.sort(); top=L[-max(4,len(L)//3):]; P=r.sample(top,2); print(d,len(L),'tries of fitting length; faults',[x[0] for x in L]); 
    for n,(f,i,t) in enumerate(P): O['u%d|%s'%(n,d)]=dict(text=t,sha256=hashlib.sha256(t.encode()).hexdigest()); print('  taken: try',i,'faults',f,[len(R['K|%s#%d'%(d,i)][z]) for z in ('new','changed','missing')],'words',w(t))
json.dump(O,open('checks294.json','w'),ensure_ascii=False,indent=0); print(sum(-(-w(v['text'])//100) for v in O.values()),'credits')
