# is it the place or the part? The same words with the parts in another order: texts whose last part Pangram marked get that part first; texts that were fully Human are turned round as a control.   python3 swap99.py
import json, hashlib
M=json.load(open('mix67.json')); B=json.load(open('units90-big.json')); H=json.load(open('units90-ho.json')); h=lambda t:hashlib.sha256(t.encode()).hexdigest(); N={}; w=lambda t:len(t.split())
for R,arm,ds,kind in ((B,'hb',('H07','K07','K10','K11','K12'),'marked'),(H,'ho',('K09','K10','K11'),'marked'),(B,'hb',('H08','H11','H12','K08'),'human')):
    for d in ds:
        q='%s|fresh|%s'%(arm,d); Z=M[q]['sections']; P=[(z['heading'],R['%s|%d'%(q,s)][0]['raw']) for s,z in enumerate(Z,1)]; P=[P[-1]]+P[:-1]; t='\n\n'.join((a+'\n\n' if i else '')+b for i,(a,b) in enumerate(P)); N['%s#swap-%s'%(q,kind)]=dict(text=t,sha256=h(t)); print(q,kind,len(Z),w(t))
json.dump(N,open('checks118.json','w'),ensure_ascii=False,indent=0); print(len(N),sum(w(x['text']) for x in N.values()))
