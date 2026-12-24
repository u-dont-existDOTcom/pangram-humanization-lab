"""Version 6: the judge's packets, one per text. A = offered; B = refused only by the small-word rules. Near-copies (over 0.75) left out.
usage: v6-packets.py <v6-h.json> [<round 2 json> <ids file>]"""
import json,sys,collections
J=json.load(open('v5-judge-packets.json'))['v5-sections']; head=J[:J.index('=== TEXT')]
D=json.load(open('v6in.json')); R=json.load(open(sys.argv[1])); tag='v6r2' if len(sys.argv)>2 else 'v6'
P={};V={}
for k in ('E09','E07'):
    body='';n=0
    for sid,e in R.items():
        if not sid.startswith(k): continue
        A=[x['out'] for x in e['tries'] if x['why']=='offered']
        B=[x['out'] for x in e['tries'] if x['why']=='rules' and x.get('copy',0)<=.75 and all(q.startswith('small word') for q in x['rules'])]
        V[sid]=[['A',a] for a in A]+[['B',b] for b in B]
        if not V[sid]: continue
        n+=1; body+='\n--- %s\nOriginal: %s\n'%(sid,e['src']); i=0
        for g,L in (('A',A),('B',B)):
            if L:
                body+='Group %s:\n'%g
                for y in L: i+=1; body+='%d. %s\n'%(i,y)
    if n:
        h=head.replace('Below are 9 short texts. Each is given whole first.','Below is one text. It is given whole first.').replace('20 in all','%d in all'%n).replace('P00-1',k+'-1')
        assert 'one text' in h and '%d in all'%n in h
        P['%s-%s'%(tag,k)]=h+'=== TEXT %s ===\n%s\n%s'%(k,D[k],body)
json.dump(P,open(tag+'-judge-packets.json','w'),ensure_ascii=False,indent=1); json.dump(V,open(tag+'-versions.json','w'),ensure_ascii=False,indent=1)
print({k:len(v) for k,v in P.items()},len(V),collections.Counter(g for v in V.values() for g,_ in v),'empty:',[s for s in V if not V[s]])
