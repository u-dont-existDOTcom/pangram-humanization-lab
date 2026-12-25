"""Version 14, step 3: the judge's packet for the 17 sentences. A = offered; B = refused only by the small-word rules, near-copies left out (as in version 6).
usage: v14-repair.py   (reads v14b-in.json and v14b-real.json, the laptop's v14b-h.json)"""
import json,collections
J=json.load(open('v5-judge-packets.json'))['v5-sections']; h=J[:J.index('=== TEXT')]
D=json.load(open('long13.json')); I=json.load(open('v14b-in.json')); R=json.load(open('v14b-real.json')); n=len(R)
for a,b in (('Below are 9 short texts.','Below are 4 texts.'),('20 in all','%d in all'%n),('P00-1','K00-1'),
            ('Then, for some of its sentences, you get the original sentence and numbered rewrites of it in up to two groups: A and B.','Then, for some of its sentences, you get the original sentence, the two sentences a rewrite of the whole text has just before that place, and numbered rewrites of the sentence in up to two groups: A and B. The one you choose goes in at that place.')):
    assert h.count(a)==1,a; h=h.replace(a,b)
V={}; b=[]
for k in I:
    q='=== TEXT %s ===\n%s\n'%(k,D[k])
    for sid,e in R.items():
        if not sid.startswith(k+'-'): continue
        A=[x['out'] for x in e['tries'] if x['why']=='offered']
        B=[x['out'] for x in e['tries'] if x['why']=='rules' and x.get('copy',0)<=.75 and all(z.startswith('small word') for z in x['rules'])]
        V[sid]=[['A',a] for a in A]+[['B',x] for x in B]; i=0
        q+='\n--- %s\nOriginal: %s\nJust before that place: %s\n'%(sid,e['src'],' '.join(e['before']) or '(the text begins here)')
        for g,L in (('A',A),('B',B)):
            if L:
                q+='Group %s:\n'%g
                for y in L: i+=1; q+='%d. %s\n'%(i,y)
        if not V[sid]: q+='(no rewrite passed; answer 0)\n'
    b.append(q)
json.dump({'v14r':h+'\n\n'.join(b)},open('v14-repair-packet.json','w'),ensure_ascii=False,indent=1); json.dump(V,open('v14-repair-versions.json','w'),ensure_ascii=False,indent=1)
print(n,collections.Counter(g for v in V.values() for g,_ in v),{s:len(v) for s,v in V.items()})
