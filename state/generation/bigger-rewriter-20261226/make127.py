# check files for sets with one text a prompt.   python3 make127.py UNITS.json CHECKS.json
import json,random,hashlib,sys
R=json.load(open(sys.argv[1])); K=sorted(R); random.Random(126).shuffle(K); w=lambda t:len(t.split()); O={}
for k in K: t=R[k][0]['raw']; O[k.rsplit('|',1)[0]+'#raw']=dict(text=t,sha256=hashlib.sha256(t.encode()).hexdigest())
json.dump(O,open(sys.argv[2],'w'),ensure_ascii=False,indent=0); print(sys.argv[2],len(O),'texts',sum(w(x['text']) for x in O.values()),'words, credits about',sum(-(-w(x['text'])//100) for x in O.values()))
