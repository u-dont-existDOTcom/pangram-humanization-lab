import json,re,statistics as st,collections
E=json.load(open('exam.json')); F='../repo/state/generation/bigger-rewriter-20261226/'; L=json.load(open(F+'labels.json')); w=lambda t:max(1,len(t.split()))
three=re.compile(r"[\w’'()-]+(?: [\w’'()-]+){0,6}, [\w’'()-]+(?: [\w’'()-]+){0,6},? (?:and|or) [\w’'-]+")
def rk(x): s=sorted(x); return [st.mean([i for i,z in enumerate(s) if z==v]) for v in x]
rho=lambda a,b: st.correlation(rk(a),rk(b)) if len(set(a))>2 and len(set(b))>1 else float('nan')
auc=lambda p,n: sum((x>y)+.5*(x==y) for x in p for y in n)/(len(p)*len(n)) if p and n else float('nan')
M={'commas':lambda t:t.count(',')/w(t)*100,'lists':lambda t:len(three.findall(t))/w(t)*100,'we':lambda t:len(re.findall(r'\b(we|us|our)\b',t,re.I))/w(t)*100,'questions':lambda t:t.count('?')/w(t)*100}
G=collections.defaultdict(list)
for k,(t,r) in E.items(): 
    g=k.split('|')[0]; G['writer, chosen' if g in('n14many','half') or (g=='n14' and int((k+'#0').split('#')[1])>=4) else 'writer, not chosen' if g=='n14' and '|person|' not in k else 'round 2' if g=='p2' else 'other'].append((t,r,re.sub('#.*','',k.split('|')[-1])))
for k,v in L.items(): G['before: '+v['group']].append((v['text'],float(v['share']),str(v['within'])))
for g,X in sorted(G.items(),key=lambda z:-len(z[1])):
    if len(X)<14: continue
    y=[x[1] for x in X]; print('%-26s n %3d full %3d '%(g,len(X),sum(v>=99.5 for v in y)),' | '.join('%s %.2f (auc %.2f)'%(m,rho([f(x[0]) for x in X],y),auc([f(x[0]) for x in X if x[1]>=99.5],[f(x[0]) for x in X if x[1]<99.5])) for m,f in M.items()))
A=[x for g in('writer, chosen','writer, not chosen','round 2') for x in G[g]]; B=collections.defaultdict(list); [B[x[2]].append(x) for x in A]; 
for m,f in M.items():
    n=a=0
    for q in B.values():
        for i in range(len(q)):
            for j in range(i):
                d=q[i][1]-q[j][1]
                if abs(d)>=30: n+=1; a+=((f(q[i][0])-f(q[j][0]))*d>0)
    print('within one draft, readings 30 apart:',m,'%.2f of %d pairs'%(a/n,n))
R=sorted((st.mean(x[1] for x in q),k,st.mean(M['commas'](x[0]) for x in q),st.mean(M['lists'](x[0]) for x in q),len(q)) for k,q in B.items()); [print('%3.0f %-24s commas %.1f lists %.2f (%d)'%r) for r in R]
