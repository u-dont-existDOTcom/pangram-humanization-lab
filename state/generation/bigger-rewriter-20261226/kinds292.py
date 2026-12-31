# PLAN-IN-ONE-GO.md C: the repairs of plain291-log.json without those that bring in a missing point
import json, hashlib, collections
J=lambda f:json.load(open(f)); T=J('plain290.json'); L=J('plain291-log.json'); w=lambda t:len(t.split()); O={}
for d in ('N13','N14','N50'):
    x=L[d]; x=x.get('log',x) if isinstance(x,dict) else x; t=T[d]; n=collections.Counter()
    for e in x:
        if not e.get('stays'): continue
        k={z for z,_ in e['items']}; kind='missing' if 'missing' in k else '+'.join(sorted(k)); 
        if kind=='missing': n['left out: missing']+=1; continue
        if t.count(e['old'])!=1: n['not possible any more']+=1; continue
        t=t.replace(e['old'],e['new']); n[kind]+=1
    print(d,w(T[d]),'->',w(t),dict(n)); O['q|'+d]=dict(text=t,sha256=hashlib.sha256(t.encode()).hexdigest())
json.dump(O,open('checks292.json','w'),ensure_ascii=False,indent=0)
