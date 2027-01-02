src=open('copyread.py').read(); exec(src[:src.index("def tab")].replace("X.append((a,k,r,sh(t,n),sh(t,n,1),sh(t,E[k]),w(t)))","X.append((a,k,r,sh(t,n),sh(t,n,1),sh(t,E[k]),con(t,n),con(t,E[k])))").replace("X=[]","STOP=set('a an the and or but so if of to in on at by for from with as is are was were be been it its this that these those i me my we us our you your he him his she her they them their not no do does did have has had will would can could may might should what which who when where how why then than there here also very more most just some any all one out up about into over after before because'.split())\ndef con(t,s):\n    W=[x for x in re.findall(r\"[a-z']+\",t.lower().replace('’',\"'\")) if x not in STOP]; q=set(re.findall(r\"[a-z']+\",s.lower().replace('’',\"'\"))); return sum(x in q for x in W)/len(W)\nX=[]"))
def tab(L,i,name):
    L=sorted(L,key=lambda x:x[i]); m=len(L)//3
    print(name,*(' | %.2f to %.2f: mean %.0f, %d of %d'%(P[0][i],P[-1][i],st.mean(x[2] for x in P),sum(x[2]>=90 for x in P),len(P)) for P in (L[:m],L[m:2*m],L[2*m:])))
Kd={'s':'kw','n23':'kw','half':'kw','one':'full','w200':'full','w90':'full','some1':'tel','some2':'tel','none1':'tel','none2':'tel'}
for i,n in ((6,'content words from the notes'),(7,'content words shared with the edited text')):
    tab(X,i,'ALL '+n)
    for z in ('kw','full','tel'): tab([x for x in X if Kd[x[0]]==z],i,z+' '+n)
    up=dn=0
    for p in range(len(X)):
        for q in range(p):
            if X[p][1]==X[q][1] and Kd[X[p][0]]==Kd[X[q][0]]: d=(X[p][i]-X[q][i])*(X[p][2]-X[q][2]); up+=d>0; dn+=d<0
    print('same text and same kind of notes:',n,'more, higher',up,'more, lower',dn)
