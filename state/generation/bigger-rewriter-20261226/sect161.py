# the live sections with Joel's paragraphs in them (as they go in, and the merged ones), for a check among their neighbours.   python3 sect161.py OUT.json
import json,re,html,sys,hashlib
J='../repo/state/generation/bigger-rewriter-20261226/joel-rewrites/'; P=json.load(open(J+'pack-125-145.json')); M=json.load(open(J+'merged-39.json'))['merged']; src=open('pack.py').read(); S=eval(re.search(r'^S=(\{.*\})$',src,re.M)[1])
n=lambda s:re.sub(r'\W+',' ',html.unescape(s).lower().replace('’','').replace("'",'')).strip(); g=lambda s,k=4:set(zip(*[n(s).split()[j:] for j in range(k)])); plain=lambda s:re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',s); W=lambda s:len(s.split()); L={}
for l,s in S.items():
    b=json.load(open(s+'.json'))['body_html']; L[l]=[dict(tag=m[1],t=html.unescape(re.sub(r'<[^>]+>','',m[2])).strip()) for m in re.finditer(r'<(p|li|h\d|blockquote)\b[^>]*>(.*?)</\1>',b,re.S)]; L[l]=[x for x in L[l] if x['t']]
    for x in L[l]: x['g']=g(x['t']); x['new']=None
def at(l,a):
    ga=g(a)
    if len(ga)<3: return next((i for i,x in enumerate(L[l]) if n(x['t'])==n(a)),None)
    c,i=max((len(ga&x['g'])/len(ga),-i) for i,x in enumerate(L[l])); return -i if c>.12 else None
FIX={130:[('to transactional','too transactional')]}; lost=[]; used=set()
def put(l,i,key,t):
    x=L[l][i]
    if x['new'] is None: x['new']=[]
    x['new'].append((key,plain(t)))
for x in P:
    if x['n'] in (126,134,138): continue
    for i,r in enumerate(x['rows'],1):
        k='%d.%d'%(x['n'],i); l=x['lane']; key=next((q for q in M if q==k or q in('142.15-18','142.20-21') and x['n']==142 and i in (range(15,19) if q=='142.15-18' else (20,21))),None)
        if key:
            if key in used: continue
            used.add(key); j=at(l,x['rows'][20]['earlier'] if key=='142.20-21' else r['earlier'])
            if key=='142.46':
                j=next(q for q,z in enumerate(L[l]) if z['t'].startswith('What they are trained in'))-1; put(l,j,key,M[key]); [L[l][j+q].update(new=[]) for q in range(1,5)]; continue
            if j is None: lost.append(key); continue
            put(l,j,key,M[key]); continue
        if r['same']<.9 and W(r['earlier'])>8 and (x['n'],i) not in ((128,1),(141,4)): lost.append(k+' no place'); continue
        t=r['his']
        for a,b in FIX.get(x['n'],[]): t=t.replace(a,b)
        t=re.sub(r'^DO NOT: Use','Don’t use',t); j=at(l,r['earlier'])
        if j is None: lost.append(k+' short line'); continue
        put(l,j,k,t)
out={}; rep={}
for l,Q in L.items():
    ch=[i for i,x in enumerate(Q) if x['new']]; seg=[]
    head=[i for i,x in enumerate(Q) if x['tag'][0]=='h']+[len(Q)]
    for i in ch:
        a=max([h for h in head if h<i]+[-1])+1; e=min(h for h in head if h>i); a=max(a,i-2); e=min(e,i+3)
        if seg and a<=seg[-1][1]: seg[-1][1]=max(e,seg[-1][1])
        else: seg.append([a,e])
    for a,e in seg:
        T=[]; K=[]; pos=[]
        for x in Q[a:e]:
            if x['tag'][0]=='h': continue
            if x['new'] is not None:
                for k,t in x['new']: K.append(k); pos.append((k,len(re.sub(r'\s+',' ','\n\n'.join(T+['']))),len(re.sub(r'\s+',' ','\n\n'.join(T+[t]))))); T.append(t)
            else: T.append(x['t'])
        t='\n\n'.join(T); name='%s|%s'%(l,'+'.join(K)); hd=next((Q[h]['t'] for h in reversed(head[:-1]) if h<a+1),''); out[name]=dict(text=t,sha256=hashlib.sha256(t.encode()).hexdigest()); rep[name]=dict(head=hd,pos=pos,words=W(t),new=sum(W(z) for x in Q[a:e] if x['new'] for _,z in x['new']))
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent=0); json.dump(rep,open(sys.argv[1].replace('.json','-pos.json'),'w'),ensure_ascii=False)
for k,v in rep.items(): print(v['words'],'words, new',v['new'],'|',v['head'],'|',k)
print(len(out),sum(v['words'] for v in rep.values()),'words, credits about',sum(-(-int(v['words']*1.05)//100) for v in rep.values())); print('not placed:',lost)
