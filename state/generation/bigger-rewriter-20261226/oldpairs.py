import json,glob,re,statistics as st,os
g=lambda t,n:[tuple(x[i:i+n]) for x in [re.findall(r"[a-z']+",t.lower().replace('’',"'"))] for i in range(len(x)-n+1)]
def sh(t,s,n=3): G=g(t,n); q=set(g(s,n)); return sum(x in q for x in G)/max(1,len(G))
w=lambda t:len(t.split())
for f in sorted(glob.glob('*.jsonl')+glob.glob('job*/*.jsonl')+glob.glob('/mnt/hdd/home/joel/claude-train/*/*.jsonl')+glob.glob('/mnt/hdd/home/joel/claude-train/*/out/texts/*.jsonl')):
    try:
        L=[json.loads(l) for i,l in zip(range(400),open(f))]; k=list(L[0]); tot=sum(1 for _ in open(f))
    except Exception as e: continue
    s=next((a for a in ('ai','prompt','input','src','draft','machine') if a in k),None); t=next((a for a in ('human','text','target','out') if a in k and a!=s),None)
    line=''
    if s and t and isinstance(L[0][s],str):
        P=[(x[s],x[t]) for x in L if isinstance(x.get(s),str) and isinstance(x.get(t),str) and w(x[t])>60]
        if P: line='%s->%s words %.0f | human wording found in the machine side: 3 in a row %.2f, single %.2f'%(s,t,st.mean(w(b) for a,b in P),st.mean(sh(b,a) for a,b in P),st.mean(sh(b,a,1) for a,b in P))
    print(f.replace('/mnt/hdd/home/joel/claude-train/','T/'),tot,k[:9],line)
