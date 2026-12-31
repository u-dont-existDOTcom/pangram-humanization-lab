import json,re,hashlib,sys
L=json.load(open('live.json')); M=json.load(open('merged.json')); O={o['n']:o for o in json.load(open('pack.json'))}; W=lambda s:len(s.split())
out={}; rep={}
def build(l,Q,ch):
    head=[i for i,x in enumerate(Q) if x['tag'][0]=='h']+[len(Q)]; seg=[]
    for i in ch:
        a=max([h for h in head if h<i]+[-1])+1; e=min(h for h in head if h>i); a=max(a,i-2); e=min(e,i+3)
        if seg and a<=seg[-1][1]: seg[-1][1]=max(e,seg[-1][1])
        else: seg.append([a,e])
    for a,e in seg:
        T=[];pos=[];ks=[]
        for i in range(a,e):
            if Q[i]['tag'][0]=='h': continue
            for x in Q[i].get('new') or [(None,'live',Q[i]['t'])]:
                if x[0]: ks.append(x[0]); pos.append((x[0],i,x[1],len(re.sub(r'\s+',' ','\n\n'.join(T+['']))),len(re.sub(r'\s+',' ','\n\n'.join(T+[x[2]])))))
                T.append(x[2])
        t='\n\n'.join(T); name='%s|%d-%d|%s'%(l,a,e,'+'.join(str(k) for k in dict.fromkeys(ks))); hd=next((Q[h]['t'] for h in reversed(head[:-1]) if h<a+1),'')
        out[name]=dict(text=t,sha256=hashlib.sha256(t.encode()).hexdigest()); rep[name]=dict(head=hd,pos=pos,words=W(t))
for l in M:
    if l not in L: continue
    Q=[dict(x) for x in L[l]]
    for i,v in M[l].items(): Q[int(i)]['new']=v
    build(l,Q,sorted(int(i) for i in M[l]))
# Communities: the post is for paying readers only; neighbours from the repo's copy
md=open('/home/claude/joel-articles/articles/intentional-communities/master.md').read(); pl=lambda s:re.sub(r'[*_]','',re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',s)).strip()
Q=[dict(tag='h1' if p.startswith('#') else 'p',t=pl(p.lstrip('# '))) for p in md.split('\n\n') if p.strip() and not p.startswith('[![') and not p.startswith('![')]
for n,s in ((64,'That’s where the escuelita in my title'),(95,'What’s starving them is anomie')):
    j=next(i for i,x in enumerate(Q) if x['t'].startswith(s)); Q[j]['new']=[(n,'his',O[n]['his'].strip().replace('escuelita*','escuelita'))]; print('COMM',n,Q[j-1]['t'][:300],'||',Q[j]['t'],'||',Q[j+1]['t'][:300])
build('intentional-communities',Q,[i for i,x in enumerate(Q) if x.get('new')])
json.dump(out,open('checks.json','w'),ensure_ascii=False,indent=0); json.dump(rep,open('checks-pos.json','w'),ensure_ascii=False)
for k,v in rep.items(): print(v['words'],'|',v['head'][:50],'|',k)
print(len(out),sum(v['words'] for v in rep.values()),'credits about',sum(-(-int(v['words']*1.05)//100) for v in rep.values()))
