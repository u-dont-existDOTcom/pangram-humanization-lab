# free: do the two sides of n24's training pairs say the same? the same question to 30 pairs and to 30 whole texts n24 wrote
import json,random,re,statistics as st,concurrent.futures as cf,collections
import ccheck as cc
Q='''An author's NOTES and a TEXT. Compare them point by point.
Reply with JSON only: {"notes": number of separate points in the NOTES, "missing": ["each point of the NOTES that the TEXT doesn't have, not even in other words"], "different": ["each place where the TEXT contradicts or changes a point of the NOTES (another figure, name, condition, cause, or somebody else does it)"], "new": ["each fact, claim, example, event or piece of advice in the TEXT that no note supports; no mere wording, no transitions"]}

NOTES
%s

TEXT
%s'''
w=lambda t:len(t.split()); R=random.Random(293)
P=[json.loads(l) for l in open('/mnt/hdd/home/joel/claude-train/run110/out/texts/pairs110.jsonl')]; print(len(P),'pairs',list(P[0])[:12])
tk=next(k for k in ('text','target','person','article') if k in P[0]) if any(k in P[0] for k in ('text','target','person','article')) else None; print('target field',tk)
import sys
if tk is None: print({k:str(v)[:200] for k,v in P[0].items()}); sys.exit()
P=[p for p in P if 450<=w(p[tk])<=1100]; S=R.sample(P,30); T={}
for i,p in enumerate(S): T['pair|%d'%i]=('\n'.join('- '+str(n) for n in p['notes']),p[tk])
X=json.load(open('/mnt/hdd/home/joel/claude-train/run290/out/texts/gen290.json')); G=json.load(open('state280.json')); K=[(k,c['t']) for k,v in X.items() if k[0]=='K' for c in v if c['ended'] and w(c['t'])>450]
for i,(k,t) in enumerate(R.sample(K,30)): T['wrote|%d'%i]=('\n'.join('- '+n for n in G[k[2:]]['notes']),t)
def one(k):
    for _ in range(3):
        try:
            x=json.loads(re.search(r'\{.*\}',cc.ask('claude-sonnet-5-6',Q%T[k]),re.S)[0],strict=False); assert all(isinstance(x[z],list) for z in ('missing','different','new')); return k,x
        except Exception as e: pass
    return k,None
with cf.ThreadPoolExecutor(10) as ex: A=dict(ex.map(one,T))
json.dump({k:dict(v or {},words=w(T[k][1]),n=len(T[k][0].split('\n- '))) for k,v in A.items()},open('pairfit.json','w'),ensure_ascii=False,indent=0)
for g in ('pair','wrote'):
    L=[(v,w(T[k][1]),len(T[k][0].split('\n- '))) for k,v in A.items() if k.startswith(g) and v]
    print(g,len(L),'notes %.0f words %.0f'%(st.mean(x[2] for x in L),st.mean(x[1] for x in L)),*('| %s %.1f (middle %.0f)'%(z,st.mean(len(x[0][z]) for x in L),st.median(len(x[0][z]) for x in L)) for z in ('missing','different','new')), '| share of notes missing %.2f'%st.mean(len(x[0]['missing'])/x[2] for x in L), sorted(sum(len(x[0][z]) for z in ('missing','different','new')) for x in L))
