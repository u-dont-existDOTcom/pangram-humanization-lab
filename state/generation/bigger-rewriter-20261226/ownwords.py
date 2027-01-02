# free: among the tries that are home, the truest of those that say it in their own words
import json,re,statistics as st
src=open('copyread.py').read(); exec(src[:src.index("X=[]")]); X='/mnt/hdd/home/joel/claude-train/'
body=lambda t: re.sub(r'\n{3,}','\n\n',t).strip()
A=[]
for nm,run,gen,facts,notes in (('fuller','run310','gen310','facts310.json','notes310.json'),('telegram','run312','gen312','facts312.json','notes312.json'),('keywords n23','run303','gen303','facts303.json','notes301.json')):
    G=J(X+run+'/out/texts/'+gen+'.json'); Fa=J(facts); N=J(notes)
    for q,v in Fa.items():
        if not v: continue
        k,i=q.split('#'); t=body(G[k][int(i)]['t']); d=k.split('|')[-1]; n=' . '.join(s if isinstance(s,str) else s[1] for s in N[d]['notes'])
        A.append(dict(kind=nm,k=k,d=d,i=int(i),f=sum(len(v[z]) for z in ('new','changed','missing')),s1=sh(t,n,1),s3=sh(t,n),w=w(t)))
for nm in ('fuller','telegram','keywords n23'):
    L=[a for a in A if a['kind']==nm]; print(nm,len(L),'single words from the notes: middle %.2f'%st.median(a['s1'] for a in L))
    for d in E:
        M=[a for a in L if a['d']==d]; 
        if not M: print('  ',d,'none'); continue
        M.sort(key=lambda a:a['f']); o=[a for a in M if a['s1']<.72 and a['s3']<.09]
        print('  ',d,len(M),'truest',M[0]['f'],'(%.2f)'%M[0]['s1'],'| own words:',len(o),[(a['k'].split('|')[0],a['i'],a['f'],round(a['s1'],2)) for a in o[:4]])
