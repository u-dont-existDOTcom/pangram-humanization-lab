"""Source wording (share of words in runs of 3+ and 6+) against Pangram 4.2's reading for every text of versions 1 to 14 whose source is on file. No checks spent."""
import json,importlib.util
s=importlib.util.spec_from_file_location('c','v14-copy.py'); c=importlib.util.module_from_spec(s); s.loader.exec_module(c)
L=lambda f:json.load(open(f)); R=L('results.json')
S=dict(L('fresh.json')); S.update(L('v3in.json')); S.update(L('long13.json')); per={'8':L('fresh.json'),'9':L('long9.json'),'10':L('long10.json'),'11':L('long11.json'),'12':L('long12.json')}; S.update(L('v6in.json'))
B={'version2':'v2','version21':'v21a v21b','version3':'v3','version4':'v4','version5':'v5','version6':'v6','version7':'v7','version8':'v8','version9':'v9','version10':'v10','version11':'v11','version12':'v12','version13':'v13','version14':'v14'}
rows=[]
for v,fs in B.items():
    T={}
    for f in fs.split(): T.update({b[0]:b[1] for b in L('batch-%s.json'%f)})
    rd={x[0]:x[1] for x in R.get(v,[])}
    if v=='version14': rd={k:('Human' if r['fraction_ai']<.005 else '%d%% AI'%round(100*r['fraction_ai'])) for k,r in L('v14-readings.json').items()}
    for n,t in T.items():
        k=n.split('-')[-1]; src=per.get(v[7:],S).get(k,S.get(k))
        if n in rd and src: rows.append((c.share(src,t,6),c.share(src,t,3),len(t.split()),v[7:],n,rd[n]))
rows.sort()
for lo,hi,name in ((250,9999,'250 words and up'),(0,250,'shorter')):
    print('\n'+name+'\n6+    3+   words version text reading')
    for a,b,w,v,n,r in rows:
        if lo<=w<hi: print('%.2f  %.2f  %4d  v%-3s %-8s %s'%(a,b,w,v,n,r))
