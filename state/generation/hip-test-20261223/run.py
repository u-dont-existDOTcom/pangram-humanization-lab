import json,urllib.request,time,sys
S=json.load(open('inputs.json')); R=5
def gen(text,seed):
    p="<source_text>\n%s\n</source_text>\n\n<target_text>\n"%text.strip()
    b=dict(prompt=p,temperature=1.0,top_p=0.95,top_k=0,min_p=0.0,typical_p=1.0,repeat_penalty=1.0,presence_penalty=0,frequency_penalty=0,samplers=["top_p","temperature"],stop=["</target_text>"],n_predict=512,seed=seed,cache_prompt=False)
    q=urllib.request.Request('http://127.0.0.1:8177/completion',data=json.dumps(b).encode(),headers={'Content-Type':'application/json'})
    d=json.load(urllib.request.urlopen(q,timeout=1200)); return d['content'].strip(),d.get('stop_type'),d.get('timings',{}).get('predicted_per_second')
out=[];cur=dict(S)
for r in range(1,R+1):
    for i,k in enumerate(S):
        t=time.time(); y,stop,ts=gen(cur[k],1000*r+i); out.append(dict(id=k,round=r,seed=1000*r+i,input=cur[k],output=y,stop=stop,words=len(y.split()),secs=round(time.time()-t,1),tps=ts)); cur[k]=y
        json.dump(out,open('out.json','w'),ensure_ascii=False,indent=1); print(r,k,stop,len(y.split()),round(time.time()-t),flush=True)
print('DONE')
