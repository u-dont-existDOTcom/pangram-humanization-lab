# puts the chosen small changes back into the six texts, paragraph by paragraph
import json,re,hashlib
S=json.load(open('c90/small148-state.json')); V=json.load(open('checks148.json')); B=json.load(open('base147.json')); par=lambda t:[x for x in re.split(r'\n\s*\n',t.strip()) if x.strip()]
ch={'H06|1':'wall','H07|2':'g3','H07|1':'wall','H09|1':'g1','H10|1':'g2','K02|2':'g1','K02|1':'gall','K10|3':'gall','K10|2':'gall','K10|1':'gall'}; R={}
for d in ('H06','H07','H09','H10','K02','K10'):
    k=next(x for x in B if '|%s#'%d in x); t=t0=B[k]['text']; c=m=0
    for j in [x for x in ch if x.startswith(d)]:
        old=S[j]['paras']; new=par(V[j+'#'+ch[j]]['text'])
        if len(new)!=len(old): print(d,j,'other number of paragraphs',len(old),len(new)); continue
        for o,n in zip(old,new):
            if o==n: continue
            if t.count(o)==1: t=t.replace(o,n); c+=1
            else: m+=1
    R['hb|fresh|%s#small'%d]=dict(text=t,sha256=hashlib.sha256(t.encode()).hexdigest()); print(d,len(t0.split()),len(t.split()),'changed',c,'not found',m)
json.dump(R,open('checks149.json','w'),ensure_ascii=False,indent=0)
