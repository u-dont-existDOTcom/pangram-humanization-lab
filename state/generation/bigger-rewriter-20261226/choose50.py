import json,os,collections,hashlib,sys
A=json.load(open(sys.argv[1])); P=json.load(open(sys.argv[2])); C=collections.defaultdict(list); n=lambda k,q:len(A[k].get(q,[]))
for k in A: C[k.split('|',1)[1].split('#')[0]].append((2*n(k,'wrong')+1.5*n(k,'facts added')+n(k,'missing')+6*max(0,P[k]['long']-1.3),k))
O={}
for r,q in sorted(C.items()):
    q.sort()
    for j,(f,k) in enumerate(q[:int(sys.argv[4])]): O[k]=dict(text=P[k]['text'],sha256=hashlib.sha256(P[k]['text'].encode()).hexdigest())
    print(r[:24],[(round(f,1),k.split('|')[0]+k.split('#')[1],'miss %d wrong %d facts %d'%(n(k,'missing'),n(k,'wrong'),n(k,'facts added')),'x%.2f'%P[k]['long'],'%.1f/%.1f'%tuple(P[k]['score'])) for f,k in q[:3]])
print(len(O),sum(len(v['text'].split()) for v in O.values())); json.dump(O,open(sys.argv[3],'w'),ensure_ascii=False,indent=0)
