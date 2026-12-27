# the try of each draft that we would hand over: liked by both detectors, no senseless sentence, few flaws, not much longer.   python3 pick9.py TAG RUN SETTING OUT.json
import json,sys,re,hashlib
tag,run,m,out=sys.argv[1:5]; H='/mnt/hdd/home/joel/claude-train/%s/out/texts/'%run; J=lambda f:json.load(open(f)); O=J(H+tag+'-test.json'); A=J(H+'w8-%s.json'%tag); B=J(H+'w8n-%s.json'%tag); D=J(H+'judge-%s.json'%tag); G=J('job9/test9.json'); w=lambda t:len(t.split()); P={}; n=0; clip=lambda x,a,b:max(a,min(b,x))
for a,v in O.items():
    if not a.startswith(m+'|'): continue
    want=int(re.search(r'words: about (\d+)',G[a])[1]); R=[]
    for i,x in enumerate(v):
        k='%s#%d'%(a,i)
        if not x['ended'] or k not in B or k not in D: continue
        e=D[k]; f=min(5,e['wrong'])+min(5,e['made up'])+1.5*min(4,e['senseless'])+8*e['left']/max(1,e['notes']); lng=max(0,w(x['t'])/want-1.15)*4; like=A[k][0]>-3 and B[k][0]>0; R.append((like and e['senseless']==0 and f<=4, clip(A[k][0],-4,2)+.5*clip(B[k][0],-4,4)-.6*f-lng, k, x['t'], like, f))
    R.sort(reverse=True); r=R[0]; n+=r[0]; P[r[2]]=dict(text=r[3],sha256=hashlib.sha256(r[3].encode()).hexdigest(),good=bool(r[0])); print('%-34s good %d liked %d  text %5.1f notes %5.1f flaws %.1f  words %d of %d asked | good tries %d, liked %d of %d'%(r[2],r[0],r[4],A[r[2]][0],B[r[2]][0],r[5],w(r[3]),want,sum(x[0] for x in R),sum(x[4] for x in R),len(R)))
json.dump(P,open(out,'w'),ensure_ascii=False); print('drafts with a good try',n,'of',len(P))
