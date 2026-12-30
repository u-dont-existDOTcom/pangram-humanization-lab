# H06: the same words in another order.   python3 order166.py checks166.json
import hashlib, json, re, sys
t = json.load(open('checks165.json')); O = [o for o in json.load(open('orders161.json')) if o['id'] == 'H06'][0]; b = json.load(open(O['file']))[O['key']]['text']
P = [p.strip() for p in re.split(r'\n\s*\n', b) if p.strip()]; f = lambda s: [p for p in P if p.startswith(s)][0]
big = f('The biggest consumers'); a, c = big.split(' However there are quite a few'); c = 'However there are quite a few' + c
led, wash, meal, therm, filt, show, temp, cons, care, fri, seal, garage = map(f, ('Replace your', 'Wash at', 'If you only need', 'If you have electric heating', 'Clean the filters', 'If you have an electric water heater, take', 'If you have an electric water heater with', 'Check your console', 'Just be careful', 'Keep your ref', 'Make sure your fridge', 'If you do not really'))
place = [wash, meal, therm, filt, show]; i = P.index(big); head = P[:i]; tail = P[P.index(garage) + 1:]; R = {}
V = {'bulbs after the place': head + [big] + place + [led, temp, cons, care, fri, seal, garage] + tail,
     'place after the fridge': head + [big, led, temp, cons, care, fri, seal, garage] + place + tail,
     'biggest first': head + [a, therm, filt, show, temp, wash, meal, c, led, cons, care, fri, seal, garage] + tail,
     'spread by room': head + [a, therm, filt, c, led, cons, care, meal, fri, seal, garage, show, temp, wash] + tail,
     'place just before the end': head + [big, led, temp, cons, care, fri, seal, garage] + tail[:-1] + place + tail[-1:]}
key = lambda L: sorted(' '.join(L).split())
for k, L in V.items():
    assert key(L) == key(P), k; x = '\n\n'.join(L); R['H06|' + k] = dict(text=x, sha256=hashlib.sha256(x.encode()).hexdigest())
json.dump(R, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0); print({k: len(v['text'].split()) for k, v in R.items()})
