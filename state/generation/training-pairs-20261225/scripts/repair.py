# one round of repairs on the pairs where the claim check found a difference, then a new check.  python3 repair.py IN.jsonl OUT.jsonl WRITER CHECKER [threads]
import concurrent.futures as cf, json, os, sys, threading, ai
from make_pairs import check, copied, straight
FIX="""Text B is a rewrite of text A. A reader found the differences in meaning listed below. Correct B so that it says what A says: put back what is missing, take out what was added, and give each changed claim the meaning and the degree of certainty it has in A. Keep the rest of B as it is, word for word, and don't take over A's phrases. Reply with the corrected text B only.

A
{a}

B
{b}

DIFFERENCES
{d}"""
z=lambda c:sum(map(len,c.values()))
if __name__=='__main__':
    i,o,w,c=sys.argv[1:5]; th=int(sys.argv[5]) if len(sys.argv)>5 else 8
    H={}
    for l in open(os.environ.get('TEXTS','chosen.jsonl')): r=json.loads(l); H[r['id']]=r['text']
    P=[json.loads(l) for l in open(i)]; done={json.loads(l)['id'] for l in open(o)} if os.path.exists(o) else set(); L=threading.Lock(); bad=[0]
    def one(p):
        if p['id'] in done or bad[0]>=8: return
        try:
            p['check1']=p['check']; p['repaired']=False
            if p['check'] and z(p['check']):
                d='\n'.join('- %s: %s'%(k,x) for k,v in p['check'].items() for x in v); a,f,_=ai.ask(w,FIX.format(a=H[p['id']],b=p['ai'],d=d),'none',2500)
                k=check(c,H[p['id']],a)
                if f=='stop' and k is not None and z(k)<=z(p['check']): p.update(ai=a,check=k,repaired=True,ratio=round(len(a.split())/p['words'],2),copied=copied(straight(a),H[p['id']]))
        except SystemExit: bad[0]=99; return
        except Exception as e: bad[0]+=1; print('failed',repr(e)[:300],flush=True); return
        with L: open(o,'a').write(json.dumps(p,ensure_ascii=False)+'\n')
    with cf.ThreadPoolExecutor(th) as ex: list(ex.map(one,P))
    Q=[json.loads(l) for l in open(o)]; c0=[z(p['check1']) for p in Q if p['check1']]; c1=[z(p['check']) for p in Q if p['check']]
    f=lambda c:'none %d one %d two %d more %d'%(sum(v==0 for v in c),sum(v==1 for v in c),sum(v==2 for v in c),sum(v>2 for v in c)); print(o,len(Q),'before:',f(c0),'| after:',f(c1),'| copied middle',sorted(p['copied'] for p in Q)[len(Q)//2],'spent $%.3f'%ai.spent())
