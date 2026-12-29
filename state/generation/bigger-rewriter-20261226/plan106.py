# is it the writer or the points? The same writer writes advice from the notes of people's advice he has never seen: hn as in training, hq with one note for 18 words and 36 words of room each, as for the AI drafts.   python3 plan106.py
import json,sys,re,concurrent.futures as cf
sys.path.insert(0,'job12'); sys.path.insert(0,'job13'); import ccheck as c, prep24 as p, coarse65 as z
from notes7 import P,parse
from build13 import head,VO
X=[x for x in json.load(open('human12.json')) if 'havenhealth' not in x['url']]; w=lambda t:len(t.split())
def one(x):
    for _ in range(4):
        q,N=parse(c.ask('claude-sonnet-5-6',P%x['text']))
        if q and len(N)>5: break
    W=w(x['text']); n=max(8,round(W/18)); L=[t for _,t in N]
    if len(L)>1.2*n:
        for _ in range(3):
            R=p.js(z.P%(n,p.num(L))); R=[str(r) for r in R] if isinstance(R,list) else []
            if .7*n<len(R)<1.25*n: L=R; break
    return x['id'],q,[t for _,t in N],L,W,x['self']
with cf.ThreadPoolExecutor(6) as ex: R=list(ex.map(one,X))
O={}
for i,q,N,L,W,s in R:
    O['hn|people|%s|1'%i]=head(q,N,'none','none',VO[s],W); O['hq|people|%s|1'%i]=head(q,L,'many','many','none',36*len(L)); print(i,q[:90],'words',W,'notes',len(N),len(L),36*len(L))
json.dump(dict(O,_n=8),open('job100/gen107.json','w'),ensure_ascii=False); print(len(O))
