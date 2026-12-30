import json,re,html,difflib
exec(open('cmp.py').read().split("n=lambda")[0].split("K=json")[0]); 
R='../repo/state/generation/bigger-rewriter-20261226/joel-rewrites/'; D=json.load(open(R+'done-125-145.json'))
S={'inner-signal':'guide-to-self-hypnosis-and-app-including','inner-child-therapy':'inner-child-self-love-tips-and-guided','somatic-therapies':'somatic-modalities-strategic-sequencing','neuro-de-armoring':'trauma-and-addiction-why-neurological','bad-trips':'shadow-work-and-tripsitting-yourself'}
n=lambda s:re.sub(r'\W+',' ',html.unescape(s).lower().replace('’','').replace("'",'')).strip(); g=lambda s,k=4:set(zip(*[n(s).split()[j:] for j in range(k)])); st=lambda s:html.unescape(re.sub(r'<[^>]+>','',s)).strip(); L={}
for l,s in S.items():
    b=json.load(open(s+'.json'))['body_html']; Q=[]; head=''
    for m in re.finditer(r'<(p|li|h\d|blockquote|td)\b[^>]*>(.*?)</\1>',b,re.S):
        t=st(m[2]); 
        if not t: continue
        if m[1][0]=='h': head=t
        Q.append(dict(tag=m[1],t=t,head=head,links=[(st(a[1]),a[0]) for a in re.findall(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>',m[2],re.S)],bold=[st(x) for x in re.findall(r'<strong>(.*?)</strong>',m[2],re.S)],g=g(t)))
    L[l]=Q
out=[]
for d in D:
    A=[x for x in d['before'].split('\n') if x.strip()]; B=[x for x in d['his'].split('\n') if x.strip()]
    # his paragraphs to the earlier ones, in order: words in common
    W=lambda s:set(w for w in n(s).split() if len(w)>3)
    sim=lambda a,b:len(W(a)&W(b))/max(1,min(len(W(a)),len(W(b)))); m=[]; lo=0
    if len(A)==len(B): m=list(range(len(A)))
    else:
        import functools
        @functools.lru_cache(None)
        def f(i,j):   # his paragraph i belongs to earlier paragraph >= j
            if i==len(B): return 0,()
            best=(-1,())
            for k in range(j,min(len(A),j+4)):
                v,p=f(i+1,k); v+=sim(A[k],B[i])
                if v>best[0]: best=(v,(k,)+p)
            return best
        m=list(f(0,0)[1])
    rows=[]
    for i,b in enumerate(B):
        a=A[m[i]]; ga=g(a); c=sorted(((len(ga&q['g'])/max(1,len(ga)),j) for j,q in enumerate(L[d['lane']])),reverse=True)[:1]; c=c[0] if c else (0,0); q=L[d['lane']][c[1]]
        rows.append(dict(his=b,earlier=a,same=round(c[0],2),live=q['t'] if c[0]>.12 else None,head=q['head'] if c[0]>.12 else None,links=q['links'] if c[0]>.12 else [],tag=q['tag']))
    out.append(dict(n=d['n'],lane=d['lane'],id=d['id'],rows=rows))
json.dump(out,open('pack.json','w'),ensure_ascii=False,indent=1)
for o in out: print(o['n'],o['lane'],[r['same'] for r in o['rows']],'links',sum(len(r['links']) for r in o['rows']),'| under:',o['rows'][0]['head'])
for w,l in (('serotonin syndrome','neuro-de-armoring'),('MedlinePlus','neuro-de-armoring')):
    for q in L[l]:
        if w.lower() in q['t'].lower(): print('\n>>',w,'|',q['head'],'|',q['t'][:900],q['links'][:4])
for q in L['bad-trips']:
    if re.search('niacin',q['t'],re.I) and re.search('serotonin',q['t'],re.I): print('\n>> niacin+serotonin |',q['head'],'|',q['t'][:700])
