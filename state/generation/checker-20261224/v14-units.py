"""Version 14, step 3's input: the chosen versions, with the sentences to redo (v14-judge.md) in place of the version's sentences that carried them."""
import json,importlib.util
s=importlib.util.spec_from_file_location('p','v14-packets.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
D=json.load(open('long13.json')); V=json.load(open('v14-real.json')); st=lambda t:t.translate({0x2019:"'",0x2018:"'",0x201c:'"',0x201d:'"'})
# version sentences that go -> source sentences that come in their place
CH={'K2b':(5,{(1,):(1,),(7,):(8,9),(12,13):(14,15),(22,):(24,),(26,):(29,)}),'K5a':(2,{(1,):(1,),(3,):(3,),(5,):(5,)}),
    'K7b':(5,{(5,):(5,),(9,):(9,),(14,):(14,)}),'K10b':(3,{(16,):(15,),(27,):(25,),(33,):(31,),(38,):(36,)})}
out={}
for k,(n,ch) in CH.items():
    S=[(st(a),b) for a,b in m.sents(D[k])]; W=[(st(a),b) for a,b in m.sents(V['W%d-%s'%(n,k)]['text'])]; U=[]; i=1
    while i<=len(W):
        g=next((g for g in ch if g[0]==i),None)
        if g: U+=[dict(redo=x-1,para=bool(W[i-1][1]) and j==0) for j,x in enumerate(ch[g])]; i=g[-1]+1
        else: U.append(dict(keep=W[i-1][0],para=W[i-1][1])); i+=1
    out[k]=dict(seed=n,S=S,units=U); print(k,'seed',n,len(W),'sentences,',sum('redo' in u for u in U),'of',len(S),'source sentences to redo')
json.dump(out,open('v14b-in.json','w'),ensure_ascii=False,indent=1)
