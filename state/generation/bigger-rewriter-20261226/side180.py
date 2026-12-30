# M10 turned in a place without any change in it: the changes before it taken back, or those after it.   python3 side180.py checks183.json
import json, sys
from pt170 import h
S = json.load(open('state180.json')); t0 = S['M10']['v'][-1]['text']; L = [x for v in S['M10']['v'][1:] for x in v['log'] if not x.get('back')]; R = {}
at = t0.index('For', 2700) if False else 2790; end = 4000
for name, side in (('before back', lambda p: p < at), ('after back', lambda p: p > end)):
    t = t0; n = 0
    for x in reversed(L):
        if x['new'] and t0.count(x['new']) == 1 and side(t0.index(x['new'])) and t.count(x['new']) == 1: t = t.replace(x['new'], x['old']); n += 1
    R['side|M10 ' + name] = h(t); print(name, n, 'of', len(L), len(t.split()))
json.dump(R, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0); json.dump({k: v['text'] for k, v in R.items()}, open('side180.json', 'w'), ensure_ascii=False); print(repr(t0[2650:2800]), '...', repr(t0[3850:4050]))
