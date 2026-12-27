import json,re,difflib,html
P=json.load(open('pairs-origin.json')); w=lambda s:len(s.split())
exec(open('origin2.py').read().split("P=json.load")[0]); old=None
tidy=lambda t: re.sub(r'\n{3,}','\n\n',re.sub(r'https?://\S+','',re.sub(r'!?\[([^\]]*)\]\([^)]*\)',r'\1',re.sub(r'\*{1,3}(\S(?:[^*\n]*\S)?)\*{1,3}',r'\1',re.sub(r'^#+\s*','',html.unescape(t),flags=re.M))))).strip()
tok=lambda t:[(m.start(),m.end(),m.group(0).lower().replace('’',"'")) for m in re.finditer(r"[A-Za-z0-9]+(?:['’][A-Za-z]+)*",t)]
# older article text as a set of five-word runs, rebuilt the same way
import pickle,os
if os.path.exists('old5.pkl'): OLD=pickle.load(open('old5.pkl','rb'))
else:
    OLD=set(); r5=lambda t:[tuple(x[2] for x in z[i:i+5]) for z in [tok(html.unescape(re.sub(r'\]\([^)]*\)|<[^>]+>',' ',t)))] for i in range(len(z)-4)]
    c0=sh('rev-list','-1','--before=2026-09-24T00:00','origin/HEAD').strip()
    for f in sh('ls-tree','-r','--name-only',c0).split('\n'):
        if re.search(r'^(articles|archive)/.*\.(md|txt|html)$',f): OLD.update(r5(sh('show',c0+':'+f)))
    for c,f in (('976577fc7','articles/bad-trips/original.md'),('976577fc7','articles/bad-trips/source/owner-editor-20261103.html'),('d28441f09','articles/neuro-de-armoring/source/published-20260928.md'),('d28441f09','articles/neuro-de-armoring/source/substack-editor-20260928.html'),('b91bd523b','articles/healing-the-gut/source/substack-editor-20261103.html'),('b22f89eae','articles/hearthwork/original.md'),('0fab1a570','articles/intentional-communities/original.md')): OLD.update(r5(sh('show',c+':'+f)))
    pickle.dump(OLD,open('old5.pkl','wb'))
K=[]
for p in P:
    h=tidy(p['his']); a=tok(tidy(p['before'])); b=tok(h); A={tuple(x[2] for x in a[i:i+5]) for i in range(len(a)-4)}; m=[False]*len(b)
    for i in range(len(b)-4):
        r=tuple(x[2] for x in b[i:i+5])
        if r in A and r not in OLD: m[i:i+5]=[True]*5
    p.update(text=h,mark=[[b[i][0],b[i][1]] for i in range(len(b)) if m[i]],share=round(sum(m)/max(1,len(b)),3),nm=sum(m)); K.append(p)
# the last version only, where he worked on the same paragraph more than once
U=[]
for p in K[::-1]:
    if any(difflib.SequenceMatcher(None,p['text'].split(),q['text'].split(),autojunk=False).ratio()>.6 for q in U if q['lane']==p['lane']): continue
    U.append(p)
U=U[::-1]; print('distinct texts',len(U)); T=[p for p in U if p['share']>.08 and p['nm']>=8 and w(p['text'])>=30]
print('with wording of the draft left',len(T),'words',sum(w(p['text']) for p in T),'marked words',sum(p['nm'] for p in T)); free=[p for p in U if p not in T and w(p['text'])>=40]; print('free of it, 40 words or more',len(free),sum(w(p['text']) for p in free))
for lo,hi in ((0,.3),(.3,.6),(.6,1.01)): S=[p for p in T if lo<=p['share']<hi]; print(lo,hi,len(S),'words',sum(w(p['text']) for p in S),'marked',sum(p['nm'] for p in S))
json.dump(T,open('todo.json','w'),ensure_ascii=False,indent=1); json.dump(free,open('free.json','w'),ensure_ascii=False,indent=1)
import collections; print(collections.Counter(p['lane'] for p in T))
