# the first reader once more, on the text the loop has left: what is still open becomes a question.   python3 screenloop78.py ask OUT.json | put ANSWERS.json
import json, sys
from screen72 import P, num, screen
M=json.load(open('mix67.json')); U='units68-hb.json'; R=json.load(open(U)); nt=lambda q,s:'\n'.join('- '+M[q]['notes'][i-1] for i in M[q]['sections'][s-1]['notes'])
if sys.argv[1]=='ask':
    A={}
    for k,v in R.items(): q,s=k.rsplit('|',1); A[k]=P%(M[q]['sections'][int(s)-1]['request'],nt(q,int(s)),num(v[0]['loop']))
    json.dump(A,open(sys.argv[2],'w'),ensure_ascii=False); print(len(A))
else:
    A=json.load(open(sys.argv[2])); n=[0,0]
    for k,v in R.items(): _,log,qs=screen(v[0]['loop'],A[k]); v[0]['loopfix']=log; v[0]['loopquestions']=qs; n[0]+=len(log); n[1]+=len(qs)
    json.dump(R,open(U,'w'),ensure_ascii=False); print('still to mend',n[0],'questions',n[1],'in',len(R),'sections')
