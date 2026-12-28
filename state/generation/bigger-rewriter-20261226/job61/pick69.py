# one finished try at random for every prompt.   python3 pick69.py RUN GEN OUT.json SEED
import json,random,hashlib,re,sys,collections
run,gen,out,seed=sys.argv[1:5]; O=json.load(open('/mnt/hdd/home/joel/claude-train/%s/out/texts/%s.json'%(run,gen))); g=random.Random(int(seed)); N={}; w=lambda t:len(t.split()); L=collections.defaultdict(list)
def twice(t): L=[x.strip().lower() for x in re.split(r'(?<=[.!?])\s+',t) if len(x.split())>7]; return len(L)!=len(set(L))
for k,v in O.items():
    I=[i for i,x in enumerate(v) if x['ended'] and not twice(x['t'])] or [i for i,x in enumerate(v) if x['ended']]; i=g.choice(I); t=v[i]['t']; N['%s:random:%s#%d'%(gen,k,i)]=dict(text=t,sha256=hashlib.sha256(t.encode()).hexdigest()); L[k.split('|')[0]].append(w(t))
json.dump(N,open(out,'w'),ensure_ascii=False,indent=0); [print(a,len(x),sum(x)/len(x),sum(x)) for a,x in L.items()]
