# the check file of the crossing out of near94's choice; one text a prompt, order mixed so that the two arms aren't read one after the other.   python3 make126.py
import json,random,hashlib
R=json.load(open('units126.json')); K=sorted(R); random.Random(126).shuffle(K); w=lambda t:len(t.split()); O={}
for k in K: t=R[k][0]['raw']; O[k.rsplit('|',1)[0]+'#raw']=dict(text=t,sha256=hashlib.sha256(t.encode()).hexdigest())
json.dump(O,open('checks126.json','w'),ensure_ascii=False,indent=0)
for a in ('hq|','mq|'): print(a,sum(k[:3]==a for k in O),'texts',sum(w(x['text']) for k,x in O.items() if k[:3]==a),'words')
for k,x in O.items(): print(k,w(x['text']),x['text'][:70].replace('\n',' / '),'...',x['text'][-50:].replace('\n',' / '))
