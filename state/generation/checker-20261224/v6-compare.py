"""Version 6 against the long texts that passed: how much is copied, sentence by sentence."""
import json,re,difflib,statistics as st,glob
tok=lambda s:re.findall(r"[a-z0-9]+(?:['’-][a-z0-9]+)*",s.lower())
def runs(a,b,n=3):
    a,b=tok(a),tok(b); G={tuple(b[i:i+n]) for i in range(len(b)-n+1)}; m=[0]*len(a)
    for i in range(len(a)-n+1):
        if tuple(a[i:i+n]) in G: m[i:i+n]=[1]*n
    return sum(m)/max(1,len(a))
def longest(a,b):
    a,b=tok(a),tok(b); return difflib.SequenceMatcher(None,a,b,autojunk=False).find_longest_match(0,len(a),0,len(b)).size
def seq(a,b): return difflib.SequenceMatcher(None,tok(a),tok(b),autojunk=False).ratio()
con=lambda t:100*len(re.findall(r"\b\w+['’](?:s|re|ll|ve|d|t|m)\b",t))/len(tok(t))
src={}
for f in ('long.json','fresh.json','v3in.json','v5in.json','v6in.json'):
    x=json.load(open(f)); print(f,type(x).__name__,[ (k,len(str(v))) for k,v in (x.items() if isinstance(x,dict) else enumerate(x))][:20])
    if isinstance(x,dict):
        for k,v in x.items():
            if isinstance(v,str): src[k]=v
out={}
for f in sorted(glob.glob('batch-*.json')):
    for e in json.load(open(f)): out[(f[6:-5],e[0])]=e[1]
print([k for k in out if len(out[k].split())>330]); 
for (f,k),t in out.items():
    if len(t.split())>330:
        s=src.get(k) or src.get(k[:3])
        if s: print(f,k,len(t.split()),'words | in runs of 3+ from the source %d%%, of 5+ %d%% | order kept %.2f | longest run %d | contractions %.1f per 100 (source %.1f)'%(100*runs(t,s),100*runs(t,s,5),seq(t,s),longest(t,s),con(t),con(s)))
        else: print('no source',f,k)
