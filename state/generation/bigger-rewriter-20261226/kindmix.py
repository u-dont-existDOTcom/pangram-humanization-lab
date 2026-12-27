# what kinds of text the training pairs are: 360 at random, by Claude Haiku (command line), 12 a call
import json,random,re,sys,collections
sys.path.insert(0,sys.argv[1]); import ccheck as c, concurrent.futures as cf
L=[json.loads(l) for l in open('job/train5.jsonl')]; random.Random(4).shuffle(L); L=L[:360]
P='''Below are the openings and endings of %d texts. For each one give: 
"kind": explains (how or why a thing works, facts about a subject) | argues (makes a case for an opinion or a policy) | advises (tells the reader what to do, how-to, tips) | reports (what an organisation or person did, news, plans, announcements) | tells (a personal story, experience, travel) | reviews (judges a book, film, product) | other
"voice": I (the writer appears as I) | we (we of an organisation) | none
"general": true if it speaks about the subject in general, false if it is about particular people, places, events or things
Reply with JSON only: {"answers":[{"n":1,"kind":"...","voice":"...","general":true}, ...]}

'''
def one(i):
    B=L[i:i+12]; t='\n\n'.join('TEXT %d\n%s\n[...]\n%s'%(j+1,' '.join(x['human'].split()[:130]),' '.join(x['human'].split()[-50:])) for j,x in enumerate(B))
    for _ in range(3):
        try:
            r=c.ask('haiku',P%len(B)+t); r=r if isinstance(r,dict) else json.loads(re.search(r'\{.*\}',r,re.S)[0]); return [(B[a['n']-1]['id'],a['kind'],a['voice'],a['general'],len(B[a['n']-1]['human'].split())) for a in r['answers']]
        except Exception as e: err=e
    print('lost',i,repr(err)[:100]); return []
with cf.ThreadPoolExecutor(6) as ex: A=[a for r in ex.map(one,range(0,360,12)) for a in r]
json.dump(A,open('kindmix.json','w'))
print(len(A)); print(collections.Counter(a[1] for a in A)); print(collections.Counter((a[1],'general' if a[3] else 'particular') for a in A).most_common()); print(collections.Counter(a[2] for a in A))
