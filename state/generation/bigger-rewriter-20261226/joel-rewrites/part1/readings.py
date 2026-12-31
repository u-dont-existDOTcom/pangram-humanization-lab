import json,re,sys
C={}
for n in ('266','267','268'): C.update({(k,v['sha256']):v for k,v in json.load(open('/home/claude/lab27/state/generation/bigger-rewriter-20261226/checks%s.json'%n)).items()})
now=json.load(open('checks.json')); R={}
def val(w):
    p=h=0
    for s in w.split():
        m=re.match(r'(\d+)([HA])',s); e=int(m[1]); h+=(e-p)*(m[2]=='H'); p=e
    return round(100*h/p)
for f in sys.argv[1:]:
    for l in open(f):
        if not l.strip(): continue
        k,words,u,w=l.strip().rsplit(' ',3); w=w.replace(',',' '); v=val(w); R[now[k]['sha256']]=['Human Written' if v==100 else 'Mixed',v,int(words),w,'/'+u]
S={v['sha256']:v for v in json.load(open('/home/claude/lab27/state/generation/bigger-rewriter-20261226/checks269.json')).values()}
for l in open('r269.txt'):
    if not l.strip(): continue
    k,words,u,w=l.strip().rsplit(' ',3); w=w.replace(',',' '); v=val(w); e=['Human Written' if v==100 else 'Mixed',v,int(words),w,'/'+u]
    if k.startswith('bad-trips'): R[now['bad-trips|112-115|5']['sha256']]=e
    if k.startswith('neuro|114'): R[json.load(open('/home/claude/lab27/state/generation/bigger-rewriter-20261226/checks269.json'))[k]['sha256']]=e
json.dump(R,open('readings.json','w'),ensure_ascii=False,indent=0); print(len(R),'of',len(now),[k for k,v in now.items() if v['sha256'] not in R and len(v['text'].split())>=50][:60])
