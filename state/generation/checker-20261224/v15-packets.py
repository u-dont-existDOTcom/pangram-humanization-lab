"""Version 15, steps 2 and 3: leave out near-copies, then one packet a text for the judge, as in version 14.
usage: v15-packets.py K5a   (its versions are in v13-real.json and v14-real.json)
       v15-packets.py N1 N2 N3 N4   (v15-real.json, the laptop's v15-h.json)"""
import json,sys,random,hashlib,importlib.util
def load(n,f):
    s=importlib.util.spec_from_file_location(n,f); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
P=load('p','v14-packets.py'); LIMIT=.50; NUM=dict(zip(range(3,9),'three four five six seven eight'.split()))
def texts():
    D={k:v for k,v in json.load(open('long13.json')).items() if k=='K5a'}; D.update(json.load(open('long15.json'))); return D
def versions(k):
    V=json.load(open('v13-real.json')); V.update(json.load(open('v14-real.json')))
    if k!='K5a': V=json.load(open('v15-real.json'))
    return {n:V['W%d-%s'%(n,k)] for n in range(1,9)}
def head(n):
    h=P.HEAD
    for a,b in (('After it come eight rewrites of the whole text, A to H,','After it come %s rewrites of the whole text, A to %s,'%(NUM[n],'ABCDEFGH'[n-1])),('Do this fully for all eight;','Do this fully for all %s;'%NUM[n]),('Give a total line for all eight,','Give a total line for all %s,'%NUM[n])):
        assert h.count(a)==1,a; h=h.replace(a,b)
    return h
if __name__=='__main__':
    c=load('c','v14-copy.py'); D=texts(); tag='-'.join(sys.argv[1:]) if len(sys.argv)<3 else 'N'; out={}; order={}; log={}
    for k in sys.argv[1:]:
        V=versions(k); log[k]={n:dict(copied=round(c.share(D[k],v['text'],6),2),words=len(v['text'].split()),stop=v['stop']) for n,v in V.items()}
        ok=[n for n in V if log[k][n]['copied']<=LIMIT and V[n]['stop']=='word']; print(k,'copied:',{n:log[k][n]['copied'] for n in V},'left in:',ok)
        if len(ok)<3: print('  fewer than three: eight more seeds'); continue
        random.SystemRandom().shuffle(ok); order[k]=dict(zip('ABCDEFGH',ok))
        b=head(len(ok))+'\n=== ORIGINAL ===\n'+'\n'.join('S%d. %s'%(i+1,s) for i,(s,_) in enumerate(P.sents(D[k])))+'\n'
        for L,n in order[k].items(): b+='\n=== REWRITE %s ===\n'%L+'\n'.join('%s%d. %s'%(L,i+1,s) for i,(s,_) in enumerate(P.sents(V[n]['text'])))+'\n'
        out['v15-'+k]=b
    json.dump(out,open('v15-judge-packets-%s.json'%tag,'w'),ensure_ascii=False,indent=1); json.dump(log,open('v15-copied-%s.json'%tag,'w'),indent=1)
    o=json.dumps(order); open('/tmp/v15-order-%s.json'%tag,'w').write(o); open('v15-order-%s.sha256'%tag,'w').write(hashlib.sha256(o.encode()).hexdigest()+'\n'); print({k:len(v.split()) for k,v in out.items()})
