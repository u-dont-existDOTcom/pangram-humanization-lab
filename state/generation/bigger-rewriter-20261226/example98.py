# one text with everything that happened to it, for Joel to read.   python3 example98.py UNITS KEYPREFIX FIELD JUDGE.json LINK OUT.md TITLE
import json,sys,re
from source76 import cutof
S=lambda t:[x for x in re.split(r'(?<=[.!?:])["”’)]*\s+',t.replace('\n',' / ')) if x]
def only(a,b): B=set(S(b)); x=[z for z in S(a) if z not in B]; return ' … '.join(x) or '(nothing taken away)'
U,q,f,J,link,out,title=sys.argv[1:8]; R=json.load(open(U)); d=q.split('|')[2]; F=json.load(open('fresh60.json')); M=json.load(open('mix67.json')); X=[x for g,k,x,n in json.load(open(J)) if g==f and k==d][0]; Q=json.load(open('draft-questions93.json')).get(d,{}); K=[k for k in R if k.startswith(q+'|')]; rounds=[z for z in ('e1','e2','e3') if z<=f]
L=['# '+title,'','[Pangram reading of the finished text](%s)'%link,'','## The finished text','']+[ '\n\n'.join((M[q]['sections'][i]['heading']+'\n\n' if i else '')+R[k][0][f] for i,k in enumerate(K)),'','## What the editor asked for and what the writer did','','The editor never writes a sentence. He quotes the place and says what is wrong; the writer changes it himself. %d changes in %d rounds.'%(sum(len(R[k][0].get('log_'+z,[])) for k in K for z in rounds),len(rounds)),'']
n=0
for z in rounds:
    for k in K:
        for e in reversed(R[k][0].get('log_'+z,[])) if False else R[k][0].get('log_'+z,[]):
            n+=1; L+=['**%d.** Editor: %s'%(n,e['why']),'','- before: '+(only(e['old'],e['new']) if e['new'] else e['old'].replace('\n',' / ')),'- after: '+(only(e['new'],e['old']) if e['new'] else '(taken out)'),'']
L+=['## Points the editor took out before writing, because every reader knows them','']+[('' if c.startswith('- ') else '- ')+c for c in cutof(q).split('\n')]+['','## What is still not as in the draft (strict check by another model)','']
names=dict(new='Not in the draft',changed='Says something else',missing='Missing')
for z in ('new','changed','missing'): L+=['**%s:**'%names[z]]+(['- '+e for e in X[z]] or ['- nothing'])+['']
if Q.get('questions'): 
    L+=['## Questions to the author','']
    for e in Q['questions']: L+=['**“%s”** %s'%(e['quote'],e['why']),'',e['question'],'']+['- '+s for s in e['suggestions']]+['']
if Q.get('repairs'): L+=['## What the editor would put right in the draft itself','']+['- “%s”: %s'%(e['quote'],e['say']) for e in Q['repairs']]+['']
L+=['## The draft','',F[d]['text']]; open(out,'w').write('\n'.join(L)+'\n'); print(out,len('\n'.join(L).split()),'words',n,'changes')
