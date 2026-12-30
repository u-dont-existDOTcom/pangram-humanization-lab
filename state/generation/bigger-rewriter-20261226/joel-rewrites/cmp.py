import json,re,html,difflib
R='../repo/state/generation/bigger-rewriter-20261226/joel-rewrites/'; K=json.load(open(R+'key.json')); T=json.load(open(R+'todo.json'))
S={'inner-signal':['guide-to-self-hypnosis-and-app-including'],'inner-child-therapy':['inner-child-self-love-tips-and-guided'],'somatic-therapies':['somatic-modalities-strategic-sequencing'],'romance':['romance-advice-i-wish-my-parents'],'healing-the-gut':['healing-the-gut-naturally'],'intentional-communities':['wheres-utopia-click-read-more-my','facing-the-polycrisis-is-there-hope'],'neuro-de-armoring':['trauma-and-addiction-why-neurological'],'bad-trips':['shadow-work-and-tripsitting-yourself']}
n=lambda s:re.sub(r'\W+',' ',html.unescape(s).lower().replace('’','').replace("'",'')).strip(); P={}
for l,L in S.items():
    P[l]=[]
    for s in L:
        x=json.load(open(s+'.json')); b=x.get('body_html') or ''; Q=[html.unescape(re.sub(r'<[^>]+>','',q)).strip() for q in re.split(r'</(?:p|li|h\d|blockquote|td)>|<br\s*/?>',b)]; Q=[q for q in Q if q]; P[l]+=Q; print(l,s,x.get('audience'),x.get('updated_at'),len(b),len(Q))
g=lambda s,k=4:set(zip(*[s.split()[j:] for j in range(k)]))
G={l:[g(n(q)) for q in L] for l,L in P.items()}; A={l:set().union(*x) if x else set() for l,x in G.items()}; O=[]
for k in K:
    y=[z for z in T if z['id']==k['id'] and z['file']==k['file'] and z['lane']==k['lane']][0]; ps=[]
    for q in [q for q in y['text'].split('\n') if q.strip()]:
        a=g(n(q)); 
        if len(a)<4: continue
        c=len(a&A[k['lane']])/len(a); best=max(((len(a&z)/len(a),i) for i,z in enumerate(G[k['lane']])),default=(0,-1)); ps.append(dict(text=q,cov=round(c,2),best=round(best[0],2),now=P[k['lane']][best[1]] if best[0]>.12 else None,w=len(q.split())))
    W=sum(p['w'] for p in ps) or 1; O.append(dict(n=k['n'],lane=k['lane'],id=k['id'],cov=round(sum(p['cov']*p['w'] for p in ps)/W,2),paras=ps))
json.dump(O,open('live-cmp.json','w'),ensure_ascii=False,indent=0)
for a,b in ((1,42),(43,79),(80,124),(125,145)): print(a,b,'|',' '.join('%d:%d'%(o['n'],100*o['cov']) for o in O if a<=o['n']<=b))
