# half and half: ten points of a person's post and ten of the subject-only text on the same subject, mixed, composed by Luna in one go
import json,sys,random,concurrent.futures as cf,hashlib; sys.path.insert(0,'.'); import ai, make_pairs as m, compose
T=json.load(open('../wide/topic.json')); C={c['id']:c for c in json.load(open('composed.json'))}
PAIR=dict(savings='6f36bb29ecfb',dads='f7dc9be52710',car='c6bb1d607ad8',data='b7c48ba17818')
def one(k):
    f,_,_=ai.ask('gpt-6-luna',m.FACTS.format(t=T[k]),'none',3000); A=[l.strip() for l in f.split('\n') if l.strip().startswith('-')]; r=random.Random(1); r.shuffle(A)
    H=[l for l in C[PAIR[k]]['points'].split('\n') if not l.startswith(('- The text ','- That amount'))][:10]; L=H+A[:10]; r.shuffle(L)
    t,fin,_=ai.ask('gpt-6-luna',compose.P.format(t='\n'.join(L),n=330,kind='blog post',sp='American'),'none',2500); return k+'=half',t.strip(),fin
R=list(cf.ThreadPoolExecutor(4).map(one,PAIR)); json.dump({k:t for k,t,_ in R},open('../wide/half.json','w'),ensure_ascii=False,indent=1); print([(k,len(t.split()),f) for k,t,f in R],'spent $%.4f'%ai.spent())
json.dump({'half|'+k:dict(text=t,sha256=hashlib.sha256(t.encode()).hexdigest()) for k,t,_ in R},open('../wide/checks6.json','w'),ensure_ascii=False,indent=1)
