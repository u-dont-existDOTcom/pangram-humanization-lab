# claims compared between each source and its rewrite: missing, added, changed, by the small checker, the same for every rewriter
import json, sys, concurrent.futures as cf, ai
from make_pairs import check, copied, straight
S={k:v for k,v in json.load(open('diag/in.json'))['write'].items()}; T='/mnt/hdd/home/joel/claude-train/run1/texts/diag-%s.json'
for name in sys.argv[1:]:
    d=json.load(open(T%name))['texts']; p=name[0]; ids=[k for k in S if p+'|'+k in d]
    with cf.ThreadPoolExecutor(10) as ex: C=list(ex.map(lambda k:check('gpt-6-luna',S[k],d[p+'|'+k]),ids))
    json.dump(dict(zip(ids,C)),open('claims-%s.json'%name,'w'),ensure_ascii=False,indent=1); n=[sum(map(len,c.values())) for c in C if c]
    print(name,'texts',len(n),'differences in all',sum(n),'missing',sum(len(c['missing']) for c in C if c),'added',sum(len(c['added']) for c in C if c),'changed',sum(len(c['changed']) for c in C if c),'each',n,'length',round(sum(len(d[p+'|'+k].split()) for k in ids)/sum(len(S[k].split()) for k in ids),2),'copied',round(sum(copied(straight(d[p+'|'+k]),straight(S[k])) for k in ids)/len(ids),2))
print('spent $%.3f'%ai.spent())
