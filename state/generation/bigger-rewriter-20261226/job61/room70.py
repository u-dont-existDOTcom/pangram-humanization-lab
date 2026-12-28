# the twelve new drafts with their own kept points only and 36 words for each: long ones in sections (hb) and whole (hw).   python3 room70.py
import json
import prep24 as p
M=json.load(open('mix67.json')); N={x['id']:x for x in map(json.loads,open('notes65.jsonl'))}; F=json.load(open('fresh60.json')); O={}
for k,x in N.items():
    r=M['ha|fresh|'+k]; M['hb|fresh|'+k]=r
    for n,z in enumerate(r['sections'],1): O['hb|fresh|%s|%d'%(k,n)]=p.head(z['request'],[r['notes'][i-1] for i in z['notes']],'many','many','none',36*len(z['notes']))
    if len(r['sections'])>1:
        M['hw|fresh|'+k]=dict(r,sections=[dict(heading='',request=x['request'],notes=list(range(1,len(r['notes'])+1)))]); O['hw|fresh|%s|1'%k]=p.head(x['request'],r['notes'],'many','many','none',min(1800,36*len(r['notes'])))
    print(k,'draft',len(F[k]['text'].split()),'points',len(r['notes']),'words',36*len(r['notes']),[len(z['notes']) for z in r['sections']])
json.dump(M,open('mix67.json','w'),ensure_ascii=False,indent=1); json.dump(dict(O,_n=8),open('job61/gen70.json','w'),ensure_ascii=False); print(len(O))
