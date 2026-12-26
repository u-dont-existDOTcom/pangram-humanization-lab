# every cheap checker against Claude Sonnet 5.6 as the reference, and Luna too.   python3 calib2.py
import glob,json,os
from calib import cor, L
T='/mnt/hdd/home/joel/claude-train/run3/out/texts/'; Z={os.path.basename(f)[4:-5]:json.load(open(f)) for f in glob.glob(T+'cal-*.json')}; Z['Luna']=L; R=Z['claude-sonnet-5-6']
for m,C in sorted(Z.items()):
    K=[q for q in C if C[q] and R.get(q)]; P={}; [P.setdefault(q.split('|')[1].split('#')[0],[]).append(q) for q in K]; ok=n=0
    for v in P.values():
        for i in range(len(v)):
            for k in range(i):
                a,b=R[v[i]][0]-R[v[k]][0],C[v[i]][0]-C[v[k]][0]
                if abs(a)>=2: n+=1; ok+=.5 if b==0 else (a>0)==(b>0)
    print('%-28s judged %d agreement with Sonnet %.2f, broken %.2f, same one of two %.0f%% of %d'%(m,len(K),cor([C[q][0] for q in K],[R[q][0] for q in K]),cor([C[q][1] for q in K],[R[q][1] for q in K]),100*ok/max(1,n),n))
