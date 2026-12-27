# among all tries of run 10: few bare lists and commas, and both first detectors not against it
import json,re,collections,sys
from lists import three
H='/mnt/hdd/home/joel/claude-train/run10/out/texts/'; J=lambda f:json.load(open(f)); S=J('t-n14b.json'); E=J('exam.json'); seen={v[0] for v in E.values()}; w=lambda t:max(1,len(t.split())); C=collections.defaultdict(list); T=collections.Counter()
for tag in ('many10','half10'):
    K=J(H+'kept-%s.json'%tag); A=J(H+'w8-%s.json'%tag); B=J(H+'w8n-%s.json'%tag)
    for q,v in K.items():
        a,i=q.rsplit('~',1); r=a.split('|',1)[1]; t=v[0]['t']; x=A['%s#%s'%(a,i)][0]; y=B.get(q+'#0',[None])[0]; n=w(t)/w(S['ms|'+r]); T[r]+=1
        if y is None or not .75<=n<=1.75 or t in seen: continue
        c=t.count(',')/w(t)*100; l=len(three.findall(t))/w(t)*100; C[r].append((l+c/8,x,y,n,c,l,tag+'|'+q,t))
P={}
for r in sorted(T):
    g=sorted(z for z in C[r] if z[1]>-1.5 and z[2]>-.5); print('%-24s kept %3d usable %3d | '%(r[:24],T[r],len(g)),' '.join('%s c%.1f l%.2f w8 %.1f n %.1f x%.2f;'%(z[6].split('|')[0][:4]+z[6].split('~')[1],z[4],z[5],z[1],z[2],z[3]) for z in g[:3]))
    for z in g[:6]: P[z[6]]=dict(text=z[7],commas=z[4],lists=z[5],score=[z[1],z[2]],long=z[3])
json.dump(P,open('/tmp/few.json','w'),ensure_ascii=False); print(len(P))
