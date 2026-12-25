# train.jsonl from the finished pairs: good ones only, quotations untouched, the same straight quotation marks on the human side, both kinds on the AI side; 60 whole pairs kept apart
import collections, json, random, re, hashlib
from run_pairs import good, z
from make_pairs import straight
P=[json.loads(l) for l in open('pairs.jsonl')]; st=collections.Counter(all=len(P)); K=[]
norm=lambda t:re.sub(r'[^a-z0-9 ]','',straight(t).lower())
for p in P:
    if not good(p): st['not good']+=1; continue
    q=[x for x in re.findall(r'"([^"]{25,600})"',straight(p['human'])) if len(x.split())>=6]; a=re.sub(r'\s+',' ',norm(p['ai']))
    if any(re.sub(r'\s+',' ',norm(x)).strip() not in a for x in q): st['a quotation was reworded']+=1; continue
    K.append(p)
r=random.Random(20261225); r.shuffle(K); H,T=K[:60],K[60:]
for i,p in enumerate(T): p['ai']=straight(p['ai']) if i%2 else p['ai']
for f,L in (('gpu/train.jsonl',T),('kept-apart.jsonl',H)): open(f,'w').write(''.join(json.dumps(dict(id=p['id'],ai=p['ai'],human=p['human']),ensure_ascii=False)+'\n' for p in L))
print(dict(st),'train',len(T),'words human',sum(p['words'] for p in T),'kinds',dict(collections.Counter(p['kind'] for p in T)),'no difference left',sum(z(p['check'])==0 for p in T))
print('sha256',hashlib.sha256(open('gpu/train.jsonl','rb').read()).hexdigest())
d={}
for f,ks in (('long15',('N1','N2','N3','N4')),('long13',('K2b','K5a')),('long12',('E09','E07'))): x=json.load(open('../repo/state/generation/checker-20261224/%s.json'%f)); d.update({k:x[k] for k in ks})
json.dump(d,open('gpu/texts.json','w'),ensure_ascii=False)
