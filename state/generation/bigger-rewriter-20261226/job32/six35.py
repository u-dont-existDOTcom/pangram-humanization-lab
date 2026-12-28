import json,re,sys,statistics as st
O=json.load(open('/mnt/hdd/home/joel/claude-train/run32/out/texts/%s.json'%sys.argv[1])); M=json.load(open(sys.argv[2]))
def six(t,src):
    a=re.findall(r"[\w'’]+",t.lower()); b=re.findall(r"[\w'’]+",src.lower()); S={tuple(b[i:i+6]) for i in range(len(b)-5)}; c=[False]*len(a)
    for i in range(len(a)-5):
        if tuple(a[i:i+6]) in S: c[i:i+6]=[True]*6
    return sum(c)/max(1,len(a))
src=lambda i: '\n'.join(x if isinstance(x,str) else x['note'] for x in (M[i] if isinstance(M[i],list) else M[i]['plan']))
for a in sorted({k.split('|')[0] for k in O}):
    L=[(six(x['t'],src(k.split('|',1)[1])),len(x['t'].split()),x['ended']) for k,v in O.items() if k.startswith(a+'|') for x in v[:6]]; print(a,'in six-word runs of the notes %.0f%%'%(100*st.mean(l[0] for l in L)),'words %.0f'%st.mean(l[1] for l in L),'finished %.0f%%'%(100*st.mean(l[2] for l in L)))
