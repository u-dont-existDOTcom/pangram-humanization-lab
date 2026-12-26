# is the flow really another one, and are the claims still the same?
import concurrent.futures as cf, json, re, ccheck as c
s=open('flow.py').read(); ORD=re.search(r'ORD = """(.*?)"""',s,re.S).group(1); T=json.load(open('tests-flow.json')); I=json.load(open('tests-gpt-info.json')); W=json.load(open('job/tests-nb.json'))
src=lambda k:(I[int(k[-1])]['human'] if k.startswith('aiflow') else W[k.split('~')[1]])
def one(k):
    for _ in range(3):
        try:
            j=json.loads(re.search(r'\{.*\}',c.ask('claude-haiku-5-5',ORD.format(a=src(k),b=T[k])),re.S).group(0)); o=j['order_in_b']; n=len(o); return k,(o,round(100*sum(o[a]>o[b] for a in range(n) for b in range(a+1,n))/max(1,n*(n-1)/2)),j['regrouped_paragraphs'])
        except Exception as e: pass
    return k,None
with cf.ThreadPoolExecutor(12) as ex: R=dict(ex.map(one,T))
E=c.many('claude-haiku-5-5',{k:(src(k),T[k]) for k in T},1,12)
for k in T: print(k,R[k],'claims different',E[k][0])
