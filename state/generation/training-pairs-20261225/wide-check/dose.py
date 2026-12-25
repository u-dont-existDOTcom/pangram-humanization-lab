# how much of a person's own content does a ChatGPT text need? the first 3 or 8 points (in the mixed order already on file) of a person's post on the same subject are worked into the subject-only text
import json,sys,concurrent.futures as cf,hashlib; sys.path.insert(0,'.'); import ai
T=json.load(open('../wide/topic.json')); C={c['id']:c for c in json.load(open('composed.json'))}
PAIR=dict(savings='6f36bb29ecfb',dads='f7dc9be52710',car='c6bb1d607ad8',data='b7c48ba17818')
P="""The author of the text below has {n} points of their own to add. Work them in where they fit best, in your own words, each with its exact numbers, names and degree of certainty. Keep everything the text already says. Paragraphs only. Reply with the finished text only.

POINTS
{p}

TEXT
{t}"""
def one(a):
    k,n=a; L=[l for l in C[PAIR[k]]['points'].split('\n') if not l.startswith(('- The text ','- That amount'))][:n]; t,f,_=ai.ask('gpt-6-luna',P.format(n=n,p='\n'.join(L),t=T[k]),'none',2500); return '%s+%d'%(k,n),t.strip(),f
R=list(cf.ThreadPoolExecutor(8).map(one,[(k,n) for k in PAIR for n in (3,8)])); json.dump({k:t for k,t,_ in R},open('../wide/dose.json','w'),ensure_ascii=False,indent=1); print([(k,len(t.split()),f) for k,t,f in R],'spent $%.4f'%ai.spent()); print(dict((k,t) for k,t,_ in R)['savings+3'][:1200])
