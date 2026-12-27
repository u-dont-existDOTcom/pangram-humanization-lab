import json,re,subprocess,collections
R='/home/claude/joel-articles'
sh=lambda *a: subprocess.run(['git','-C',R,*a],capture_output=True).stdout.decode('utf-8','replace')
def g(t,n=6):
    z=re.findall(r"[a-z0-9']+",re.sub(r'\]\([^)]*\)|<[^>]+>|[’]',lambda m:"'" if m.group(0)=='’' else ' ',t.lower())); return [tuple(z[i:i+n]) for i in range(len(z)-n+1)]
P=json.load(open('/home/claude/joelpairs/answers-pairs.json'))
# text that was in the repository before Claude's work on it: everything before 25 Sept 2026, and the first version of every article file imported later
old=set(); c=sh('rev-list','-1','--before=2026-09-25','origin/HEAD').strip(); files=[f for f in sh('ls-tree','-r','--name-only',c).split('\n') if re.search(r'\.(md|txt|html)$',f) and re.search('^(articles|archive)/',f)]
print('commit',c[:8],len(files))
for f in files:
    t=sh('show',c+':'+f)
    if len(t)>1500: old.update(g(t))
print('old runs',len(old))
imp=collections.defaultdict(list)
log=sh('log','--reverse','--diff-filter=A','--since=2026-09-25','--format=@%h %ad','--date=short','--name-only','--','articles/*import*','articles/*IMPORT*','articles/*original*','articles/*ORIGINAL*','articles/*baseline*','articles/*published*','articles/*live*','articles/*source*','articles/*/article.*','articles/*/*.html','articles/*/*.md')
cur=None;n=0
for l in log.split('\n'):
    if l.startswith('@'): cur=l[1:].split()[0]; continue
    if l and re.search(r'\.(md|txt|html)$',l):
        d=l.split('/')[1]
        if len(imp[d])>=6: continue
        t=sh('show',cur+':'+l)
        if len(t.split())>3000: imp[d].append((l,cur)); old.update(g(t)); n+=1
print('imported versions',{k:[x[0][-60:] for x in v] for k,v in imp.items()})
O=[]
for p in P:
    b=g(p['before']); h=g(p['his']); B=set(b); p['b_old']=round(sum(x in old for x in b)/max(1,len(b)),2); p['h_left']=round(sum(x in B for x in h)/max(1,len(h)),2); p['h_old']=round(sum(x in old for x in h)/max(1,len(h)),2)
json.dump(P,open('/home/claude/joelpairs/pairs-origin.json','w'),ensure_ascii=False,indent=1)
print('before mostly in the older article text (>.6):',sum(p['b_old']>.6 for p in P),'partly (.2-.6)',sum(.2<p['b_old']<=.6 for p in P),'new wording (<=.2):',sum(p['b_old']<=.2 for p in P))
print(collections.Counter((p['lane'],'old' if p['b_old']>.6 else 'part' if p['b_old']>.2 else 'new') for p in P))
N=[p for p in P if p['b_old']<=.6]; print('of the others, six-word runs of his version that stand in the draft: under .1',sum(p['h_left']<.1 for p in N),'under .2',sum(p['h_left']<.2 for p in N),'under .3',sum(p['h_left']<.3 for p in N),'of',len(N))
