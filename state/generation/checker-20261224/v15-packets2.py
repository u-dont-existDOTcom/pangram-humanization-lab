"""Version 15, step 3: the rewrites whose verdicts never arrived (the connection broke off on long answers), in chats of two or three. Letters as in the first packets."""
import json,importlib.util
s=importlib.util.spec_from_file_location('q','v15-packets.py'); q=importlib.util.module_from_spec(s); s.loader.exec_module(q)
P=q.P; D=q.texts(); O={}; O.update(json.load(open('/home/claude/w30/v15-order-N.json'))); O.update(json.load(open('/home/claude/w30/v15-order-N4.json')))
G={'N1':['DE','FGH'],'N2':['BCD','EF','GH'],'N3':['DE','FGH'],'N4':['ABC','DEF','GH']}; NUM={2:'two',3:'three'}; out={}
for k,gs in G.items():
    V=q.versions(k)
    for g in gs:
        h=P.HEAD; L=' and '.join([', '.join(g[:-1]),g[-1]])
        for a,b in (('After it come eight rewrites of the whole text, A to H, each','After it come %s rewrites of the whole text, %s, each'%(NUM[len(g)],L)),('Do this fully for all eight;','Do this fully for all of them;'),('Give a total line for all eight,','Give a total line for each of them,')):
            assert h.count(a)==1,a; h=h.replace(a,b)
        b=h+'\n=== ORIGINAL ===\n'+'\n'.join('S%d. %s'%(i+1,x) for i,(x,_) in enumerate(P.sents(D[k])))+'\n'
        for l in g: b+='\n=== REWRITE %s ===\n'%l+'\n'.join('%s%d. %s'%(l,i+1,x) for i,(x,_) in enumerate(P.sents(V[O[k][l]]['text'])))+'\n'
        out['%s-%s'%(k,g)]=b
json.dump(out,open('v15-judge-packets-N2.json','w'),ensure_ascii=False,indent=1); print({k:len(v.split()) for k,v in out.items()})
