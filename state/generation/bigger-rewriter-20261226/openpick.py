import json, re, sys, collections, hashlib
H='/mnt/hdd/home/joel/claude-train/run12/out/texts/'; W=json.load(open(H+'w8-open12.json')); T=json.load(open('job12/open12.json')); C=collections.defaultdict(list)
for k,v in W.items(): C[re.sub('#.*','',k).split('|')[-1]].append((v[0],k))
P={}
for d,c in C.items():
    c.sort(reverse=True); print(d,'liked %.0f%%'%(100*sum(x>-.5 for x,_ in c)/len(c)),[round(x,1) for x,_ in c[:6]]); seen=[]
    for x,k in c:
        b=set(T[k].lower().split()[:60])
        if any(len(b&s)>.6*len(b) for s in seen): continue
        seen.append(b); P['open12|'+k]=dict(text=T[k],sha256=hashlib.sha256(T[k].encode()).hexdigest()); print('   ',k,round(x,1),len(T[k].split()),T[k][:110].replace('\n',' / '))
        if len(seen)==4: break
print(len(P),sum(len(x['text'].split()) for x in P.values())); json.dump(P,open(sys.argv[1],'w'),ensure_ascii=False,indent=0)
