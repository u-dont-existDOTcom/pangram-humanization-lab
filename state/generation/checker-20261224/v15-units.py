"""Version 15, step 3's input: the versions taken, with the sentences to redo (v15-judge.md) in place of the version's sentences that carried them."""
import json,importlib.util
def load(n,f):
    s=importlib.util.spec_from_file_location(n,f); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
Q=load('q','v15-packets.py'); P=Q.P; D=Q.texts(); st=lambda t:t.translate({0x2019:"'",0x2018:"'",0x201c:'"',0x201d:'"'})
CH=json.load(open('v15-changes.json'))  # {text: [seed, [[[version sentences that go], [source sentences that come in their place]], ...]]}
out={}
for k,(n,ch) in CH.items():
    S=[(st(a),b) for a,b in P.sents(D[k])]; W=[(st(a),b) for a,b in P.sents(Q.versions(k)[n]['text'])]; U=[]; i=1; used=0
    while i<=len(W):
        g=next((g for g in ch if g[0][0]==i),None)
        if g: assert g[0]==list(range(i,i+len(g[0]))); U+=[dict(redo=x-1,para=bool(W[i-1][1]) and j==0) for j,x in enumerate(g[1])]; i+=len(g[0]); used+=1
        else: U.append(dict(keep=W[i-1][0],para=W[i-1][1])); i+=1
    assert used==len(ch),k; r=sum('redo' in u for u in U)
    out[k]=dict(seed=n,S=S,units=U); print(k,'seed',n,len(W),'sentences,',r,'of',len(S),'source sentences to redo, %d%%'%round(100*r/len(S)))
json.dump(out,open('v15b-in.json','w'),ensure_ascii=False,indent=1)
