# the first model-flow versions kept the person's order (0 to 12% of the pairs turned), so once more with a new outline demanded
import concurrent.futures as cf, json, re, ccheck as c
s=open('flow.py').read(); ORD=re.search(r'ORD = """(.*?)"""',s,re.S).group(1); I=json.load(open('tests-gpt-info.json')); w=lambda s:len(s.split())
P="""Below are the points of an article in no useful order. Work in two steps. First sort them into the outline you find most logical for this request: "{r}" - group what belongs together by theme, thesis first, then one theme a paragraph, then the other side, then a conclusion. The order below must not shape yours. Then write the article from your outline in your own words with your own transitions.
Every claim, fact, number, name, example, opinion and condition below must be in it, and nothing else. About {w} words, plain paragraphs, no headings, no lists. Reply with the article only, not the outline.

{t}"""
import random
def notes(i): N=I[i]; return N
Z={json.loads(l)['id']:json.loads(l)['notes'] for l in open('notes-pairs.jsonl')}
def one(i):
    n=Z[I[i]['id']][:]; random.Random(i).shuffle(n); t=c.ask('claude-sonnet-5-6',P.format(r=I[i]['request'],w=550,t='\n'.join('- '+x for x in n))).strip()
    for _ in range(3):
        try: j=json.loads(re.search(r'\{.*\}',c.ask('claude-haiku-5-5',ORD.format(a=I[i]['human'],b=t)),re.S).group(0)); o=j['order_in_b']; m=len(o); return i,t,o,round(100*sum(o[a]>o[b] for a in range(m) for b in range(a+1,m))/max(1,m*(m-1)/2))
        except Exception: pass
    return i,t,None,None
with cf.ThreadPoolExecutor(8) as ex: R=list(ex.map(one,range(8)))
T=json.load(open('tests-flow.json')); 
for i,t,o,p in R: T['aiplan~G%d'%i]=t; print(i,w(t),o,p)
E=c.many('claude-haiku-5-5',{'G%d'%i:(I[i]['human'],t) for i,t,o,p in R},1,8); print({k:v[0] for k,v in E.items()}); json.dump(T,open('tests-flow.json','w'),ensure_ascii=False)
