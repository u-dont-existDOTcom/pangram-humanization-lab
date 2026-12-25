# the seed rule of the plan, fixed before any text existed: seed 1, unless it didn't end, is outside 70-140% of the source's length, or is over 50% copied; then the next one.  python3 pick.py WRITTEN.json NAME OUT.json
import json, sys
from make_pairs import copied, straight
W=json.load(open(sys.argv[1])); S=json.load(open('gpu/texts.json')); out={}
for k in S:
    for r in sorted((r for r in W if r['text']==k),key=lambda r:r['seed']):
        q=len(r['out'].split())/len(S[k].split()); c=copied(straight(r['out']).lower(),straight(S[k]).lower()); ok=r['ended'] and .7<=q<=1.4 and c<=.5
        print(k,'seed',r['seed'],'ended',r['ended'],'length %.2f'%q,'copied %.2f'%c,'<- taken' if ok and k not in out else '')
        if ok and k not in out: out[k]=dict(seed=r['seed'],text=r['out'],length=round(q,2),copied=c)
json.dump({sys.argv[2]+'-'+k:v['text'] for k,v in out.items() if k in ('N1','N2','N3','N4')},open(sys.argv[3],'w'),ensure_ascii=False,indent=1); json.dump(out,open(sys.argv[3].replace('.json','-all.json'),'w'),ensure_ascii=False,indent=1)
