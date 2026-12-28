import json,sys,collections,random,statistics as st,concurrent.futures as cf
sys.argv=['x','rate','gen70','none.json']; import rate33 as r
F=json.load(open('fresh60.json')); C=json.load(open('checks111.json')); C.update(json.load(open('checks112.json'))); r.D.update({'fresh|'+k:x['text'] for k,x in F.items()}); V=collections.defaultdict(list)
for k,x in C.items(): V['fresh|'+k[-3:]].append((k,x['text']))
g=random.Random(2); O=collections.defaultdict(list)
with cf.ThreadPoolExecutor(8) as ex:
    for z in ex.map(r.one,[(i,g.sample(v,len(v))) for i,v in V.items() for _ in range(3)]): [O[k.split(':')[0]].append(x) for k,x in z.items()]
for a,L in O.items(): print(a,len(L),' '.join('%s %.1f'%(q,st.mean(x[q] for x in L)) for q in r.f+('words',)))
