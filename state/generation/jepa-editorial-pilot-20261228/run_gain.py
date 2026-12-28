import glob,json,re,hashlib,os,collections,itertools,math
from pathlib import Path
import numpy as np
from scipy.sparse import hstack,csr_matrix
from scipy.stats import spearmanr
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import Ridge,LogisticRegression
from sklearn.preprocessing import normalize,StandardScaler
from functools import lru_cache
BASE=Path(__file__).resolve().parent
SEED=7913
def read(p):return json.loads((BASE/p).read_text())
def words(t):return re.findall(r"\b[\w’'-]+\b",t.lower())
def sent(t):
    # Preserve explicit line breaks and avoid splitting common initials/honorifics, decimal numbers.
    t=re.sub(r'\b(?:e\.g\.|i\.e\.|et al\.|Dr\.|Mr\.|Mrs\.|Ms\.|vs\.|etc\.)',lambda m:m[0].replace('.','∯'),t,flags=re.I)
    t=re.sub(r'(?<=\b[A-Z])\.(?=\s+[A-Z]\.)','∯',t)
    ss=re.split(r'(?<=[.!?])\s+(?=[A-Z0-9“"\'(])|\n+',t)
    return [s.replace('∯','.').strip() for s in ss if len(words(s))>=3]
def normtext(t):return ' '.join(words(t))
def eligible(z):return all(len(words(z[k]))>=30 and len(sent(z[k]))>=3 for k in ['before','after'])
raw=sorted([z for p in sorted(BASE.glob('pairs-*.json')) for z in json.loads(p.read_text())],key=lambda z:z['row'])
P=[];seen=set();excluded=collections.Counter()
for z in raw:
    if not eligible(z):excluded['too short or fewer than 3 sentences']+=1;continue
    keys=[(z['lane'],normtext(z[k])) for k in ['before','after']]
    if any(k in seen for k in keys):excluded['within-lane duplicate before/after']+=1;continue
    P.append(z);seen.update(keys)
R=read('regression.json')+read('slop.json')
R=[z for z in R if eligible(z)]
G=tuple(sorted(set(z['lane'] for z in P)))
assert all(z['lane'] in G for z in R)
def unit(x):return normalize(np.atleast_2d(x))
def cosv(a,b):return np.sum(unit(a)*unit(b),axis=1)
def err(a,b):return np.mean((unit(a)-unit(b))**2,axis=1)*a.shape[-1] # squared distance of unit vectors
def contexts(e):return np.array([np.mean(e[max(0,i-3):i],axis=0) for i in range(1,len(e))])
class Latent:
    def __init__(self,rows):
        train=[sent(z['after']) for z in rows]
        s=[x for d in train for x in d]
        self.vec=TfidfVectorizer(ngram_range=(1,2),min_df=2,max_features=15000,sublinear_tf=True)
        S=self.vec.fit_transform(s)
        self.svd=TruncatedSVD(n_components=min(64,S.shape[0]-1,S.shape[1]-1),n_iter=5,random_state=SEED)
        self.svd.fit(S)
        E=[self.embed(d) for d in train]
        X=np.concatenate([contexts(e) for e in E]);Y=np.concatenate([e[1:] for e in E])
        self.mean=Y.mean(axis=0)
        self.ridge=Ridge(alpha=10).fit(X,Y)
        # Linear JEPA-style model. The online shared encoder W and predictor A are
        # optimized to predict a slowly moving target encoder V. Anchor to original
        # coordinate projection to guard against trivial collapse in this tiny corpus.
        rs=np.random.default_rng(SEED)
        d=X.shape[1];h=min(32,d)
        W=np.linalg.qr(rs.normal(size=(d,h)))[0]; W0=W.copy(); V=W.copy(); A=np.eye(h)
        for _ in range(250):
            C=X@W; T=Y@V; Q=C@A; D=Q-T
            ga=2*C.T@D/len(X); gw=2*X.T@D@A.T/len(X)+.1*(W-W0)
            A-=.5*ga; W-=.5*gw; V=.98*V+.02*W
        self.W,self.V,self.A=W,V,A
        target=Y@V
        self.diagnostics={'n_training_transitions':len(X),'target_avg_std':float(np.std(target,axis=0).mean()),'target_effective_rank':float(erank(target))}
    def embed(self,ss):return unit(self.svd.transform(self.vec.transform(ss)))
    def features(self,t):
        ss=sent(t); n=len(ss); e=self.embed(ss)
        x=contexts(e); y=e[1:]; raw=self.vec.transform(ss)
        adj=np.asarray(raw[1:].multiply(raw[:-1]).sum(axis=1)).ravel()
        lex= float(np.mean(adj)); sim=cosv(x,y)
        cwords=[len(words(s)) for s in ss]
        base=[math.log1p(len(words(t))),math.log1p(n),float(np.mean(cwords)),float(np.std(cwords)),lex,float(sim.mean()),float(sim.std()),float((sim>.8).mean()),float(sim[-1]),len(set(words(t)))/max(1,len(words(t)))]
        fixed=err(x,y)-err(self.ridge.predict(x),y)
        joint=err(x@self.W,y@self.V)-err((x@self.W)@self.A,y@self.V)
        pred=[float(fixed.mean()),float(fixed.std()),float(fixed[-1]),float(joint.mean()),float(joint.std()),float(joint[-1])]
        return np.array(base+pred)
def erank(x):
    v=np.linalg.svd(x-x.mean(axis=0),compute_uv=False)**2
    v=v/v.sum();return np.exp(-np.sum(v*np.log(v+1e-15)))
@lru_cache(maxsize=None)
def fit(excluded_lanes):
    rows=[z for z in P if z['lane'] not in excluded_lanes]
    return Latent(rows)
def fit_cls(fold):
    train=[z for z in P if z['lane']!=fold]
    # Cross-fitting: compute training features on lanes never seen by each predictor.
    b=[];a=[]
    for z in train:
        m=fit(tuple(sorted(set([fold,z['lane']])-{''})))
        b.append(m.features(z['before']));a.append(m.features(z['after']))
    F=np.array(a)-np.array(b)
    V=TfidfVectorizer(ngram_range=(1,2),min_df=2,max_features=25000,sublinear_tf=True)
    V.fit([z[k] for z in train for k in ['before','after']])
    L=V.transform([z['after'] for z in train])-V.transform([z['before'] for z in train])
    models=[]
    for n in [10,16]:
        scale=StandardScaler(with_mean=False).fit(np.concatenate([F[:,:n],-F[:,:n]]))
        # Pair differences and their negatives require equal and opposite preference.
        D=hstack([L,csr_matrix(scale.transform(F[:,:n]))],format='csr')
        X=csr_matrix(np.vstack([])) if False else __import__('scipy').sparse.vstack([D,-D],format='csr')
        y=np.r_[np.ones(len(train)),np.zeros(len(train))]
        clf=LogisticRegression(C=.5,solver='liblinear',fit_intercept=False,random_state=SEED).fit(X,y)
        models.append((n,scale,clf))
    return V,models
def scores(m,t,cl):
    f=m.features(t); v,cs=cl; L=v.transform([t])
    result={'lexical':f[4],'latent_adjacency':f[5],'fixed_JEPA':f[10],'joint_JEPA':f[13]}
    for (n,sc,c),name in zip(cs,['baseline','baseline_plus_JEPA']):
        x=hstack([L,csr_matrix(sc.transform(f[None,:n]))],format='csr')
        result[name]=float(c.decision_function(x)[0])
    return result
def prefs(sa,sb):return {k:float(sa[k]>sb[k])+.5*float(sa[k]==sb[k]) for k in sa}
def obs(z,model,cl):
    a=scores(model,z['after'],cl);b=scores(model,z['before'],cl)
    return {'id':z['id'],'row':z.get('row'),'lane':z['lane'],'sim':z.get('sim'),'preferences':prefs(a,b),'delta':{k:a[k]-b[k] for k in a}}
def sample_control(z,model,cl):
    ss=sent(z['after']);rng=np.random.default_rng(SEED+z['row'])
    p=rng.permutation(len(ss))
    if np.array_equal(p,np.arange(len(ss))):p=np.roll(p,1)
    # Same segmentation for all variants so punctuation/line formatting aren't confounders.
    t='\n'.join(ss); sh='\n'.join([ss[i] for i in p]); dup=t+'\n'+ss[-1]
    s=scores(model,t,cl)
    return {'id':z['id'],'lane':z['lane'],'shuffle':prefs(s,scores(model,sh,cl)),'duplicate':prefs(s,scores(model,dup,cl))}
def mean(d):return {k:float(np.mean([z[k] for z in d])) for k in d[0]} if d else {}
def summary(rows,key='preferences'):
    if not rows:return {}
    lane=collections.defaultdict(list)
    for r in rows:lane[r['lane']].append(r[key])
    by={k:mean(v) for k,v in lane.items()}
    return {'n':len(rows),'pooled':mean([r[key] for r in rows]),'macro':mean(list(by.values())),'by_lane':{k:{'n':len(v),**by[k]} for k,v in lane.items()}}
M=[];RR=[];controls=[];diag={}
for fold in G:
    print('fold',fold,flush=True)
    m=fit((fold,));cl=fit_cls(fold);diag[fold]=m.diagnostics
    for z in P:
        if z['lane']==fold:
            M.append(obs(z,m,cl));controls.append(sample_control(z,m,cl))
    for z in R:
        if z['lane']==fold:RR.append(obs(z,m,cl))
# Product generalization: train all lanes, apply classifier to lab outputs with actual archived editorial ratings.
m=fit(());cl=fit_cls('');recent=[]
for z in read('recent.json'):
    if len(sent(z['text']))<3:continue
    r=z['ratings'];recent.append({'id':z['id'],'score':scores(m,z['text'],cl),'clear':r['clear'],'senseless':r['senseless'],'wrong':r['wrong'],'invented':r['invented'],'missing':r['missing']})
correlations={}
for k in recent[0]['score']:
    correlations[k]={d:float(spearmanr([z['score'][k] for z in recent],[z[d] for z in recent]).statistic) for d in ['clear','senseless','wrong','invented','missing']}
# Descriptive paired bootstrap, resampling independent article lanes, pooled difference.
rng=np.random.default_rng(SEED)
def interval(rows):
    g={x:[r for r in rows if r['lane']==x] for x in sorted(set(r['lane'] for r in rows))}
    ds=[]
    for _ in range(4000):
        sample=[r for lane in rng.choice(list(g),len(g),replace=True) for r in g[lane]]
        ds.append(np.mean([r['preferences']['baseline_plus_JEPA']-r['preferences']['baseline'] for r in sample]))
    return list(map(float,np.percentile(ds,[2.5,97.5])))
O={'raw_n':len(raw),'exclusion':dict(excluded),'training_lane_counts':dict(collections.Counter(z['lane'] for z in P)),'regression_raw_n':len(read('regression.json'))+len(read('slop.json')),'main':summary(M),'main_diff_95pct_lane_bootstrap':interval(M),'high_overlap':summary([r for r in M if r['sim']>=.70]),'regression':summary(RR),'controls_shuffle':summary(controls,'shuffle'),'controls_duplicate':summary(controls,'duplicate'),'recent_n':len(recent),'recent_correlations':correlations,'diagnostics':diag,'pair_results':M,'regression_results':RR,'recent_results':recent,'controls':controls,'input_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(BASE.glob('*.json')) if p.name not in ['results.json','gain-results.json']}}
(BASE/'gain-results.json').write_text(json.dumps(O,indent=2,allow_nan=False))
print(json.dumps({k:v for k,v in O.items() if k not in ['pair_results','regression_results','recent_results','controls','input_hashes','diagnostics']},indent=2))
