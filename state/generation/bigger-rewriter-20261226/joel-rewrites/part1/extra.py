# what the live paragraph has that the version he rewrote didn't have (sentences), and the other way round
import json,re,html,sys
n=lambda s:re.sub(r'\W+',' ',html.unescape(s).lower().replace('’','').replace("'",'').replace('‘','')).strip()
g=lambda s,k=3:set(zip(*[n(s).split()[j:] for j in range(k)]))
O=json.load(open('pack.json')); L=json.load(open('live.json')); S=lambda t:[x for x in re.split(r'(?<=[.!?:;])["”)]*\s+',t) if len(x.split())>2]
lanes=sys.argv[1:] 
for o in O:
    if lanes and o['lane'] not in lanes: continue
    B=g(o['before']); out=[]; done=set()
    for r in o['rows']:
        if r['live'] is None or r['live'] in done: continue
        done.add(r['live']); q=L[o['lane']][r['live']]
        for s in S(q['t']):
            x=g(s); c=len(x&B)/max(1,len(x))
            if c<.6: out.append('   live only (%.0f%%): %s'%(100*c,s))
    LV=set().union(*[g(L[o['lane']][i]['t']) for i in done]) if done else set()
    for s in S(o['before']):
        x=g(s); c=len(x&LV)/max(1,len(x))
        if c<.6: out.append('   before only (%.0f%%): %s'%(100*c,s))
    if out: print('##',o['n'],o['id']); print('\n'.join(out))
