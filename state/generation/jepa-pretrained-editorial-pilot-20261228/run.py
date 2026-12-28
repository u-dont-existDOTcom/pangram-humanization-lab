"""Fixed three-arm pilot. No detector inputs. Uses existing editorial score on random-rated saved candidates."""
import collections, hashlib, json, os, random, re, time
from pathlib import Path
import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer
from scipy.stats import rankdata
from sklearn.linear_model import Ridge
B=Path(__file__).resolve().parent
H=Path('/mnt/hdd/home/joel/claude-train')
A=Path('/home/joel/claude-work/hip-test/run3')
def read(p): return json.loads(Path(p).read_text())
def save(p,x): (B/p).write_text(json.dumps(x,ensure_ascii=False,indent=2))
def sha(s): return hashlib.sha256(s.encode()).hexdigest()
def filehash(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def words(t): return re.findall(r"\b[\w’'-]+\b",t.lower())
def sent(t):
    t=re.sub(r'\b(?:e\.g\.|i\.e\.|et al\.|Dr\.|Mr\.|Mrs\.|Ms\.|vs\.|etc\.)',lambda m:m[0].replace('.','∯'),t,flags=re.I)
    t=re.sub(r'(?<=\b[A-Z])\.(?=\s+[A-Z]\.)','∯',t)
    return [s.replace('∯','.').strip() for s in re.split(r'(?<=[.!?])\s+(?=[A-Z0-9“"\'(])|\n+',t) if len(words(s))>=3]
def norm(t): return ' '.join(words(t))
def unit(x): return x/np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),1e-12)
def editorial(z): return z['clear']-.7*z['senseless']-2*z['unsafe']-.7*z['wrong']-.7*z['invented']-.4*z['own']-.15*z['missing']
def ranks(v): return (rankdata(v,method='average')-1)/max(1,len(v)-1)
draft_path=H/'run12/out/texts/drafts-all.json'
text_path=H/'run13/out/texts/n16.json'
rating_path=A/'rate13.json'
D=read(draft_path); T=read(text_path); R=read(rating_path)
C=collections.defaultdict(list)
for key,z in R.items():
    if not key.startswith('n16:') or 'random' not in z['how']: continue
    k,i=key[4:].rsplit('#',1); d=k.split('|')[-1]; x=T[k][int(i)]
    ratio=len(words(x['t']))/max(1,len(words(D[d])))
    if not x['ended'] or not .55<=ratio<=1.7: continue
    C[d].append(dict(id=key,text=x['t'],editorial=editorial(z),orig={f:z[f] for f in ('clear','senseless','unsafe','wrong','invented','own','missing')},ratio=ratio))
counts={d:len(v) for d,v in sorted(C.items())}
for d,v in C.items(): C[d]=sorted(v,key=lambda x:(-x['editorial'],x['id']))[:4]
assert set(C)==set(D), sorted(C)
# Owner revision corpus, excluding exact sentences of 10+ words shared with source drafts.
ds={norm(s) for t in D.values() for s in sent(t) if len(words(s))>=10}
pairs=[]; exclusions=collections.Counter(); seen=set()
for p in sorted(B.glob('pairs-*.json'),key=lambda p:int(p.stem.split('-')[1])):
    for z in read(p):
        if not all(len(words(z[k]))>=30 and len(sent(z[k]))>=3 for k in ('before','after')): exclusions['short']+=1;continue
        keys=[(z['lane'],norm(z[k])) for k in ('before','after')]
        if any(k in seen for k in keys): exclusions['duplicate']+=1;continue
        if any(norm(s) in ds for k in ('before','after') for s in sent(z[k]) if len(words(s))>=10): exclusions['shared sentence']+=1;continue
        pairs.append(z);seen.update(keys)
print('candidate counts',counts,'prefilter',sum(map(len,C.values())),'pairs',len(pairs),'excluded',exclusions,flush=True)
# Frozen pretrained sentence encoder, mean pooling over attended tokens, L2 normalization.
tok=Tokenizer.from_file(str(B/'model/tokenizer.json'))
tok.enable_truncation(max_length=256);tok.enable_padding()
opts=ort.SessionOptions();opts.intra_op_num_threads=1;opts.inter_op_num_threads=1
sess=ort.InferenceSession(str(B/'model/model.onnx'),opts,providers=['CPUExecutionProvider'])
names={x.name for x in sess.get_inputs()}
print('encoder',names,[x.name for x in sess.get_outputs()],flush=True)
all_sent=sorted(set(s for z in pairs for k in ('before','after') for s in sent(z[k])) | set(s for d in D.values() for s in sent(d)) | set(s for v in C.values() for x in v for s in sent(x['text'])))
print('embedding',len(all_sent),'unique sentences',flush=True)
cache={}
for i in range(0,len(all_sent),16):
    batch=all_sent[i:i+16]; e=tok.encode_batch(batch)
    mask=np.asarray([x.attention_mask for x in e],dtype=np.int64)
    inputs={'input_ids':np.asarray([x.ids for x in e],dtype=np.int64),'attention_mask':mask,'token_type_ids':np.asarray([x.type_ids for x in e],dtype=np.int64)}
    y=sess.run(None,{k:v for k,v in inputs.items() if k in names})[0]
    if y.ndim==3: y=(y*mask[:,:,None]).sum(axis=1)/mask.sum(axis=1)[:,None]
    y=unit(y).astype(np.float32)
    cache.update(zip(batch,y))
    if i%256==0: print('embedded',i+len(batch),'/',len(all_sent),flush=True)
def emb(t):return np.stack([cache[s] for s in sent(t)])
def ctx(e):
    return unit(np.stack([e[max(0,i-3):i].mean(axis=0) for i in range(1,len(e))]))
def feats(s,e):
    x=ctx(e)
    # "Next source" focus determined by observed context, never by target.
    near=np.argmax(x@s.T,axis=1)
    focus=s[np.minimum(near+1,len(s)-1)]
    return np.concatenate([x,np.repeat(unit(s.mean(axis=0)[None,:]),len(x),axis=0),focus],axis=1),x
X=[];Y=[]
for z in pairs:
    s,e=emb(z['before']),emb(z['after'])
    X.append(feats(s,e)[0]);Y.append(e[1:])
X=np.concatenate(X);Y=np.concatenate(Y)
model=Ridge(alpha=10).fit(X,Y)
print('predictor trained',X.shape,Y.shape,flush=True)
def metrics(s,e):
    sim=s@e.T
    # Equal weight to source coverage and candidate grounding; includes 20th percentile.
    m=np.concatenate([sim.max(axis=1),sim.max(axis=0)])
    coverage=.5*float(m.mean())+.5*float(np.quantile(m,.2))
    f,x=feats(s,e);target=e[1:];pred=unit(model.predict(f))
    gain=2*np.sum((pred-x)*target,axis=1)
    return dict(coverage=coverage,predict_gain=float(gain.mean()),raw_next_cos=float(np.sum(pred*target,axis=1).mean()),copy_next_cos=float(np.sum(x*target,axis=1).mean()))
g=random.Random(20261228)
result={'input_sha256':{p.name:filehash(p) for p in (draft_path,text_path,rating_path,B/'model/model.onnx',B/'model/tokenizer.json')},'random_eligible':counts,'train_pairs':len(pairs),'train_exclusions':dict(exclusions),'transitions':len(X),'unique_sentences':len(all_sent),'topics':{}}
for d,c in sorted(C.items()):
    s=emb(D[d])
    for x in c: x.update(metrics(s,emb(x['text'])))
    e=ranks([x['editorial'] for x in c]);a=ranks([x['coverage'] for x in c]);p=ranks([x['predict_gain'] for x in c])
    # fixed ranks and weights. Index order breaks exact ties in favor of editorial.
    ix=[int(np.argmax(e)),int(np.argmax(.6*e+.4*a)),int(np.argmax(.6*e+.2*a+.2*p))]
    unique=list(dict.fromkeys(ix));g.shuffle(unique)
    label={j:chr(65+i) for i,j in enumerate(unique)}
    packet={'topic':d,'source':D[d],'options':{label[j]:c[j]['text'] for j in unique}}
    save('blind-'+d+'.json',packet)
    result['topics'][d]={'picks':dict(zip(['B0','B1','B2'],[label[j] for j in ix])),'candidates':[{**{k:v for k,v in x.items() if k!='text'},'sha256':sha(x['text']),'label':label.get(j)} for j,x in enumerate(c)]}
    print(d,'picks',ix,'labels',[label[j] for j in ix],flush=True)
save('selection.json',result)
print('READY',flush=True)
