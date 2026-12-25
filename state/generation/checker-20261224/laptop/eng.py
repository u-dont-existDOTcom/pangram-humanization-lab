import json,urllib.request,re
GEN='http://127.0.0.1:8177'
AB=r'(?<!\bal)(?<!\bvs)(?<!\bDr)(?<!\bSt)(?<!\be\.g)(?<!\bi\.e)(?<!\bNo)(?<!\bapprox)'
def sents(text):
    """list of (sentence, starts_paragraph)"""
    out=[]
    for p in [x.strip() for x in text.strip().split('\n') if x.strip()]:
        parts=re.split(AB+r'(?<=[.?!])["”)]*\s+(?=["“(]?[A-Z0-9])',p)
        # keep closing quotes that the split would drop
        pos=0; seg=[]
        for m in re.finditer(AB+r'[.?!]["”)]*\s+(?=["“(]?[A-Z0-9])',p):
            seg.append(p[pos:m.end()].strip()); pos=m.end()
        seg.append(p[pos:].strip())
        for j,s in enumerate(x for x in seg if x): out.append((s,j==0))
    return out
def join(items):
    t=''
    for s,para in items: t+=('' if not t else '\n' if para else ' ')+s
    return t
def post(url,b,timeout=1800):
    q=urllib.request.Request(url,data=json.dumps(b).encode(),headers={'Content-Type':'application/json'})
    return json.load(urllib.request.urlopen(q,timeout=timeout))
def gen(S,acc,i,T,seed,win=8):
    """rewrite of sentence i: source shown only up to i, target so far given"""
    a=max(0,i-win)
    src=join([(s,p and k>0) for k,(s,p) in enumerate(S[a:i+1])])
    pre=join([(acc[k],S[k][1] and k>a) for k in range(a,i)])
    sep='' if i==a else ('\n' if S[i][1] else ' ')
    p="<source_text>\n%s\n</source_text>\n\n<target_text>\n"%src+pre+sep.rstrip(' ')
    n=int(len(S[i][0].split())*2.6)+40
    b=dict(prompt=p,temperature=T,top_p=0.95,top_k=0,min_p=0.0,repeat_penalty=1.0,samplers=["top_p","temperature"],stop=["</target_text>"],n_predict=n,seed=seed,cache_prompt=True)
    y=post(GEN+'/completion',b)
    return re.sub(r'\s*\n\s*',' ',y['content'].strip()),y.get('stop_type')
