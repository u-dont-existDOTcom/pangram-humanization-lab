# the whole chain for each text: rewrite, claim check, one repair, second check.  python3 run_pairs.py OUT.jsonl N [threads]      stops at LIMIT_USD, goes on where it stopped
import concurrent.futures as cf, json, os, sys, threading, time, ai, make_pairs as m
from repair import FIX
M='gpt-6-luna'; z=lambda c:sum(map(len,c.values()))
P1=m.DIRECT.replace('Add nothing of your own','Where the text states something flatly, state it flatly: no "may", "can" or "aims to" that it doesn\'t have, and none left out that it does have. Put list items into ordinary sentences. Leave direct quotations exactly as they are, word for word. Add nothing of your own')
def one(r):
    h=r['text']; a,f,_=ai.ask(M,P1.format(t=h,n=r['words'],sp='British' if m.british(h) else 'American'),'none',2500); c=m.check(M,h,a); first=c; rep=False
    if c and z(c):
        b,g,_=ai.ask(M,FIX.format(a=h,b=a,d='\n'.join('- %s: %s'%(k,x) for k,v in c.items() for x in v)),'none',2500); d=m.check(M,h,b)
        if g=='stop' and d is not None and z(d)<=z(c): a,c,f,rep=b,d,g,True
    return dict(id=r['id'],url=r['url'],kind=r['kind'],source=r['source'],licence=r['licence'],words=r['words'],writer=M,human=h,ai=a,finish=f,ratio=round(len(a.split())/r['words'],2),copied=m.copied(m.straight(a),h),first_check=first,check=c,repaired=rep)
def good(p): return p['finish']=='stop' and p['check'] is not None and z(p['check'])<=1 and .8<=p['ratio']<=1.25 and p['copied']<=.3
if __name__=='__main__':
    out,n=sys.argv[1],int(sys.argv[2]); th=int(sys.argv[3]) if len(sys.argv)>3 else 20; T=[json.loads(l) for l in open(os.environ.get('TEXTS','chosen.jsonl'))][:n]
    done={json.loads(l)['id'] for l in open(out)} if os.path.exists(out) else set(); L=threading.Lock(); s=dict(stop='',bad=0,n=0)
    def go(r):
        if r['id'] in done or s['stop']: return
        try: p=one(r)
        except SystemExit: s['stop']='spending limit'; return
        except Exception as e:
            s['bad']+=1; print('failed',repr(e)[:300],flush=True)
            if s['bad']>=25: s['stop']='too many failures'
            return
        with L:
            open(out,'a').write(json.dumps(p,ensure_ascii=False)+'\n'); s['n']+=1
            if s['n']%200==0: print(time.strftime('%H:%M:%S',time.gmtime()),s['n'],'$%.2f'%ai.spent(),flush=True)
    with cf.ThreadPoolExecutor(th) as ex: list(ex.map(go,T))
    P=[json.loads(l) for l in open(out)]; c=lambda k:'none %d one %d two %d more %d'%tuple(sum((min(z(p[k]),3)==v) for p in P if p[k]) for v in range(4))
    print('END',s['stop'] or 'all read',out,len(P),'good',sum(map(good,P)),'words',sum(p['words'] for p in P if good(p)),'| first check:',c('first_check'),'| last:',c('check'),'| copied middle',sorted(p['copied'] for p in P)[len(P)//2],'length middle',sorted(p['ratio'] for p in P)[len(P)//2],'spent $%.3f'%ai.spent(),flush=True)
