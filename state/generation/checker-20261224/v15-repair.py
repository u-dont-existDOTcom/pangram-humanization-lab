"""Version 15, step 3: the judge's packet for the sentences to redo, as in version 14. A = offered; B = refused only by the small-word rules, near-copies left out (as in version 6).
usage: v15-repair.py   (reads v15b-in.json and v15b-real.json, the laptop's v15b-h.json)"""
import json,collections,importlib.util,sys
s=importlib.util.spec_from_file_location('q','v15-packets.py'); q_=importlib.util.module_from_spec(s); s.loader.exec_module(q_)
J=json.load(open('v5-judge-packets.json'))['v5-sections']; h=J[:J.index('=== TEXT')]
D=q_.texts(); I=json.load(open('v15b-in.json')); R=json.load(open('v15b-real.json')); K=sys.argv[1]; I={K:I[K]}; R={s:e for s,e in R.items() if s.startswith(K+'-')}; n=len(R)
for a,b in (('Below are 9 short texts. Each is given whole first.','Below is 1 text. It is given whole first.' if len(I)==1 else 'Below are %d texts. Each is given whole first.'%len(I)),('20 in all','%d in all'%n),('P00-1','%s-1'%('K00')),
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
json.dump({'v15r':h+'\n\n'.join(b)},open('v15-repair-packet-%s.json'%K,'w'),ensure_ascii=False,indent=1); json.dump(V,open('v15-repair-versions-%s.json'%K,'w'),ensure_ascii=False,indent=1)
print(n,collections.Counter(g for v in V.values() for g,_ in v),{s:len(v) for s,v in V.items()})
