import json,statistics as s,collections,sys
d=json.load(open('/mnt/hdd/home/joel/claude-train/run1/texts/diag-%s.json'%(sys.argv[1] if len(sys.argv)>1 else 'a'))); O=d['odd']; g=collections.defaultdict(list)
for k,v in O.items():
    p=k.split('|'); g[p[0] if p[0] in('human','luna') else 'on kept-apart' if p[0] in 'ab' and len(p)==2 else p[-1] if p[0] in 'ab' else k].append(v)
for k,L in g.items(): print('%-34s n %2d surprise %.2f (%.2f-%.2f) minus expected %+.2f first guess %.2f'%(k,len(L),s.mean(x['surprise'] for x in L),min(x['surprise'] for x in L),max(x['surprise'] for x in L),s.mean(x['surprise']-x['expected'] for x in L),s.mean(x['first'] for x in L)))
