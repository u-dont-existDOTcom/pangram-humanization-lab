# does a detector see what Pangram sees on the 61 passages?   python3 gsees.py g1 [g2]
import json,sys
P='/mnt/hdd/home/joel/claude-train/run3b/out/many/'; R=json.load(open('/tmp/read2.json'))
def human(x):
    w=[p.rsplit(', ',1) for p in x[3].split('; ') if p]; n=sum(int(b) for _,b in w) or 1; return sum(int(b) for a,b in w if a.startswith('Human'))/n
auc=lambda p,n: sum((a>b)+.5*(a==b) for a in p for b in n)/max(1,len(p)*len(n))
for d in sys.argv[1:]:
    al=[]; out=[]
    for v in ('m20','m47'):
        Z=json.load(open(P+'pass-%s-%s.json'%(v,d))); X=[(Z[q.split('|')[1]],human(x)>.5) for q,x in R.items() if q.startswith(v+'|')]; al+=X; out.append('%s whole %.2f lowest %.2f, mean score %.2f'%(v,auc([s[0] for s,y in X if y],[s[0] for s,y in X if not y]),auc([s[1] for s,y in X if y],[s[1] for s,y in X if not y]),sum(s[0] for s in Z.values())/len(Z)))
    print(d,out,'both %.2f'%auc([s[0] for s,y in al if y],[s[0] for s,y in al if not y]))
    try: T=json.load(open(P+'tools-%s.json'%d)); print('   ',{t:[round(T[k][0],1) for k in sorted(T) if k.startswith(t)] for t in ('writehuman','emulate','input')})
    except Exception as e: print(e)
