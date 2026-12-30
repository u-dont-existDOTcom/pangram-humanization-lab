# the new places put back into the best versions: oa and ob from the units (field e3), oc from GPT.   python3 place161.py OUT.json
import hashlib, json, sys
O = json.load(open('orders161.json')); U = json.load(open('units161.json')); w = lambda t: len(t.split()); R = {}
for arm in ('oa', 'ob', 'oc'):
    for x in dict.fromkeys(o['id'] for o in O):
        L = [o for o in O if o['id'] == x]; t = json.load(open(L[0]['file']))[L[0]['key']]['text']; n = len(L)
        for i, o in reversed(list(enumerate(L, 1))):
            new = o['oc'] if arm == 'oc' else U['%s|fresh|%s|%d' % (arm, x, i)][0]['e3']; P = [z.strip() for z in o['place'].split('\n') if z.strip()]; H = []
            while P and w(P[0]) < 9 and P[0][-1] not in '.!?': H.append(P.pop(0))   # headings at the beginning stay
            new = '\n\n'.join(H + [new.strip()])
            t = t[:o['start']] + new.strip() + t[o['end']:]
        R['%s|fresh|%s#o' % (arm, x)] = dict(text=t, sha256=hashlib.sha256(t.encode()).hexdigest())
json.dump(R, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0); print({k: w(v['text']) for k, v in R.items()}, sum(w(v['text']) for v in R.values()))
