# builds long13.json for version 13 from wave 21's texts: titles, date lines, headings (not a FAQ's questions), a letter's greeting and close, and lists of figures are out; quotes straight; nothing else changes
import json,re
B=dict(json.load(open('../locked-test-wave21-20261223/web-batch-1.json')))
KEEPQ=('K10a','K10b'); CUT={'K9a':'Technical specifications','K9b':'Technical figures'}
out={}
for k in ('K2a','K2b','K4a','K5a','K7b','K8a','K9a','K9b','K10a','K10b'):
    t=B[k]
    if k in CUT: assert CUT[k] in t; t=t[:t.index(CUT[k])]
    keep=[]
    for l in t.split('\n'):
        l=l.strip()
        if not l: continue
        if l in ('Dear Madam,','Yours faithfully,','The department'): continue
        if re.search(r'[.!:)]["\')]?$',l) or (l.endswith('?') and k in KEEPQ): keep.append(l)
        elif len(l.split())>14: keep.append(l)
        else: print(k,'out:',l)
    out[k]='\n\n'.join(keep).translate({0x2019:"'",0x2018:"'",0x201c:'"',0x201d:'"'})
    print(k,len(out[k].split()),'words')
json.dump(out,open('long13.json','w'),ensure_ascii=False,indent=1)
