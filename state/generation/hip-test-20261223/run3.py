import json,urllib.request,time
S=json.load(open('inputs3.json'))
def gen(text,seed,T):
    p="<source_text>\n%s\n</source_text>\n\n<target_text>\n"%text.strip()
    b=dict(prompt=p,temperature=T,top_p=0.95,top_k=0,min_p=0.0,typical_p=1.0,repeat_penalty=1.0,presence_penalty=0,frequency_penalty=0,samplers=["top_p","temperature"],stop=["</target_text>"],n_predict=512,seed=seed,cache_prompt=False)
    q=urllib.request.Request('http://127.0.0.1:8177/completion',data=json.dumps(b).encode(),headers={'Content-Type':'application/json'})
    d=json.load(urllib.request.urlopen(q,timeout=1200)); return d['content'].strip(),d.get('stop_type')
J=[(k,0.6,s) for k in ('T26x','T20x','T18x') for s in (1,2)]+[(k,0.8,1) for k in S]
out=[]
for i,(k,T,s) in enumerate(J):
    t=time.time(); y,stop=gen(S[k],9000+i,T); out.append(dict(id=k,sample=s,T=T,seed=9000+i,output=y,stop=stop,words=len(y.split())))
    json.dump(out,open('out3.json','w'),ensure_ascii=False,indent=1); print(k,T,s,stop,len(y.split()),round(time.time()-t),flush=True)
print('DONE')
