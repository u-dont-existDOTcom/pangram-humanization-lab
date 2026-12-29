# where the AI readings lie: by place in the text, in the part, and by whether a paragraph was revised.   python3 where97.py
import base64,zlib,json,re,collections
B=open('win97.b64').read().strip(); s=zlib.decompress(base64.b64decode(B)).decode().replace('\n',''); W,i=json.JSONDecoder().raw_decode(s); W.update(json.loads(s[i:])); M=json.load(open('mix67.json')); w=lambda t:len(t.split())
par=lambda t:[x.strip() for x in re.split(r'\n\s*\n',t.strip()) if x.strip()]
def labels(s):
    p=0; L=[]
    for z in s.split(): m=re.match(r'(\d+)([HA])',z); L.append((p,int(m[1]),m[2])); p=int(m[1])
    return L
def show(name,rows): print(name,{k:'%.0f%% of %d'%(100*v[0]/v[1],v[1]) for k,v in sorted(rows.items()) if v[1]>250})
for n,U,f,raw in (('113','units90-big.json','raw','raw'),('114','units90-big.json','e3','raw'),('116','units97.json','e3','raw')):
    R=json.load(open(U)); C=json.load(open('checks%s.json'%n)); doc=collections.defaultdict(lambda:[0,0]); fifth=collections.defaultdict(lambda:[0,0]); inpart=collections.defaultdict(lambda:[0,0]); rev=collections.defaultdict(lambda:[0,0]); ln=collections.defaultdict(lambda:[0,0]); pn=collections.defaultdict(lambda:[0,0])
    for k,x in C.items():
        q=k.split('#')[0]; d=q.split('|')[2]; t=x['text']; L=labels(W[n][d]); A=lambda c:next((l for a,e,l in L if a<=c<e),'H')=='A'; H=set(); old=set()
        for kk,v in R.items():
            if kk.startswith(q+'|'): old|=set(par(v[0][raw]))
        H=set(z['heading'] for z in M[q]['sections'])|set(M[q].get('parts',[])); pos=0; N=w(t); at=0; since=0; part=0; steps=par(t)
        for y in steps:
            i=t.find(y,at); at=i+len(y)
            if y in H: since=0; part+=1
            for m in re.finditer(r'\S+',y):
                z=A(i+m.start()); doc[pos//200*200][0]+=z; doc[pos//200*200][1]+=1; fifth[int(5*pos/N)][0]+=z; fifth[int(5*pos/N)][1]+=1; inpart[min(since//100*100,900)][0]+=z; inpart[min(since//100*100,900)][1]+=1; rev['as written' if y in old else 'revised'][0]+=z; rev['as written' if y in old else 'revised'][1]+=1; b='%03d'%min(w(y)//25*25,150); ln[b][0]+=z; ln[b][1]+=1; pn[part][0]+=z; pn[part][1]+=1; pos+=1; since+=1
    print('=====',n); show('place in text',doc); show('fifth of text',fifth); show('words since the part began',inpart); show('paragraph',rev); show('paragraph length',ln); show('part',pn)
