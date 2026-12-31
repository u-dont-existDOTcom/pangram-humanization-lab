import json,sys
O=json.load(open('pack.json')); L=json.load(open('live.json')); lane=sys.argv[1]; only=set(map(int,sys.argv[2].split(','))) if len(sys.argv)>2 else None
for o in O:
    if o['lane']!=lane or only and o['n'] not in only: continue
    print('\n#### %d %s'%(o['n'],o['id'])); print('HIS:',o['his'])
    done=set()
    for r in o['rows']:
        if r['live'] is None: print('  -- not live (before):',r['before'][:400]); continue
        if r['live'] in done: continue
        done.add(r['live']); q=L[lane][r['live']]
        print('  LIVE %d %.2f [%s | %s]: %s'%(q['i'],r['cov'],q['tag'],q['head'][:60],q['t'])); 
        if q['links']: print('     links',[(a,b[:110]) for a,b in q['links']])
