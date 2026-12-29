# first writings: the length asked for is the only thing that chooses.   python3 near94.py RUN GEN PROMPTS OUT.json SEED
import json,re,random,sys
run,gen,pr,out,seed=sys.argv[1:6]; O=json.load(open('/mnt/hdd/home/joel/claude-train/%s/out/texts/%s.json'%(run,gen))); Q=json.load(open(pr)); g=random.Random(int(seed)); w=lambda t:len(t.split()); R={}; a=b=0
def twice(t): L=[x.strip().lower() for x in re.split(r'(?<=[.!?])\s+',t) if len(x.split())>7]; return len(L)!=len(set(L))
for k,v in O.items():
    n=int(re.search(r'words: about (\d+)',Q[k])[1]); L=[i for i,x in enumerate(v) if x['ended'] and not twice(x['t'])] or list(range(len(v))); near=[i for i in L if .85*n<w(v[i]['t'])<1.2*n] or [min(L,key=lambda i:abs(w(v[i]['t'])-n))]; i=g.choice(near); t=v[i]['t'].strip(); z=t.split('\n')
    if w(z[0])<9 and not z[0].rstrip().endswith('.') and len(z)>2: t='\n'.join(z[1:]).strip()
    R[k]=[dict(i=i,raw=t)]; a+=n; b+=w(t)
json.dump(R,open(out,'w'),ensure_ascii=False); print(len(R),'asked',a,'written',b)
