# how several versions of the same drafts read: Haiku, three readings, versions mixed.   python3 rate122.py NAME=checks.json ...
import json,sys,collections,random,statistics as st,concurrent.futures as cf
A=[x.split('=') for x in sys.argv[1:]]; sys.argv=['x','rate','gen70','none.json']; import rate33 as r
F=json.load(open('fresh60.json')); r.D.update({'fresh|'+k:x['text'] for k,x in F.items()}); r.D.update({'fresh|'+k.split('|')[2]:x['text'] for k,x in json.load(open('drafts126.json')).items()}); V=collections.defaultdict(list)
for n,f in A:
    for k,x in json.load(open(f)).items(): d=k.split('#')[0].split('|')[2]; V['fresh|'+d].append((n+'|'+k,x['text']))
g=random.Random(2); O=collections.defaultdict(list)
with cf.ThreadPoolExecutor(8) as ex:
    for z in ex.map(r.one,[(i,g.sample(v,len(v))[j:j+4]) for i,v in V.items() for _ in range(3) for j in range(0,len(v),4)]): [O[k.split('|')[0]].append(x) for k,x in z.items()]
for a,L in O.items(): print(a,len(L),' '.join('%s %.1f'%(q,st.mean(x[q] for x in L)) for q in r.f+('words',)))
