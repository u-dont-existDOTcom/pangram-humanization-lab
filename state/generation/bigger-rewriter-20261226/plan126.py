# the crossing: the same 13 subjects, lengths and settings, once with a person's points (gen107, untouched), once with a model's own.   python3 plan126.py
import json,os,sys,re,hashlib,concurrent.futures as cf
sys.path.insert(0,'job12'); sys.path.insert(0,'job13'); import ccheck as c, prep24 as p, coarse65 as z
from notes7 import P,parse
GPT='codex:gpt-6.2-sol'   # the model of the GPT half of H and K
S='claude-sonnet-5-6'; G=json.load(open('job100/gen107.json')); H={x['id']:len(x['text'].split()) for x in json.load(open('human12.json'))}; K=sorted(k for k in G if k.startswith('hq|people|')); w=lambda t:len(t.split())
OLD=json.load(open('drafts126.json')) if os.path.exists('drafts126.json') else {}   # what is done stays
def one(a):
    j,k=a
    if OLD.get(k,{}).get('notes'): return k,OLD[k]
    i=k.split('|')[2]; q=re.search(r'<request>\n(.*?)\n</request>',G[k],re.S)[1]; n=len(re.search(r'<notes>\n(.*?)\n</notes>',G[k],re.S)[1].split('\n')); by=GPT if j%2==0 else S; N=[]; L=[]
    for _ in range(4):
        t=c.ask(by,'%s About %d words. Reply with the article only.'%(q,H[i])).strip()
        if .75*H[i]<w(t)<1.35*H[i]: break
    for _ in range(4):
        N=[s for _,s in parse(c.ask(S,P%t))[1]]
        if len(N)>5: break
    L=N
    if not .75*n<=len(L)<=1.25*n and len(N)>n:
        for _ in range(4):
            R=p.js(z.P%(n,p.num(N))); L=[str(r) for r in R] if isinstance(R,list) else []
            if .75*n<=len(L)<=1.25*n: break
    return k,dict(by=by,request=q,text=t,words=w(t),person_words=H[i],fine=len(N),notes=L,person_notes=n)
with cf.ThreadPoolExecutor(5) as ex: R=dict(ex.map(one,enumerate(K)))
json.dump(R,open('drafts126.json','w'),ensure_ascii=False,indent=1); O={}
for k,x in R.items():
    O[k]=G[k]; O[k.replace('hq|people','mq|model')]=re.sub(r'(?s)(<notes>\n).*?(\n</notes>)',lambda m:m[1]+'\n'.join('- '+s for s in x['notes'])+m[2],G[k])
    print(k.split('|')[2],x['by'],'words',x['words'],'person',x['person_words'],'| notes',x['fine'],'->',len(x['notes']),'person',x['person_notes'],'' if .75*x['person_notes']<=len(x['notes'])<=1.25*x['person_notes'] else 'OUT OF RANGE')
json.dump(dict(O,_n=8),open('job100/gen126.json','w'),ensure_ascii=False); print(len(O),'prompts',hashlib.sha256(open('job100/gen126.json','rb').read()).hexdigest())
