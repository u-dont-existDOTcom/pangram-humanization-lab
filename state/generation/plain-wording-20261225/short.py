# the four ordinary ChatGPT texts, two paragraphs at a time (a last single one joins the pair before it), variant A, one try each at 1.0, nothing chosen
import json,urllib.request,time
d=json.load(open('long15.json')); R={}
for k in ('N1','N4','N2','N3'):
    P=[p.strip() for p in (d[k] if isinstance(d[k],str) else d[k].get('text')).replace('’',"'").split('\n') if p.strip()]
    C=[P[i:i+2] for i in range(0,len(P),2)]
    if len(C)>1 and len(C[-1])==1: C[-2]+=C.pop()
    O=[]
    for n,c in enumerate(C):
        t='\n\n'.join(c); b=dict(prompt='<source_text>\n%s\n</source_text>\n\n<target_text>\n'%t,temperature=1.0,top_p=.95,top_k=0,min_p=0,n_predict=int(len(t.split())*2.6)+80,stop=['</target_text>'],seed=1); t0=time.time()
        a=json.load(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8179/completion',json.dumps(b).encode(),{'Content-Type':'application/json'}),timeout=900)); O.append(a['content'].strip()); print(k,n,len(t.split()),len(O[-1].split()),a.get('stop_type'),'%ds'%(time.time()-t0),flush=True)
    R[k]=dict(source=['\n\n'.join(c) for c in C],out=O); json.dump(R,open('plain/short.json','w'),ensure_ascii=False,indent=1)
print('SHORT DONE',flush=True)
