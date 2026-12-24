"""Version 6: final texts, picks and the blind second reader's packet. usage: v6-final.py <v6-h.json>"""
import json,sys,random,secrets,hashlib
D=json.load(open('v6in.json'));R=json.load(open(sys.argv[1]));C=json.load(open('v6r2in.json'))['chosen']
V1=json.load(open('v6-versions.json'));V2=json.load(open('v6r2-versions.json'))
def ch(f): return {a[0].strip():int(a[1]) for a in (l.split('|') for l in open(f))}
c1,c2=ch('v6-choices.txt'),ch('v6r2-choices.txt'); picks=[]
for s,e in R.items():
    n,rd,V=(c1[s],1,V1) if c1.get(s) else (c2.get(s,0),2,V2)
    new=V[s][n-1][1] if n else e['src']; assert rd==2 or new==C[s]
    picks.append(dict(id=s,src=e['src'],first=e['so_far'],new=new,pick=n,round=rd if n else 0,group=V[s][n-1][0] if n else 'source',para=e['para']))
json.dump(picks,open('v6-picks.json','w'),ensure_ascii=False,indent=1)
B=[]
for k in ('E09','E07'):
    t=''
    for p in picks:
        if p['id'].startswith(k): t+=('\n\n' if p['para'] and t else ' ' if t else '')+p['new']
    B.append([k,t,hashlib.sha256(t.encode()).hexdigest()]); print(k,len(t.split()),'words');print(t,'\n')
json.dump(B,open('batch-v6.json','w'),ensure_ascii=False,indent=1)
head=json.load(open('v5-second-packet.json'))['second']; head=head[:head.index('=== TEXT')]
head=head.replace('Below are 16 short texts. Each is given whole first, then','Below are 2 texts. Each is given whole first, then').replace('83 in all','%d in all'%len(picks)); assert 'are 2 texts' in head and '71 in all' in head
salt=secrets.token_hex(8);rng=random.Random(salt);X={p['id']:rng.choice(['new','first']) for p in picks};b=[]
for k in ('E09','E07'):
    q='=== TEXT %s ===\n%s\n'%(k,D[k])
    for p in picks:
        if p['id'].startswith(k):
            x=X[p['id']];y='first' if x=='new' else 'new'; q+='\n--- %s\nOriginal: %s\nX: %s\nY: %s\n'%(p['id'],p['src'],p[x],p[y])
    b.append(q)
json.dump({'second':head+'\n\n'.join(b)},open('v6-second-packet.json','w'),ensure_ascii=False,indent=1)
o=json.dumps({'salt':salt,'X_is':X},indent=1);open('/tmp/w/v6-second-order.json','w').write(o);open('v6-second-order.sha256','w').write(hashlib.sha256(o.encode()).hexdigest()+'\n')
