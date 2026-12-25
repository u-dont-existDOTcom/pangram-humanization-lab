# short.py lost paragraphs 5 and 6 of N1 and N4 (a list was changed in the wrong place): this writes those two passages, same setting, same seed
import json,urllib.request
d=json.load(open('long15.json')); R={}
for k in ('N1','N4'):
    P=[p.strip() for p in (d[k] if isinstance(d[k],str) else d[k].get('text')).replace('’',"'").split('\n') if p.strip()]; t='\n\n'.join(P[4:6])
    b=dict(prompt='<source_text>\n%s\n</source_text>\n\n<target_text>\n'%t,temperature=1.0,top_p=.95,top_k=0,min_p=0,n_predict=int(len(t.split())*2.6)+80,stop=['</target_text>'],seed=1)
    a=json.load(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8179/completion',json.dumps(b).encode(),{'Content-Type':'application/json'}),timeout=900)); R[k]=dict(source=t,out=a['content'].strip()); json.dump(R,open('plain/short2.json','w'),ensure_ascii=False,indent=1); print(k,len(P),len(t.split()),len(R[k]['out'].split()),flush=True)
print('MISSING DONE',flush=True)
