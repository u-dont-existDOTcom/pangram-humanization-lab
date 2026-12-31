import json,re,html,functools
J='/home/claude/lab27/state/generation/bigger-rewriter-20261226/joel-rewrites/'; K={x['n']:x for x in json.load(open(J+'key.json'))}; T=json.load(open(J+'todo.json'))
t=open('/mnt/user-data/uploads/c6a42181-attachment.txt').read().replace('\r','')
H=[(m.start(),m.end(),int(m[1]),m[2]) for m in re.finditer(r'(?m)^(\d+)\. ([A-Z][A-Za-z -]+, [A-Z][\w.-]+)[ \t]*$',t)]
S={'romance':'romance-advice-i-wish-my-parents','healing-the-gut':'healing-the-gut-naturally','inner-signal':'guide-to-self-hypnosis-and-app-including','inner-child-therapy':'inner-child-self-love-tips-and-guided','somatic-therapies':'somatic-modalities-strategic-sequencing','neuro-de-armoring':'trauma-and-addiction-why-neurological','bad-trips':'shadow-work-and-tripsitting-yourself'}
n=lambda s:re.sub(r'\W+',' ',html.unescape(s).lower().replace('’','').replace("'",'').replace('‘','')).strip(); g=lambda s,k=4:set(zip(*[n(s).split()[j:] for j in range(k)])); st=lambda s:html.unescape(re.sub(r'<[^>]+>','',s)).strip(); L={}
B='/mnt/user-data/uploads/live31/'
import os
if not os.path.exists(B): B='/mnt/user-data/uploads/share/live31/'
for l,s in S.items():
    b=json.load(open(B+s+'.json'))['body_html']; Q=[]; head=''
    for m in re.finditer(r'<(p|li|h\d|blockquote|td)\b[^>]*>(.*?)</\1>',b,re.S):
        x=st(m[2])
        if not x: continue
        if m[1][0]=='h': head=x
        Q.append(dict(i=len(Q),tag=m[1],t=x,head=head,links=[(st(a[1]),a[0]) for a in re.findall(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>',m[2],re.S)]))
    L[l]=Q
json.dump(L,open('live.json','w'),ensure_ascii=False)
G={l:[g(q['t']) for q in Q] for l,Q in L.items()}
O=[]; seen=[]
for i,(a,b,num,h) in enumerate(H):
    x=K[num]; y=[z for z in T if z['id']==x['id'] and z['file']==x['file'] and z['lane']==x['lane']]; assert len(y)==1 and h.endswith(x['id']),(num,h); y=y[0]; seen.append(num)
    his=t[b:H[i+1][0] if i+1<len(H) else len(t)].strip(); his=re.split(r'\nPart [23]: ',his)[0].strip(); rows=[]
    for q in [q for q in y['text'].split('\n') if q.strip()]:
        ga=g(q); c=sorted(((len(ga&z)/max(1,len(ga)),j) for j,z in enumerate(G.get(x['lane'],[]))),reverse=True)[:1]; c=c[0] if c else (0,0); rows.append(dict(before=q,cov=round(c[0],2),live=c[1] if c[0]>.1 else None))
    ph=[]
    for q in [q for q in his.split('\n') if q.strip()]:
        ga=g(q,3); c=sorted(((len(ga&g(z['t'],3))/max(1,len(ga)),j) for j,z in enumerate(L.get(x['lane'],[]))),reverse=True)[:1]; c=c[0] if c else (0,0); ph.append((q,round(c[0],2),c[1]))
    O.append(dict(n=num,lane=x['lane'],id=x['id'],before=y['text'],comment=y.get('comment'),his=his,rows=rows,hislive=ph))
json.dump(O,open('pack.json','w'),ensure_ascii=False,indent=1); print(len(O),sorted(set(range(1,125))-set(seen)))
for o in O: print(o['n'],o['lane'],o['id'],[r['cov'] for r in o['rows']],[r['live'] for r in o['rows']])
