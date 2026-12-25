# version A on the ten sections of 23 December, one version per setting, seed 1; nothing chosen
import json,urllib.request,time,sys
S=json.load(open('ten/sources.json')); out='ten/a.json'; R={}
for temp in (1.0,0.8,0.6):
    for k,t in S.items():
        t0=time.time(); b=dict(prompt='<source_text>\n%s\n</source_text>\n\n<target_text>\n'%t.strip(),temperature=temp,top_p=.95,top_k=0,min_p=0,n_predict=int(len(t.split())*2.6)+80,stop=['</target_text>'],seed=1)
        a=json.load(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8179/completion',json.dumps(b).encode(),{'Content-Type':'application/json'}),timeout=900)); R['%s@%.1f'%(k,temp)]=dict(out=a['content'].strip(),stop=a.get('stop_type')); json.dump(R,open(out,'w'),ensure_ascii=False,indent=1); print(k,temp,len(t.split()),len(a['content'].split()),a.get('stop_type'),'%ds'%(time.time()-t0),flush=True)
print('TEN DONE',flush=True)
