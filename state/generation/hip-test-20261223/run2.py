import json,urllib.request,time
S=json.load(open('inputs.json'))
def gen(text,seed,T):
    p="<source_text>\n%s\n</source_text>\n\n<target_text>\n"%text.strip()
    b=dict(prompt=p,temperature=T,top_p=0.95,top_k=0,min_p=0.0,typical_p=1.0,repeat_penalty=1.0,presence_penalty=0,frequency_penalty=0,samplers=["top_p","temperature"],stop=["</target_text>"],n_predict=512,seed=seed,cache_prompt=False)
    q=urllib.request.Request('http://127.0.0.1:8177/completion',data=json.dumps(b).encode(),headers={'Content-Type':'application/json'})
    d=json.load(urllib.request.urlopen(q,timeout=1200)); return d['content'].strip(),d.get('stop_type')
out=[]
for n,T in enumerate([0.6,1.0,0.6,1.0,1.0],1):
    for i,k in enumerate(S):
        t=time.time(); y,stop=gen(S[k],7000*n+i,T); out.append(dict(id=k,sample=n,T=T,seed=7000*n+i,output=y,stop=stop,words=len(y.split()),secs=round(time.time()-t,1)))
        json.dump(out,open('out2.json','w'),ensure_ascii=False,indent=1); print(n,k,stop,len(y.split()),round(time.time()-t),flush=True)
print('DONE')
